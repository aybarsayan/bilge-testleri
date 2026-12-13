"""transformers ile OpenAI uyumlu küçük sunucu (llama.cpp modeli açamazsa; ör. Kumru 2B).

Ortam değişkenleri:
  MODEL_YOLU   indirilen ağırlık klasörü (config.json'un olduğu yer)
  DORT_BIT     1 → bitsandbytes 4-bit (NF4), 0 → bf16 (küçük modeller için)
  PORT         varsayılan 8082
  MODEL_ADI    /v1/models'te görünen ad (varsayılan: bilge)

Çalıştırma:  uvicorn sunucu:app --host 0.0.0.0 --port 8082
Uç noktalar: GET /v1/models, POST /v1/chat/completions (stream yok; temperature=0 → greedy)
Not: bitsandbytes NF4 ile llama.cpp Q4_K_M birebir aynı değildir; sonuçlarda belirtilir.
"""
from __future__ import annotations

import os
import time
import uuid

import torch
from fastapi import FastAPI
from pydantic import BaseModel, ConfigDict
# Hub cekirdekleri (liger/triton) imajda C derleyicisi gerektiriyor; kapali tut.
os.environ.setdefault("USE_HUB_KERNELS", "NO")
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_YOLU = os.environ["MODEL_YOLU"]
DORT_BIT = os.environ.get("DORT_BIT", "1") == "1"
MODEL_ADI = os.environ.get("MODEL_ADI", "bilge")

if torch.cuda.is_available():
    cihaz = "cuda"
elif getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
    cihaz = "mps"
else:
    cihaz = "cpu"

tok = AutoTokenizer.from_pretrained(MODEL_YOLU, trust_remote_code=True)
yukleme = {"trust_remote_code": True}
if DORT_BIT and cihaz == "cuda":
    from transformers import BitsAndBytesConfig

    yukleme["quantization_config"] = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                                                        bnb_4bit_compute_dtype=torch.bfloat16)
    yukleme["device_map"] = "auto"
else:
    yukleme["torch_dtype"] = torch.bfloat16 if cihaz != "cpu" else torch.float32
model = AutoModelForCausalLM.from_pretrained(MODEL_YOLU, **yukleme)
if "device_map" not in yukleme:
    model = model.to(cihaz)
model.eval()

# Durdurma token'ları: generation_config'teki EOS + sohbet şablonlarının tur sonu işaretleri (tek token ise).
# Ör. Kumru'nun şablonu turu <|eot_id|> ile kapatır ama generation_config'te yalnızca <EOS> var; eklenmezse
# model max_tokens'a kadar yeni turlar uydurur.
_eos = model.generation_config.eos_token_id
DURDUR = set(_eos if isinstance(_eos, list) else ([_eos] if _eos is not None else []))
for _isaret in ("<|eot_id|>", "<|im_end|>", "<end_of_turn>", "<|end|>", "<|endoftext|>"):
    _ids = tok.convert_tokens_to_ids(_isaret)
    if isinstance(_ids, int) and _ids >= 0 and _ids != tok.unk_token_id:
        DURDUR.add(_ids)
DURDUR = sorted(DURDUR)

app = FastAPI()


class Mesaj(BaseModel):
    model_config = ConfigDict(extra="allow")  # araç çağırma alanları (tool_calls, tool_call_id) gelirse 422 verme
    role: str
    content: str | None = ""


class Istek(BaseModel):
    model: str | None = None
    messages: list[Mesaj]
    max_tokens: int | None = 300
    temperature: float | None = 0.0
    response_format: dict | None = None  # yok sayılır; biçim istemle istenir


@app.get("/v1/models")
def modeller():
    return {"object": "list", "data": [{"id": MODEL_ADI, "object": "model"}]}


@app.post("/v1/chat/completions")
def tamamla(i: Istek):
    mesajlar = [{"role": m.role, "content": m.content or ""} for m in i.messages]
    # Şablonu önce metne çevir, sonra token'la: transformers sürümleri arasında
    # apply_chat_template'in dönüş tipi (tensör / BatchEncoding) değiştiği için bu yol en sağlamı.
    try:
        istem = tok.apply_chat_template(mesajlar, add_generation_prompt=True, tokenize=False)
    except Exception:
        # Sohbet şablonu sistem rolünü desteklemiyorsa sistemi ilk kullanıcı mesajına ekle
        if mesajlar and mesajlar[0]["role"] == "system":
            sistem = mesajlar.pop(0)["content"]
            mesajlar[0]["content"] = sistem + "\n\n" + mesajlar[0]["content"]
        istem = tok.apply_chat_template(mesajlar, add_generation_prompt=True, tokenize=False)
    kod = tok(istem, return_tensors="pt", add_special_tokens=False).to(model.device)
    girdi = kod["input_ids"]
    t0 = time.time()
    with torch.no_grad():
        cikti = model.generate(
            girdi, attention_mask=kod.get("attention_mask"), max_new_tokens=i.max_tokens or 300,
            do_sample=bool(i.temperature and i.temperature > 0),
            temperature=i.temperature if i.temperature and i.temperature > 0 else None,
            pad_token_id=tok.pad_token_id or tok.eos_token_id,
            eos_token_id=DURDUR or None,
        )
    yeni = cikti[0][girdi.shape[1]:]
    metin = tok.decode(yeni, skip_special_tokens=True)
    return {
        "id": f"chatcmpl-{uuid.uuid4().hex[:12]}",
        "object": "chat.completion",
        "created": int(time.time()),
        "model": MODEL_ADI,
        "choices": [{"index": 0, "message": {"role": "assistant", "content": metin},
                     "finish_reason": "length" if len(yeni) >= (i.max_tokens or 300) else "stop"}],
        "usage": {"prompt_tokens": int(girdi.shape[1]), "completion_tokens": int(len(yeni)),
                  "total_tokens": int(girdi.shape[1] + len(yeni))},
        "sure_sn": round(time.time() - t0, 3),
    }

"""OpenAI uyumlu LLM istemcisi: disk önbelleği, yeniden deneme, maliyet takibi ve harcama tavanı.

Her model `modeller.yaml`'daki bir kayıtla tanımlanır (base_url, model, api_key_env...).
OpenRouter dışındaki uç noktalar (Ollama, llama.cpp server, vLLM, BİLGE sunucusu) aynı arayüzle çalışır.
"""
from __future__ import annotations

import hashlib
import json
import os
import threading
import time
from pathlib import Path

import yaml
from dotenv import load_dotenv
from openai import OpenAI

DEPO = Path(__file__).resolve().parent.parent
load_dotenv(DEPO / ".env")
# Ham yanıt önbelleği ve harcama kaydı depoya girmez (.gitignore: .onbellek/)
ONBELLEK = Path(os.environ.get("ONBELLEK", DEPO / ".onbellek")).resolve()
ONBELLEK.mkdir(parents=True, exist_ok=True)
HARCAMA_DOSYASI = ONBELLEK / "harcama.json"
HARCAMA_TAVANI = float(os.environ.get("HARCAMA_TAVANI_USD", "9.3"))

_kilit = threading.Lock()


class TavanAsildi(RuntimeError):
    pass


def modelleri_yukle() -> dict[str, dict]:
    with open(Path(os.environ.get("MODELLER", DEPO / "modeller.yaml")), encoding="utf-8") as f:
        d = yaml.safe_load(f)
    M = {m["ad"]: m for m in d["modeller"]}
    # Yerel sunucu adresi tek yerden değiştirilebilir: MODEL_URL=http://localhost:8082/v1
    if os.environ.get("MODEL_URL"):
        for m in M.values():
            if m.get("yerel"):
                m["base_url"] = os.environ["MODEL_URL"]
    return M


def _harcama_oku() -> dict:
    if HARCAMA_DOSYASI.exists():
        return json.loads(HARCAMA_DOSYASI.read_text())
    return {"toplam_usd": 0.0, "model": {}}


def _harcama_ekle(model: str, usd: float) -> float:
    with _kilit:
        h = _harcama_oku()
        h["toplam_usd"] = round(h["toplam_usd"] + usd, 6)
        h["model"][model] = round(h["model"].get(model, 0.0) + usd, 6)
        HARCAMA_DOSYASI.write_text(json.dumps(h, indent=2))
        return h["toplam_usd"]


def toplam_harcama() -> float:
    return _harcama_oku()["toplam_usd"]


_istemciler: dict[str, OpenAI] = {}
_son_istek: dict[str, float] = {}
_hiz_kilidi = threading.Lock()


def _hiz_bekle(kayit: dict) -> None:
    """modeller.yaml'daki rpm sınırına göre istekleri aralıklandırır (iş parçacıkları arasında)."""
    rpm = kayit.get("rpm")
    if not rpm:
        return
    aralik = 60.0 / rpm
    while True:
        with _hiz_kilidi:
            simdi = time.time()
            son = _son_istek.get(kayit["ad"], 0.0)
            if simdi - son >= aralik:
                _son_istek[kayit["ad"]] = simdi
                return
            bekle = aralik - (simdi - son)
        time.sleep(bekle)


def _istemci(kayit: dict) -> OpenAI:
    anahtar = kayit["base_url"] + "|" + kayit.get("api_key_env", "")
    if anahtar not in _istemciler:
        key = os.environ.get(kayit.get("api_key_env", ""), "") or "yok"
        _istemciler[anahtar] = OpenAI(base_url=kayit["base_url"], api_key=key, timeout=kayit.get("zaman_asimi", 180),
                                      max_retries=0)
    return _istemciler[anahtar]


def sor(kayit: dict, mesajlar: list[dict], max_tokens: int = 400, temperature: float = 0.0,
        json_bicim: bool = False, onbellek: bool = True, araclar: list[dict] | None = None) -> dict:
    """Modeli çağırır. Dönen: {metin, giris_token, cikis_token, usd, sure_sn, onbellekten}."""
    govde = {
        "model": kayit["model"],
        "messages": mesajlar,
        "max_tokens": max_tokens,
        "temperature": temperature,
    }
    ekstra = dict(kayit.get("ekstra_govde") or {})
    if json_bicim and kayit.get("json_destek", True):
        govde["response_format"] = {"type": "json_object"}
    if araclar:
        # Araç çağırma testi (kod/yetenek/arac.py). araclar=None iken gövde ve önbellek anahtarı eskisiyle aynı kalır.
        govde["tools"] = araclar
    anahtar = hashlib.sha256(json.dumps([kayit["ad"], govde, ekstra], sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    yol = ONBELLEK / kayit["ad"].replace("/", "_") / f"{anahtar}.json"
    if onbellek and yol.exists():
        d = json.loads(yol.read_text())
        d["onbellekten"] = True
        return d

    if kayit.get("ucretli", False) and toplam_harcama() >= HARCAMA_TAVANI:
        raise TavanAsildi(f"Harcama tavanı ({HARCAMA_TAVANI} $) doldu")

    istemci = _istemci(kayit)
    son_hata = None
    for deneme in range(8):
        _hiz_bekle(kayit)
        t0 = time.time()
        try:
            r = istemci.chat.completions.create(**govde, extra_body=ekstra or None)
            sure = time.time() - t0
            metin = (r.choices[0].message.content or "") if r.choices else ""
            u = r.usage
            gt = getattr(u, "prompt_tokens", 0) or 0
            ct = getattr(u, "completion_tokens", 0) or 0
            usd = 0.0
            maliyet = getattr(u, "cost", None)
            if maliyet is None and isinstance(getattr(u, "model_extra", None), dict):
                maliyet = u.model_extra.get("cost")
            if maliyet is not None:
                usd = float(maliyet)
            elif kayit.get("fiyat"):
                usd = gt / 1e6 * kayit["fiyat"][0] + ct / 1e6 * kayit["fiyat"][1]
            if kayit.get("ucretli", False):
                _harcama_ekle(kayit["ad"], usd)
            d = {"metin": metin, "giris_token": gt, "cikis_token": ct, "usd": usd, "sure_sn": round(sure, 3),
                 "bitis": r.choices[0].finish_reason if r.choices else None, "onbellekten": False}
            if araclar:
                cagrilar = (r.choices[0].message.tool_calls or []) if r.choices else []
                d["arac_cagrilari"] = [{"id": c.id, "ad": c.function.name, "arguman": c.function.arguments}
                                       for c in cagrilar]
            yol.parent.mkdir(parents=True, exist_ok=True)
            yol.write_text(json.dumps(d, ensure_ascii=False))
            return d
        except TavanAsildi:
            raise
        except Exception as e:  # ağ, 429, 5xx
            son_hata = e
            if araclar and deneme >= 1 and "localhost" in kayit["base_url"]:
                break  # yerel sunucu araçlı isteği iki kez reddettiyse (şablon araç desteklemiyor) beklemeye değmez
            if "429" in str(e) or "rate" in str(e).lower():
                time.sleep(20 + 15 * deneme)
            else:
                time.sleep(2 * (deneme + 1) + deneme ** 2)
    raise RuntimeError(f"{kayit['ad']}: 8 denemede başarısız: {son_hata}")


def json_ayikla(metin: str) -> dict | None:
    """Model çıktısından ilk JSON nesnesini çıkarır (```json bloklarını ve düşünce etiketlerini atlar)."""
    if not metin:
        return None
    t = metin
    if "</think>" in t:
        t = t.split("</think>")[-1]
    t = t.replace("```json", "```")
    if "```" in t:
        parcalar = t.split("```")
        for p in parcalar:
            p = p.strip()
            if p.startswith("{"):
                t = p
                break
    bas = t.find("{")
    if bas < 0:
        return None
    derinlik = 0
    for i in range(bas, len(t)):
        if t[i] == "{":
            derinlik += 1
        elif t[i] == "}":
            derinlik -= 1
            if derinlik == 0:
                try:
                    return json.loads(t[bas:i + 1])
                except json.JSONDecodeError:
                    return None
    return None

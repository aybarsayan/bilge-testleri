#!/usr/bin/env bash
# HF biçimindeki ağırlıkları GGUF'a çevirir ve Q4_K_M'e indirger (llama.cpp full-cuda imajı ile).
# Kullanım: bash gguf_cevir.sh ~/modeller/bilge-ceviri bilge-ceviri   (NICEM=Q8_0 ile 8 bit)
#   $1 = HF klasörü (config.json + *.safetensors), $2 = çıktı adı ön eki
set -euo pipefail
KLASOR="$(cd "$1" && pwd)"
AD="$2"
MOD="${HOME}/modeller"
IMAJ="ghcr.io/ggml-org/llama.cpp:full-cuda"
NICEM="${NICEM:-Q4_K_M}"   # ör. NICEM=Q8_0

echo "1/3 Mimari:"; python3 -c "import json,sys;c=json.load(open('$KLASOR/config.json'));print(c.get('architectures'),c.get('model_type'))"

echo "2/3 GGUF'a çevirme (bf16)…"
docker run --rm --gpus all -v "$KLASOR":/girdi:ro -v "$MOD":/modeller "$IMAJ" \
  --convert /girdi --outtype bf16 --outfile "/modeller/${AD}-bf16.gguf"

echo "3/3 ${NICEM}'e indirgeme…"
docker run --rm --gpus all -v "$MOD":/modeller "$IMAJ" \
  --quantize "/modeller/${AD}-bf16.gguf" "/modeller/${AD}-${NICEM}.gguf" ${NICEM}

ls -lh "$MOD/${AD}-${NICEM}.gguf"
# bf16 ara dosyası (27B'de ~54 GB) artık gereksiz: disk dolmasın
rm -f "$MOD/${AD}-bf16.gguf"
echo "Çevirme başarısızsa (mimari tanınmadı): MODEL_KLASORU=<klasör> PORT=<port> docker compose -f sunucu/docker-compose.yml up -d --build bilge-tf"

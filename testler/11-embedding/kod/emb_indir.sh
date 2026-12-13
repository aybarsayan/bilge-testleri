#!/usr/bin/env bash
# Karşılaştırma için kullanılan embedding modellerini indirir (Hugging Face). BİLGE embedding modeli ayrıca,
# yayımlandığı resmî Hugging Face deposundan aynı yolla MODEL_KLASORU/bilge-embedding-1b altına indirilir.
set -eu
MK=${MODEL_KLASORU:-modeller}; mkdir -p "$MK"
for r in "intfloat/multilingual-e5-large-instruct|e5-large-instruct" "Qwen/Qwen3-Embedding-4B|qwen3-embedding-4b"; do
  python -c "from huggingface_hub import snapshot_download as s; print(s('${r%%|*}', local_dir='$MK/${r##*|}', allow_patterns=['*.json','*.safetensors','*.txt','*.model','1_Pooling/*','*.py','README.md','LICENSE']))"
done
du -sh "$MK"/*

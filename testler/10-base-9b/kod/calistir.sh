#!/usr/bin/env bash
# BİLGE 9B base ile Qwen3.5 9B base'i aynı yöntemle (BF16, transformers) sırayla dener.
# MODEL_KLASORU altında bilge-9b-base/ ve qwen3.5-9b-base/ (Hugging Face ağırlıkları) beklenir.
set -eu
cd "$(dirname "$0")"
MK=${MODEL_KLASORU:-../../../modeller}
for ad in bilge-9b-base qwen3.5-9b-base; do
  [ -f ../sonuclar/$ad.json ] && { echo "var: $ad"; continue; }
  python base_test.py $ad "$MK/$ad"
done

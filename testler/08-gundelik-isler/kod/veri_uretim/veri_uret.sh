#!/usr/bin/env bash
# Gündelik iş testlerinin sentetik verisini yeniden üretir (tohumlu; aynı dosyalar çıkar).
set -eu
cd "$(dirname "$0")"
V=../../veri
python turkce_yazim_uret.py                       # turkce_karakter, imla, ek_getirme, sayi_yazi, deyim
python gen_bilmiyorum.py $V/bilmiyorum.jsonl
python gen_eposta.py     $V/eposta_yonlendirme.jsonl
python gen_excel.py      $V/excel_formul.jsonl
python gen_fatura.py     $V/fatura_json.jsonl
python gen_kvkk.py       $V/kvkk_maskeleme.jsonl
python gen_resmi.py      $V/resmi_yazi.jsonl
rm -f $V/toplanti_aksiyon.jsonl $V/ozet_rakam.jsonl $V/sadelestirme.jsonl
for g in top_01 top_02_06 top_07_12; do python uzun/$g.py $V/toplanti_aksiyon.jsonl; done
for g in oz_01 oz_02_11 oz_12_20;    do python uzun/$g.py $V/ozet_rakam.jsonl; done
for g in sad_01 sad_02_30;           do python uzun/$g.py $V/sadelestirme.jsonl; done
wc -l $V/*.jsonl

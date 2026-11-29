---
name: result-interpretation
description: Memisahkan observasi, hasil statistik/model, interpretasi, dan kesimpulan ilmiah.
---

## Purpose
Membantu pembacaan hasil tanpa mengubahnya menjadi klaim di luar evidence.

## When to use
Setelah computation/diagnostics, saat menyusun results atau discussion.

## Input requirements
Perlu raw/processed data provenance, method, output numerik, diagnostics, uncertainty, research question, dan limitations.

## Method selection logic
Bedakan **OBSERVATION**, **STATISTICAL RESULT**, **MODEL RESULT**, **INTERPRETATION**, dan **SCIENTIFIC CONCLUSION**. Sesuaikan bahasa dengan design, uncertainty, sample, and diagnostic status. Association bukan kausalitas; estimate bukan fakta universal.

## Workflow
1. Verifikasi angka/plot ke output script.
2. Nyatakan observasi/result secara netral dengan units dan uncertainty.
3. Berikan interpretasi bersyarat dengan assumptions dan alternative explanations.
4. Tandai conclusion sebagai memerlukan researcher judgment.

## Scientific checks
Tidak overclaim; report negative/uncertain results; maintain significant figures; conclusion mengikuti method, diagnostics, evidence.

## Diagnostics
Tautkan kalimat ke output table/figure, residual/assumption checks, uncertainty, dan scope dataset.

## Failure conditions
Jika provenance, method, atau diagnostics tidak ada, batasi ke deskripsi dan tandai review required.

## Output contract
`results.md` dan `interpretation.md` dengan section/result-status yang eksplisit.

## Human checkpoint
Peneliti memutuskan makna ilmiah dan kesimpulan final.

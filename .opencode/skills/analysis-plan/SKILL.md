---
name: analysis-plan
description: Menetapkan rencana analisis sebelum hasil tersedia dan membedakan pendekatan kuantitatif, kualitatif, pemodelan, dan simulasi.
---

## Purpose
Membuat keputusan analisis transparan sebelum melihat/menafsirkan hasil.

## When to use
Setelah research question, desain, variabel/data, dan metode collection diketahui.

## Input requirements
Perlu struktur data yang diperkirakan, unit analisis, outcome, sampling/desain, hipotesis atau tujuan eksplorasi, dan perangkat/metode yang tersedia.

## Decision logic
Pilih antara descriptive, inferential, modeling, qualitative, numerical/simulation, dan uncertainty analysis berdasarkan pertanyaan dan desain. Nyatakan asumsi, missing data, exclusions, diagnostics, effect/uncertainty reporting, dan batas inferensi. Jangan memilih uji tanpa memahami desain.

## Workflow
1. Petakan setiap pertanyaan ke variabel/teks dan analisis.
2. Tentukan preprocessing dan aturan eksklusi sebelum hasil.
3. Nyatakan model/metode dan asumsi/diagnostik relevan.
4. Tetapkan output pelaporan, robustness/sensitivity checks, dan batas interpretasi.

## Quality checks
Rencana dapat dijalankan dengan desain/data; asumsi diperiksa; tidak ada hasil yang ditulis sebelum data ada.

## Failure / stop conditions
Jika desain, ukuran, atau sifat data belum jelas, nyatakan pilihan bersyarat dan minta konsultasi statistik/metode bila diperlukan.

## Output contract
`analysis-plan.md`: pertanyaan→data→langkah analisis→asumsi→diagnostik→output→batas.

## Human checkpoint
Peneliti menyetujui rencana sebelum analisis; setiap perubahan setelah melihat data dicatat beserta alasannya.

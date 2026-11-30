---
name: statistical-analysis
description: Memilih analisis statistik dasar berdasarkan pertanyaan, desain, tipe variabel, dan asumsi.
---

## Standar mutu lintas skill
Gunakan panduan khusus skill ini sebagai prosedur inti dan [standar mutu akademik](../../../policies/academic-quality.md) sebagai prinsip lintas tugas. Terapkan hanya langkah yang relevan. Untuk tugas mikro, jawab langsung di chat; buat file bila diminta atau berguna untuk pekerjaan lanjutan. Bedakan apa yang diperiksa/dijalankan dari asumsi atau saran, nyatakan batas yang berpengaruh, dan berhenti untuk meminta input hanya bila kekurangannya mengubah validitas atau arah hasil. Jaga hasil tetap dapat ditinjau manusia.

## Purpose
Menjawab pertanyaan data dengan metode proporsional dan asumsi terbuka.

## When to use
Untuk descriptive statistics, interval, correlation, regression sederhana, perbandingan grup, atau hypothesis test dasar.

## Input requirements
Perlu research/analysis question, definisi variabel dan units, sample size, desain/sampling, independence/repeated measures, serta tujuan inferensi.

## Method selection logic
Keyword bukan dasar cukup. Pertimbangkan tipe data, distribusi, independence, repeated measures, sample size, missingness, design, assumptions, effect size, dan target inference. Pilih deskriptif bila itu yang ditanyakan; inferensial hanya jika design mendukung.

## Workflow
1. Petakan pertanyaan ke variabel dan estimand.
2. Periksa desain, ukuran sampel, dan assumptions: normality, homoscedasticity, independence, linearity, influential observations bila relevan.
3. Sajikan metode utama, alasan, alternatif dan keterbatasan; checkpoint sebelum analisis inferensial.
4. Jalankan metode yang disetujui; laporkan estimate, units, uncertainty/interval, assumptions, dan diagnostics.

## Scientific checks
Bedakan SD, SE, CI, effect size, dan p-value; jangan menyimpulkan causality dari association. Jangan memakai uji saat asumsi penting belum ditangani.

## Diagnostics
Laporkan ukuran sampel analisis, exclusions/missing handling, assumption checks, confidence interval, convergence/error jika ada.

## Failure conditions
Jika desain/independence/units atau sample size tak jelas, batasi ke deskriptif atau berhenti dengan input yang dibutuhkan. Jangan memilih uji hanya karena nama variabel.

## Output contract
`analysis-plan.md`, script, tabel hasil, `analysis-review.md`, dan interpretasi dengan status data dan batasan.

## Human checkpoint
Peneliti menyetujui metode inferensial dan menafsirkan implikasi ilmiah; manusia menetapkan kesimpulan.

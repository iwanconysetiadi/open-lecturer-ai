---
name: scientific-plotting
description: Merancang dan membuat grafik ilmiah berdasarkan pertanyaan, data, units, uncertainty, dan traceability.
---

## Standar mutu lintas skill
Gunakan panduan khusus skill ini sebagai prosedur inti dan [standar mutu akademik](../../../policies/academic-quality.md) sebagai prinsip lintas tugas. Terapkan hanya langkah yang relevan. Untuk tugas mikro, jawab langsung di chat; buat file bila diminta atau berguna untuk pekerjaan lanjutan. Bedakan apa yang diperiksa/dijalankan dari asumsi atau saran, nyatakan batas yang berpengaruh, dan berhenti untuk meminta input hanya bila kekurangannya mengubah validitas atau arah hasil. Jaga hasil tetap dapat ditinjau manusia.

## Purpose
Menghasilkan grafik yang membantu pembaca menilai hubungan/data tanpa distorsi dekoratif.

## When to use
Untuk line, scatter, error bar, histogram, bar chart tepat guna, calibration, residual, time-series, parameter sweep, atau comparison plot.

## Input requirements
Perlu source data/script, question, x/y variables, units, comparison, uncertainty, output format/dimensi bila publikasi.

## Method selection logic
Pilih tipe sesuai struktur variabel dan pertanyaan. Buat graph contract: question, x, y, units, comparison, uncertainty, type, reason. Hindari 3D tanpa alasan, axis truncation misleading, seri berlebih, atau bar chart untuk kategori kontinu tanpa konteks.

## Workflow
1. Validasi source dan transformation.
2. Set label, units, caption/title, legend, limits, scale, uncertainty/error bars jika tersedia.
3. Periksa readability, color/grayscale accessibility, marker/line, meaningful axes, no misleading truncation.
4. Simpan hanya format yang diminta dan caption/metadata traceability.

## Scientific checks
Grafik harus menampilkan data yang benar, units/uncertainty, transformation, dan rentang yang tidak menyesatkan.

## Diagnostics
Simpan source/script/config/parameters serta caption dengan data-source path dan batas. Untuk publication quality, cek ukuran fisik, font, resolution/vector, line width, grayscale bila diminta.

## Failure conditions
Jika variabel/units/tujuan tidak jelas, tanyakan atau tampilkan plot eksploratif berlabel. Jangan menyembunyikan data atau uncertainty.

## Output contract
File figure dan `figXX-caption.md`; simpan hanya extension yang diminta (mis. PNG atau PDF/SVG bila sesuai).

## Human checkpoint
Pengguna memeriksa graph contract dan interpretasi sebelum figur dipakai di report/manuscript.

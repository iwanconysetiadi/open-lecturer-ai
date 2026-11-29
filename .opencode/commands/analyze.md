---
description: Memeriksa data dan memandu analisis ilmiah yang dapat diulang.
agent: lecturer-lead
---

Bantu saya menganalisis data ini: $ARGUMENTS

Jika file sudah dilampirkan/ditunjuk, jangan minta unggah ulang. Jika belum ada tujuan, tanyakan apa yang ingin diketahui dengan bahasa sederhana.

1. Gunakan `data-inspection` untuk meringkas bentuk, kolom, tipe, units, missing/duplicates/ranges, dan pola waktu tanpa mengubah raw data.
2. Gunakan `data-validation` dan pilih tepat satu status: `VALID`, `WARNING`, `REQUIRES REVIEW`, atau `INVALID FOR REQUESTED ANALYSIS`. Jangan mengganti label ini dengan verdict buatan sendiri. Tampilkan **observed issue**, **suggested action**, **impact**, dan **human decision** hanya untuk temuan yang relevan.
3. Identifikasi variabel, units, measurement design, dan tujuan. Rekomendasikan metode dengan `statistical-analysis` atau skill lain yang cocok; jelaskan alasan, assumptions, alternatif, dan batas.
4. **Checkpoint sebelum analisis utama:** minta persetujuan manusia sebelum menjalankan uji statistik, fitting atau perbandingan model, menghitung diagnostik yang bergantung pada model (termasuk R²/residual), atau melakukan data cleaning/exclusion/imputation/filtering/normalization. Sebelum persetujuan, rekomendasi metode harus bersifat konseptual; jangan menghitung hasil model sebagai “inspeksi” atau “pemeriksaan awal”. Untuk ringkasan deskriptif eksplisit tanpa transformasi, checkpoint dapat ringan dan metode tetap dicatat.
5. Setelah disetujui, gunakan `scientific-python`, jalankan analisis, lalu `analysis-diagnostics`, `scientific-plotting`, `result-interpretation`, `scientific-validation` sesuai relevansi.

Jangan hapus/mengubah outlier, missing values, duplicates, atau raw file secara diam-diam. Jika dependency/format tak didukung, jelaskan opsi sederhana; jangan menginstal dependency otomatis. CSV didahulukan; untuk XLSX periksa reader yang tersedia dan tawarkan export CSV bila tidak tersedia. Lindungi data sensitif.

Untuk tahap inspeksi/checkpoint, kecuali pengguna meminta laporan rinci, berikan ringkasan ringkas (maksimal sekitar 300 kata): status validasi, temuan yang berdampak pada analisis, batas/metadata yang diperlukan, metode kandidat, dan keputusan yang diminta. Jangan mengulang detail yang sudah jelas dari config atau README.

Simpan hasil terpilih di `workspace/<project>/`: `PROJECT.md`, `analysis/data-inspection.md`, `analysis/data-validation.md`, `analysis/analysis.py`, `analysis/README.md`, `results/summary.csv`, `results/parameters.csv`, `figures/`, `results.md`, `review/analysis-review.md`. Buat hanya yang diperlukan. Pertahankan raw data; source, transformasi, script, versi/metode, diagnostics, tabel, grafik, dan interpretasi harus dapat ditelusuri. Kesimpulan ilmiah final memerlukan peneliti.

# Review analisis demo kalibrasi

## Status

Contoh demonstratif, belum merupakan analisis pengukuran laboratorium. `sample-data.csv` dan `sample-timeseries.csv` bersifat sintetis.

## Cakupan yang diperiksa

- Script membaca CSV dan menghentikan proses jika kolom wajib hilang, nilai kosong ditemukan, kunci replikasi berulang, atau tegangan demo negatif.
- Script mempertahankan file sumber; agregasi, tabel, grafik, dan metadata ditulis ke output terpisah.
- Fit linear berbobot diterapkan pada mean lima level konsentrasi sesuai `fit_target` dan `weighting` di config. Bentuk model dipilih sebelumnya untuk ilustrasi, bukan hasil seleksi model.
- Type B memakai lebar interval rectangular sintetis `0.001 V`, sehingga `u_B = width/√12`. Komponen ini diperlakukan shared antar-replikasi dan tidak dibagi `√n`; ini asumsi demo, bukan spesifikasi alat.
- Residual dan reduced chi-square dilaporkan sebagai diagnostics terbatas. Lima level tidak cukup untuk membuktikan validitas model atau sensor.
- Empat figure menyertakan unit dan caption yang menyebut sumber serta batas interpretasi. Figure uncertainty menggunakan panel terpisah agar besarnya terlihat pada skala yang jujur.

## Keputusan manusia sebelum penggunaan nyata

Peneliti perlu memeriksa provenance dan izin data, definisi besaran dan unit, validitas instrumen, desain replikasi, model pengukuran, sumber Type B, independensi kontribusi, pemilihan model dan bobot, diagnostics yang memadai, serta kesesuaian pelaporan. Jangan menggunakan angka contoh ini untuk kalibrasi, prediksi, atau kesimpulan empiris.

## Reproduksi

Jalankan `python examples/data-analysis/calibration/analysis.py` dari root repository. Script menulis ulang output demo yang dihasilkan, tetapi tidak memodifikasi CSV sumber. Paket yang dibutuhkan dicatat pada README dan versi yang terdeteksi dicatat di `analysis/analysis-metadata.json`.

# Menganalisis Data

## Tujuan
Membuat analisis yang dapat diulang dan memisahkan data, asumsi, perhitungan, serta interpretasi.

## Coba
CSV latihan sudah tersedia di `datasets/sensor-calibration.csv`. Buka proyek di OpenCode Desktop, lalu kirim prompt berikut:

```text
Gunakan @data-analysis untuk menganalisis datasets/sensor-calibration.csv.
Jelaskan kolom dan satuannya, buat model kalibrasi sederhana, periksa residual, dan tulis langkah agar analisis dapat diulang.
Nyatakan asumsi dan keterbatasan. Jangan menyebut data latihan ini sebagai pengukuran nyata.
Jawab dalam bahasa Indonesia.
```

## Jika berhasil
Hasil menyebut satuan, model dan asumsi, pemeriksaan residual, serta batas penggunaan data. Contoh hasil ada di `example-output.md`.

## Sebelum menyimpulkan
Dataset ini sintetis dan hanya untuk latihan. Jalankan ulang perhitungan atau gunakan skrip [calibration_analysis.py](../../examples/data-analysis/calibration_analysis.py), lalu tinjau interpretasinya sebelum melaporkan hasil ilmiah.

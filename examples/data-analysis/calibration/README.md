# Demo analisis kalibrasi (data sintetis)

Demo ini memperlihatkan alur CSV → validasi → fit linear berbobot pada rata-rata replikasi → uncertainty sederhana → diagnostics → tabel dan grafik. **Semua angka pada `sample-data.csv` dibuat khusus sebagai contoh sintetis; bukan pengukuran sensor atau hasil eksperimen.**

## Cara menjalankan

1. Pasang Python jika belum tersedia.
2. Pastikan `numpy`, `scipy`, `pandas`, dan `matplotlib` tersedia di lingkungan Python Anda. Starter tidak memasang paket otomatis.
3. Dari folder repository, jalankan `python examples/data-analysis/calibration/analysis.py`.
4. Buka `results.md`, tabel dalam `results/`, dan grafik/caption di `figures/`.

Jika modul belum ada, minta bantuan administrator atau gunakan lingkungan Python yang sudah menyediakannya; tidak ada konversi data mentah. Pengguna OpenCode dapat meminta `/analyze` pada CSV dengan memberikan tujuan analisis.

## Interpretasi batas

Model linear sudah ditetapkan untuk demonstrasi kalibrasi sederhana dan tidak dipilih karena R² tertinggi. Fit memakai mean per konsentrasi dengan weighting dan target yang tercatat dalam `analysis/config.json`. Lebar interval rectangular Type B dan asumsi bahwa komponen tersebut shared antar-replikasi juga dicatat di config; keduanya hanya asumsi sintetis, bukan spesifikasi alat. R² dan reduced chi-square hanya ringkasan diagnostics; lima level kalibrasi terlalu sedikit untuk klaim inferensial atau generalisasi sensor.

Raw CSV tidak ditulis ulang. Output dapat dihapus dan dibentuk ulang dengan menjalankan script. Grafik contoh time-series dibuat dari dataset sintetis terpisah di `examples/scientific-graphs/`.

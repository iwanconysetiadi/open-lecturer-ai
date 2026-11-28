# Contoh keluaran: Kalibrasi Sensor

**Sumber data:** `datasets/sensor-calibration.csv`, dataset pengajaran sintetis berukuran kecil. Nilai bersifat ilustratif, bukan pengukuran instrumen nyata. Suhu dalam derajat Celsius dan tegangan dalam volt.

## Pertanyaan dan asumsi

Gunakan enam pasangan data yang disediakan untuk menjelaskan kalibrasi orde pertama pada 20–70 °C. Perlakukan suhu sebagai prediktor dan tegangan sebagai respons. Kecocokan deskriptif ini mengasumsikan hubungan linear pada rentang terukur; ini tidak menetapkan akurasi instrumen atau kinerja di luar rentang tersebut.

## Fit baseline

Kuadrat terkecil biasa (ordinary least squares) menghasilkan:

`voltage_V = 0.01994 * temperature_C + 0.01487`

Kemiringan (slope) kira-kira `0.01994 V/°C`; intersepnya `0.01487 V`. Galat akar kuadrat rata-rata (root-mean-square error) residual, menggunakan derajat kebebasan residual (`n - 2`), kira-kira `0.00177 V`. Residual absolut terbesar kira-kira `0.00273 V`. Ini menjelaskan kecocokan terhadap sampel sintetis kecil ini; ini bukan estimasi ketidakpastian instrumen.

## Pemeriksaan sebelum menggunakan model

1. Plot tegangan terhadap suhu dengan garis yang di-fit dan beri label satuan pada kedua sumbu.
2. Plot residual terhadap suhu; periksa kelengkungan, perubahan sebaran, dan titik berpengaruh.
3. Ulangi fit dari CSV dan simpan kode perhitungan serta versi perangkat lunak.
4. Jangan mengklaim keterulangan, ketidakpastian prediksi, atau ketertelusuran kalibrasi: tidak ada pengukuran replikat, ketidakpastian standar referensi, atau konteks instrumen nyata dalam dataset ini.
5. Perlakukan ekstrapolasi di luar 20–70 °C sebagai tidak didukung.

## Tinjauan dosen

Jalankan perhitungan secara independen, verifikasi pembulatan dan konvensi residual, dan ganti data sintetis dengan dataset yang disetujui dan sesuai sebelum menyajikan kesimpulan empiris.

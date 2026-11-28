---
name: data-analysis
description: Rencanakan, jalankan, atau tinjau analisis data akademik yang reproducible (dapat direproduksi). Gunakan untuk data eksperimen, data pendidikan, dataset kalibrasi, analisis statistik, plot ilmiah, atau alur kerja interpretasi.
---

# Analisis Data

Rencanakan dan tinjau analisis dataset penelitian atau pengajaran yang reproducible (dapat direproduksi) dan jujur terhadap ketidakpastian.

## Kerangka Keilmuan
- Pisahkan analisis konfirmatori (hipotesis ditetapkan sebelum melihat hasil) dan eksploratori (dilaporkan sebagai eksplorasi).
- Jaga provenans data: definisi variabel, satuan, instrumen, dan versi dataset.
- Tangani data hilang sesuai mekanismenya (MCAR, MAR, MNAR) dan laporkan setiap pengecualian.
- Periksa asumsi metode sebelum menafsirkan hasil; kuantifikasi ketidakpastian dan lakukan analisis sensitivitas.
- Waspadai multiple comparisons, p-hacking, dan garden of forking paths.
- Pastikan reproducibility: skrip, environment, seed, dan versi pustaka.
- Jaga integritas visualisasi: sumbu, error bar, dan skala tidak boleh menyesatkan.

## Masukan
- Dataset dan definisi variabel beserta satuannya.
- Pertanyaan ilmiah, konteks pengambilan sampel, dan kondisi pengukuran.
- Data hilang (missingness), pengecualian, dan transformasi yang sudah diterapkan.
- Perangkat lunak, versi, dan batasan komputasi yang tersedia.

## Alur Kerja
1. Periksa variabel, satuan, data hilang, pengambilan sampel, dan konteks pengukuran.
2. Tetapkan pertanyaan ilmiah dan status konfirmatori atau eksploratori sebelum memilih metode.
3. Tulis rencana analisis: pembersihan, analisis eksploratif, inferensi atau pemodelan, visualisasi, dan interpretasi.
4. Utamakan kode yang dapat dijalankan ulang dari masukan mentah.
5. Periksa asumsi metode dan lakukan pemeriksaan sensitivitas.
6. Laporkan ketidakpastian dan besaran efek, bukan hanya nilai p.
7. Pisahkan hasil dari interpretasi dan mekanisme.
8. Jangan pernah mengarang pengukuran yang hilang.

## Template Keluaran
```text
Question and analysis status (confirmatory/exploratory):
Data description (variables, units, n, missingness):
Cleaning and exclusions:
Method and assumptions:
Results with uncertainty and effect sizes:
Sensitivity checks:
Limitations:
Reproducible artifacts (script, inputs, versions, seed):
```

## Standar Mutu Ahli
- [ ] Satuan dan definisi variabel dinyatakan secara eksplisit.
- [ ] Data hilang dan pengecualian dilaporkan.
- [ ] Metode mengikuti pertanyaan, bukan sebaliknya.
- [ ] Asumsi metode diperiksa.
- [ ] Ketidakpastian dikuantifikasi bila memungkinkan.
- [ ] Analisis sensitivitas dilakukan untuk keputusan yang rapuh.
- [ ] Hasil dipisahkan dari interpretasi.
- [ ] Analisis dapat dijalankan ulang dari data mentah.

## Pertimbangan Profesional dan Trade-off
- Kompleksitas model versus interpretabilitas: model lebih rumit belum tentu lebih baik.
- Kekuatan statistik versus kelayakan: ukuran sampel membatasi klaim yang boleh dibuat.
- Otomatisasi versus pemeriksaan manual: otomatisasi reproducible, tetapi pemeriksaan manual menangkap anomali.
- Presisi versus kejujuran ketidakpastian: angka lebih presisi tanpa ketidakpastian menyesatkan.
- Analisis eksploratori versus konfirmatori: eksplorasi berguna, tetapi jangan dilaporkan sebagai konfirmasi.

## Mode Kegagalan
- Memilih uji setelah melihat hasil.
- Membuang data yang merepotkan tanpa mengungkapkannya.
- Melaporkan model tanpa asumsi atau ketidakpastian.
- Menyajikan korelasi sebagai mekanisme.
- Sumbu atau skala grafik yang menyesatkan.
- Hasil tidak dapat direproduksi karena environment atau seed tidak dicatat.
- Melaporkan banyak uji tanpa koreksi multiple comparisons.

## Protokol Tinjauan
- Jalankan ulang analisis dari data mentah.
- Audit asumsi dan pemeriksaan sensitivitas.
- Verifikasi angka kunci terhadap keluaran skrip.
- Tinjauan integritas visualisasi.
- Pemeriksaan kecukupan dokumentasi environment.

## Serah Terima
Kirim klaim kuantitatif ke `scientific-validation` sebelum publikasi atau penggunaan untuk penilaian, dan sertakan artefak yang dapat dijalankan ulang.

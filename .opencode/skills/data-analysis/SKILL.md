---
name: data-analysis
description: Rencanakan, jalankan, atau tinjau analisis data akademik yang reproducible (dapat direproduksi). Gunakan untuk data eksperimen, data pendidikan, dataset kalibrasi, analisis statistik, plot ilmiah, atau alur kerja interpretasi.
---

# Analisis Data

Rencanakan dan tinjau analisis dataset penelitian atau pengajaran yang reproducible (dapat direproduksi).

## Masukan
- Dataset dan definisi variabel beserta satuannya.
- Pertanyaan ilmiah, konteks pengambilan sampel, dan kondisi pengukuran.
- Data hilang (missingness), pengecualian, dan transformasi yang sudah diterapkan.

## Alur Kerja
1. Periksa variabel, satuan, data hilang, pengambilan sampel, dan konteks pengukuran.
2. Tetapkan pertanyaan ilmiah sebelum memilih metode.
3. Pisahkan pembersihan data, analisis eksploratif, inferensi atau pemodelan, visualisasi, dan interpretasi.
4. Utamakan kode yang dapat dijalankan ulang dari masukan mentah.
5. Laporkan asumsi, ketidakpastian, dan pemeriksaan sensitivitas.
6. Jangan pernah mengarang pengukuran yang hilang.

## Template Keluaran
```text
Question:
Data description (variables, units, n, missingness):
Cleaning and exclusions:
Method and assumptions:
Results with uncertainty:
Sensitivity checks:
Limitations:
Reproducible artifacts (script, inputs, versions):
```

## Daftar Periksa Mutu
- [ ] Satuan dan definisi variabel dinyatakan secara eksplisit.
- [ ] Data hilang dan pengecualian dilaporkan.
- [ ] Metode mengikuti pertanyaan.
- [ ] Ketidakpastian dikuantifikasi bila memungkinkan.
- [ ] Hasil dipisahkan dari interpretasi.

## Pola yang Harus Dihindari
- Memilih uji setelah melihat hasil.
- Membuang data yang merepotkan tanpa mengungkapkannya.
- Melaporkan model tanpa asumsi atau ketidakpastian.
- Menyajikan korelasi sebagai mekanisme.

## Serah Terima
Kirim klaim kuantitatif ke `scientific-validation` sebelum publikasi atau penggunaan untuk penilaian.

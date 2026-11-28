# Contoh Handout LaTeX: Gas Ideal

PDF satu halaman ini adalah contoh hasil yang benar-benar dikompilasi dari `main.tex` dengan XeLaTeX. Angka berasal dari contoh latihan di tutorial proyek; contoh ini tidak menggunakan sitasi atau tabel eksternal.

## Bangun ulang

Jalankan dari folder ini. Perintah langsung ke XeLaTeX dipakai agar contoh tidak bergantung pada Perl untuk menjalankan `latexmk`:

```text
xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=contoh-produksi main.tex
```

Untuk proyek yang memakai referensi silang, jalankan XeLaTeX kembali sampai log tidak meminta kompilasi ulang. PDF contoh ini: `build/contoh-produksi.pdf`.

## Status

- Engine: XeLaTeX.
- Ruang kertas: A4, satu kolom.
- Isi: tujuan belajar, soal, asumsi, penyelesaian dengan satuan, cek pemahaman, dan catatan provenans.
- Tidak ada pustaka atau kebijakan institusi yang dikarang.
- Template generik ini belum disesuaikan dengan format institusi dan tetap memerlukan persetujuan dosen.

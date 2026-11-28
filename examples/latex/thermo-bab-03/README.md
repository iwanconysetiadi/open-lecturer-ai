# Diktat Termodinamika: Sifat Zat Murni

PDF mahasiswa final: `diktat-termodinamika-bab-03.pdf`.

## Bangun ulang

Jalankan dari folder ini agar daftar isi, sitasi, dan daftar pustaka terselesaikan:

```powershell
xelatex -interaction=nonstopmode -halt-on-error -jobname=diktat-termodinamika-bab-03 main.tex
bibtex diktat-termodinamika-bab-03
xelatex -interaction=nonstopmode -halt-on-error -jobname=diktat-termodinamika-bab-03 main.tex
xelatex -interaction=nonstopmode -halt-on-error -jobname=diktat-termodinamika-bab-03 main.tex
```

Dependensi: XeLaTeX, BibTeX, `fontspec`, `babel` Indonesia, `amsmath`, `booktabs`, `tikz`, `hyperref`, dan `siunitx`. Dokumen memakai TeX Gyre Termes bila tersedia, dengan Latin Modern sebagai fallback.

## Sumber sifat air

Nilai sifat air/uap pada contoh dan tabel dirujuk ke NISTIR 5078 yang menggunakan formulasi IAPWS-95. Untuk konteks formulasi industri, rujuk IAPWS-IF97. Sitasi lengkap dan tautan tersedia di bagian Daftar Pustaka pada PDF. Nilai yang dicetak dibulatkan; untuk desain teknik, gunakan formulasi dan ketelitian yang sesuai kebutuhan.

## Berkas proyek

- `main.tex`: halaman judul, tujuan belajar, dan struktur naskah.
- `sections/`: materi bab, contoh, diagram vektor, rangkuman, serta latihan.
- `references.bib`: sumber bibliografi proyek.
- `diktat-termodinamika-bab-03.pdf`: hasil final untuk dibaca dan dibagikan.

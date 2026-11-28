# Contoh Keluaran: PDF LaTeX

## Pohon proyek
```text
handout/
  main.tex
  sections/
    interference.tex
  figures/
    two-wave.pdf
  references.bib
  latexmkrc
```

## Build
```text
latexmk -pdf main.tex
```

## Ringkasan log yang diharapkan
```text
Latexmk: All targets are up-to-date
Output written on main.pdf (4 pages)
```

## Laporan QA
- Build bersih dari direktori auxiliary yang kosong.
- Tidak ada referensi atau sitasi tak terdefinisi.
- Font tertanam.
- Jumlah halaman: 4 dari 4 yang diizinkan.
- Entri daftar pustaka diverifikasi oleh dosen.
- Dua overfull box di bawah 2 pt diterima setelah ditinjau.

## Catatan
- Engine yang digunakan adalah pdflatex; beralih ke xelatex jika templat memerlukan font sistem.
- Dosen tetap menyetujui konten dan kepatuhan institusional.

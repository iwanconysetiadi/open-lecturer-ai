# Contoh Keluaran: Proyek LaTeX Diktat

Ini gambaran struktur yang mungkin dihasilkan. Nama berkas dan tata letak boleh berbeda; contoh ini tidak menyatakan bahwa sebuah PDF telah dibangun atau diperiksa.

```text
thermodynamics-handout/
  main.tex
  sections/
    chapter-01.tex
```

## Pemeriksaan yang diharapkan

- Perintah `latexmk -xelatex main.tex` menghasilkan `main.pdf`.
- Log tidak menunjukkan referensi silang yang belum terdefinisi.
- Persamaan dan karakter Indonesia tampil dengan benar.
- Tabel uap masih diberi tanda verifikasi jika edisi sumber belum diperiksa.
- Tidak ada sitasi atau angka sumber yang ditambahkan tanpa bukti.
- Dosen memeriksa halaman PDF, isi, sumber, dan pemisahan kunci jawaban sebelum membagikannya.

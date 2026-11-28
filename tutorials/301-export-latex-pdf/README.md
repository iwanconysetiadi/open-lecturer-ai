# Mengekspor PDF dengan LaTeX

## Tujuan
Membuat PDF dari proyek LaTeX dengan langkah build yang dapat diulang.

## Sebelum mulai
Pasang distribusi TeX (TeX Live, MiKTeX, atau MacTeX) dan `latexmk`. Untuk memakai daftar pustaka `biblatex`, Anda juga memerlukan `biber`.

## Coba
Buka proyek di OpenCode Desktop dan kirim prompt berikut. Sesuaikan bahasa, isi, dan batas halaman.

```text
/create-latex-pdf
Dokumen: handout kuliah satu kolom
Bahasa: Indonesia
Engine: pdflatex
Isi: bagian interferensi gelombang yang saya lampirkan
Batas halaman: 4
Jangan mengarang sitasi atau entri daftar pustaka.
```

## Buat PDF
Di terminal pada folder yang berisi `main.tex`, jalankan:

```text
latexmk -pdf main.tex
```

Perintah berhasil jika menghasilkan `main.pdf` tanpa referensi yang belum terdefinisi. Jika templat memakai font sistem atau karakter yang tidak didukung, minta penyesuaian engine.

## Sebelum dibagikan
Periksa PDF, persamaan, font, sitasi, jumlah halaman, dan log build. Contoh struktur proyek ada di `example-output.md`; isi tetap perlu persetujuan dosen.

Untuk contoh khusus diktat Termodinamika, lihat [tutorial LaTeX Termodinamika](../303-latex-thermodynamics/README.md).

# Contoh Pemanggilan Skill LaTeX

## Permintaan

```text
@latex-build-debug
Perbaiki galat pertama dari main.log. Jangan mengubah persamaan atau angka.
Jalankan ulang perintah build yang sama dan laporkan peringatan yang tersisa.
```

## Contoh bentuk jawaban yang diharapkan

> Ini contoh format laporan, bukan hasil build proyek nyata.

**Diagnosis:** `main.tex`, baris 18, memakai `align*` tetapi paket `amsmath` belum dimuat.

**Perubahan:** tambahkan `\usepackage{amsmath}` pada preambel. Tidak ada perubahan pada teks, angka, atau persamaan.

**Verifikasi:** jalankan kembali `latexmk -xelatex main.tex`. Laporkan status proses sebenarnya; jika berhasil, periksa log untuk referensi yang belum terdefinisi dan tinjau halaman PDF.

**Belum diperiksa:** kesesuaian isi ilmiah dan template institusi tetap perlu ditinjau dosen.

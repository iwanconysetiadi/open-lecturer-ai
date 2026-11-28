# Ekspor PDF dengan LaTeX

## Tujuan
Ubah konten akademik menjadi PDF siap cetak yang reproduksibel menggunakan proyek LaTeX yang bersih dan build yang terdokumentasi.

## Sebelum Anda mulai
- Instal distribusi TeX: TeX Live, MiKTeX, atau MacTeX.
- Pastikan engine tersedia: `pdflatex --version`, `xelatex --version`, atau `lualatex --version`.
- Instal `latexmk` dan, jika Anda menggunakan biblatex, `biber`.

## Coba

```text
/create-latex-pdf
Document: one-column article for a course handout
Language: English
Engine: pdflatex
Content: the wave-interference section
Page limit: 4
```

## Alur kerja
1. `latex-pdf` memilih class, engine, dan paket.
2. Ia membangun pohon proyek yang bersih dengan markup semantik.
3. Ia mengompilasi dengan `latexmk` dan menyelesaikan referensi serta daftar pustaka.
4. Ia meninjau log untuk referensi tak terdefinisi, overfull box, dan masalah font.
5. `scientific-validation` memeriksa konten sebelum rilis.

## Perintah build

```text
latexmk -pdf main.tex
```

Gunakan `-xelatex` atau `-lualatex` ketika dokumen memerlukan Unicode atau font sistem.

## Capaian pembelajaran
Anda seharusnya mampu memeriksa pohon proyek, mereproduksi build, dan menjelaskan mengapa PDF siap atau belum siap untuk didistribusikan.

Lihat `example-output.md` untuk contoh ringkas.

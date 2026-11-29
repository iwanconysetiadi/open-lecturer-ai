# 17 — Dokumen akademik dengan LaTeX

Untuk naskah yang membutuhkan tata letak akademik, persamaan, sitasi, atau hasil siap cetak, gunakan LaTeX sebagai source dokumen. PDF dibuat dengan mengompilasi `.tex`, bukan melalui Word atau DOCX. Simpan file `.tex` agar layout dapat diedit dan PDF dapat dibuat ulang.

Jika naskah awal berbentuk Markdown, pertahankan file tersebut. Buat `.tex` sebagai source layout tanpa menimpa isi sumber. DOCX tersedia hanya bila memang diminta, misalnya karena institusi menyediakan template Word.

## Alur utama: LaTeX ke PDF

Minta Lecturer Lead dengan bahasa biasa, misalnya:

```text
Siapkan workspace/nama-project/draft.md sebagai dokumen LaTeX untuk dicetak.
Pertahankan isi dan referensinya. Buat source .tex lalu compile menjadi PDF dari LaTeX.
Simpan kedua file final (.tex dan .pdf) di final/ dan periksa layout PDF.
```

Sebagai format awal, `/export` mengikuti `examples/export/main.tex`: dokumen `article` A4 11 pt berbahasa Indonesia, halaman judul dengan ringkasan dan metadata, daftar isi, header/footer, serta section bernomor. Sesuaikan dengan struktur naskah dan gunakan placeholder bila metadata belum tersedia. Template khusus dari pengguna tetap menjadi acuan bila diberikan.

Contoh memakai `inputenc`, `fontenc`, dan `lmodern`, sehingga `pdflatex` dapat digunakan bila tersedia dan kompatibel. Periksa engine dan paket sebelum compile; jangan memasang dependency tanpa diminta. Jika compile tidak dapat dilakukan, siapkan `.tex` bila diminta dan jelaskan keterbatasannya tanpa mengklaim PDF telah dibuat. Untuk template eksternal seperti ModernBasicBook, ikuti lisensi dan atribusinya.

## Pilih hasil yang diperlukan

- **`.tex`:** source LaTeX yang dapat diedit. Buat file tambahan seperti `sections/`, `figures/`, atau `.bib` hanya bila dokumen membutuhkannya.
- **`.pdf`:** hasil compile dari `.tex`. Dalam alur LaTeX, simpan `.tex` bersama PDF agar revisi dapat dibuat ulang.
- **`.docx`:** hanya jika pengguna meminta dokumen Word atau template institusi secara khusus.
- **`.md`:** pertahankan sebagai source teks jika itu yang sudah diberikan; jangan menimpanya.

## Pemeriksaan hasil

Jika PDF dapat dibuka atau dirender, periksa overflow, persamaan, lebar tabel, posisi dan caption figur, heading, halaman kosong, nomor halaman, bibliografi, serta keterbacaan. Compile sukses tidak menjamin tata letak benar. Jumlah halaman hanya dilaporkan setelah memeriksa PDF hasil render.

Contoh source awal ada di `examples/export/README.md`. Semua isi akademik, sitasi, data, dan kesimpulan harus tetap dapat diperiksa serta direvisi manusia.

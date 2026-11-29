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

Untuk buku, diktat, dan naskah panjang, `/export` memakai [ModernBasicBook](https://github.com/mkeet/BookTemplates/tree/main/ModernBasicBook) sebagai layout awal. Template memakai kelas `modernsimple` dan struktur book/chapter. Gunakan engine yang kompatibel dengan paket dan font upstream; jangan mengganti kelasnya atau memaksakan XeLaTeX/LuaLaTeX tanpa memeriksa kompatibilitasnya. Engine serta paket harus tersedia; starter tidak memasang dependency. Jika compile tidak dapat dilakukan, source `.tex` tetap dapat disiapkan bila diminta, dan keterbatasan dijelaskan tanpa mengklaim PDF telah dibuat.

ModernBasicBook dilisensikan CC BY-NC-SA 3.0. Pertahankan atribusi dan ketentuan lisensinya jika file template digunakan atau dimodifikasi. Naskah pengguna tetap milik pengguna.

## Pilih hasil yang diperlukan

- **`.tex`:** source LaTeX yang dapat diedit. Buat file tambahan seperti `sections/`, `figures/`, atau `.bib` hanya bila dokumen membutuhkannya.
- **`.pdf`:** hasil compile dari `.tex`. Dalam alur LaTeX, simpan `.tex` bersama PDF agar revisi dapat dibuat ulang.
- **`.docx`:** hanya jika pengguna meminta dokumen Word atau template institusi secara khusus.
- **`.md`:** pertahankan sebagai source teks jika itu yang sudah diberikan; jangan menimpanya.

## Pemeriksaan hasil

Jika PDF dapat dibuka atau dirender, periksa overflow, persamaan, lebar tabel, posisi dan caption figur, heading, halaman kosong, nomor halaman, bibliografi, serta keterbacaan. Compile sukses tidak menjamin tata letak benar. Jumlah halaman hanya dilaporkan setelah memeriksa PDF hasil render.

Contoh source awal ada di `examples/export/README.md`. Semua isi akademik, sitasi, data, dan kesimpulan harus tetap dapat diperiksa serta direvisi manusia.

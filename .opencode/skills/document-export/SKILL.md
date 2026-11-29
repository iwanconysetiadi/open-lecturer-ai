---
name: document-export
description: Menyiapkan source Markdown untuk ekspor terpilih ke LaTeX, DOCX, atau PDF dengan pemeriksaan hasil.
---

Markdown adalah canonical source: ringan, bisa dibaca/diedit, ramah Git, dan mudah diproses. File `.tex`, `.docx`, dan `.pdf` adalah target turunan; jangan menjadikannya satu-satunya source internal.

## Sebelum ekspor

Pastikan source dan satu target format diketahui. Pertahankan isi, heading, tabel, metadata, citation, caption/figure references, persamaan, dan bibliography. Jangan membuat citation yang tidak ada di source. Periksa struktur sebelum konversi dan catat tool/metode yang benar-benar digunakan.

- **Markdown:** source atau salinan format Markdown.
- **LaTeX:** cocok untuk dokumen panjang, diktat, persamaan banyak, atau notasi teknis. Siapkan struktur minimal (`main.tex` dan section terpisah bila panjang); buat `figures/` atau `.bib` hanya jika dibutuhkan.
- **DOCX:** cocok untuk dokumen yang akan diedit nonteknis. Periksa heading, tabel, persamaan, caption, dan page break.
- **PDF:** format distribusi, bukan source. Alur: source → render/compile → inspeksi visual → perbaikan → final PDF.

Jangan memasang dependency berat. Periksa apakah converter yang dibutuhkan sudah tersedia. Jika tidak, jelaskan pilihan paling mudah atau berikan instruksi yang cocok; jangan mengklaim ekspor berhasil.

## Visual QA

Jika DOCX/PDF dapat dirender atau dibuka, periksa overflow/clipping, persamaan, lebar tabel, posisi/caption figur, hierarchy heading, halaman kosong, nomor halaman, bibliography, dan keterbacaan. Conversion success tidak menjamin layout benar. Actual page count hanya berasal dari hasil render/compile, bukan perkiraan Markdown.

Simpan hanya target yang diminta di `final/`, pertahankan Markdown source, dan minta manusia memeriksa hasil sebelum berbagi/publikasi. Jangan mengubah klaim ilmiah saat memperbaiki format.

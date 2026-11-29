---
name: document-export
description: Menyiapkan source LaTeX dan PDF akademik hasil compile dengan pemeriksaan visual.
---

Untuk naskah akademik yang membutuhkan tata letak rapi, persamaan, tabel, sitasi, atau format siap cetak, LaTeX adalah source layout utama. PDF dibuat dengan mengompilasi `.tex`; jangan memakai Word/DOCX sebagai perantara. Pertahankan Markdown sumber bila ada, tetapi jangan menganggapnya sebagai source final layout bila pengguna meminta alur LaTeX.

## Sebelum ekspor

Pastikan file sumber diketahui. Untuk PDF, ikuti preferensi LaTeX: siapkan `.tex`, lalu hasilkan `.pdf` darinya. Jika pengguna hanya meminta `.tex`, jangan compile PDF kecuali diminta. Simpan source `.tex` bersama PDF agar dokumen dapat diedit dan dibuat ulang. DOCX hanya target opsional bila diminta eksplisit.

Pertahankan isi, heading, tabel, metadata, citation, caption/figure references, persamaan, dan bibliography. Jangan membuat citation yang tidak ada di source. Periksa struktur sebelum konversi dan catat tool/metode yang benar-benar digunakan.

- **LaTeX (`.tex`):** source layout yang dapat diedit. Gunakan struktur minimal; pisahkan section, `figures/`, atau `.bib` hanya bila panjang dan kebutuhan naskah memerlukannya.
- **PDF (`.pdf`):** format baca/distribusi yang dikompilasi dari `.tex`; bukan source untuk revisi layout berikutnya.
- **Markdown (`.md`):** pertahankan source yang sudah diberikan pengguna; jangan menimpanya saat membuat versi LaTeX.
- **DOCX (`.docx`):** buat hanya bila diminta, terutama saat pengguna perlu mengedit melalui pengolah kata.

Untuk buku, diktat, dan naskah panjang, gunakan template [ModernBasicBook](https://github.com/mkeet/BookTemplates/tree/main/ModernBasicBook) sebagai layout awal. Pertahankan susunan book/chapter dan paket yang disediakan template; jangan menggantinya dengan kelas artikel generik. Template ini berlisensi CC BY-NC-SA 3.0. Pertahankan atribusi dan ketentuan lisensinya jika file template digunakan atau dimodifikasi. Isi naskah pengguna tetap milik pengguna.

Periksa engine LaTeX dan paket yang tersedia sebelum compile. Pilih engine yang kompatibel dengan template dan dokumen; jangan mengutamakan XeLaTeX/LuaLaTeX secara otomatis bila template bergantung pada paket/font klasik. Jangan memasang dependency atau mengirim dokumen ke layanan eksternal tanpa diminta. Jika engine/paket tidak tersedia, siapkan `.tex` bila diminta dan berikan cara compile paling sederhana; jangan mengklaim PDF telah dibuat.

## Visual QA

Jika PDF dapat dirender atau dibuka, periksa overflow/clipping, persamaan, lebar tabel, posisi/caption figur, hierarki heading, halaman kosong, nomor halaman, bibliografi, dan keterbacaan. Compile sukses tidak menjamin layout benar. Jumlah halaman aktual hanya boleh dilaporkan setelah memeriksa PDF.

Simpan file final di `workspace/<nama-project>/final/`. Untuk alur PDF via LaTeX, simpan `.tex` dan `.pdf`; pertahankan source Markdown yang telah ada. Laporkan file, engine/metode, dan hal yang belum diverifikasi. Minta manusia memeriksa hasil sebelum berbagi atau publikasi. Jangan mengubah klaim ilmiah saat memperbaiki format.

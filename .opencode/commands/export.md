---
description: Siapkan artifact terpilih untuk Markdown, LaTeX, DOCX, atau PDF.
agent: lecturer-lead
---

Bantu menyiapkan ekspor artifact ini: $ARGUMENTS

Gunakan skill `document-export`. Jika sumber atau format target sudah jelas, jangan tanyakan ulang. Jika belum, tanyakan hanya sumber file dan satu format yang diinginkan (`.md`, `.tex`, `.docx`, atau `.pdf`). Jangan membuat semua format sekaligus.

Markdown adalah source utama yang mudah diedit. Periksa struktur, heading, tabel, persamaan, figur/caption, dan referensi tanpa menulis ulang isi ilmiah. Konversi hanya jika tool yang diperlukan sudah tersedia; jangan memasang dependency atau mengirim dokumen ke layanan eksternal tanpa diminta. Jika konverter tidak tersedia, berikan langkah paling sederhana yang tersedia dan jangan mengaku file telah dibuat.

- `.md`: pertahankan source Markdown.
- `.tex`: siapkan source LaTeX dan file referensi hanya jika memang dibutuhkan.
- `.docx`: target dokumen yang akan diedit pengguna non-teknis.
- `.pdf`: buat sebagai format distribusi dari source terpilih.

Setelah konversi, lakukan visual QA jika ada cara merender/melihat hasil: periksa overflow, persamaan, tabel, figur, heading, halaman kosong, nomor halaman, referensi, dan keterbacaan. Konversi sukses tidak menjamin layout baik. Jangan menyebut page count aktual sebelum dokumen dirender.

Simpan hanya format yang diminta ke `workspace/<nama-project>/final/` dan pertahankan source Markdown. Tampilkan file yang dibuat, format, metode/tool yang digunakan, hal yang belum terverifikasi, dan minta manusia memeriksa artifact akhir sebelum dibagikan atau dipublikasikan.

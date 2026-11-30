---
description: Siapkan source LaTeX dan hasil PDF akademik yang dapat diperiksa.
agent: lecturer-lead
---

Bantu menyiapkan dokumen dari artifact ini: $ARGUMENTS

Gunakan skill `document-export`. Untuk PDF akademik, gunakan alur LaTeX: siapkan `.tex`, lalu compile `.pdf` dari file tersebut. Jangan memakai Word/DOCX sebagai perantara. Simpan `.tex` agar layout tetap dapat diedit dan PDF dapat dibuat ulang. DOCX hanya dibuat jika diminta secara eksplisit.

Jika sumber belum jelas, tanyakan hanya file sumber. Jika tujuan PDF sudah jelas, jangan tanyakan format ulang. Jika target masih belum jelas, tanyakan apakah pengguna ingin source `.tex`, PDF hasil compile dari LaTeX, atau keduanya. Jangan membuat DOCX atau format lain tanpa diminta.

Sebelum menata, inventarisasi sumber, aset gambar, bibliography, dan metadata yang memang tersedia. Buat salinan kerja; jangan mengubah sumber pengguna. Jika ada konflik, kehilangan konten, referensi rusak, atau informasi yang memengaruhi isi, laporkan dan minta klarifikasi sebelum mengubahnya. Untuk perbaikan layout, pertahankan makna dan urutan isi.

Pertahankan isi akademik, data, citation, persamaan, tabel, figur/caption, dan referensi. Jangan menulis ulang klaim ilmiah saat menata dokumen. Jika sumbernya Markdown, pertahankan file itu dan buat `.tex` sebagai source layout; jangan menggantinya.

- `.tex`: source LaTeX yang dapat diedit; buat `main.tex` dan struktur tambahan hanya bila panjang/kebutuhan naskah memerlukannya.
- Gunakan format contoh di `examples/export/main.tex`: `article` A4 11 pt, Bahasa Indonesia, margin sekitar 2,5 cm, halaman judul dengan ringkasan dan metadata, daftar isi, header/footer, serta struktur section. Sesuaikan bagian yang tidak relevan dan jangan mengarang metadata atau ringkasan.
- `.pdf`: compile dari `.tex` memakai engine yang kompatibel dengan paket dokumen. Format contoh menggunakan `inputenc`, `fontenc`, dan `lmodern`, sehingga periksa ketersediaan `pdflatex` dan paket sebelum compile. Jika source atau template pengguna menentukan engine lain, ikuti kompatibilitasnya.
- `.docx`: hanya jika diminta; bukan jalur default untuk membuat PDF.
- `.md`: pertahankan source Markdown jika itu file sumber.

Jangan memasang dependency atau mengirim dokumen ke layanan eksternal tanpa diminta. Jika engine/paket yang dibutuhkan tidak tersedia, buat atau pertahankan `.tex` bila diminta dan jelaskan langkah compile yang bisa dilakukan; jangan mengaku PDF sudah dibuat.

Jika pengguna secara khusus meminta template eksternal seperti ModernBasicBook, ikuti lisensi dan atribusi template tersebut. Naskah pengguna tetap milik pengguna.

Jika PDF dapat dirender, lakukan visual QA: cek overflow, persamaan, tabel, figur/caption, heading, halaman kosong, nomor halaman, bibliografi, dan keterbacaan. Compile sukses tidak menjamin layout benar. Jangan menyebut jumlah halaman sebelum memeriksa PDF hasil render.

Untuk hasil PDF, lakukan build yang dapat diulang: compile ulang bila perlu untuk daftar isi, sitasi, dan cross-reference; periksa log untuk error, warning yang belum terselesaikan, referensi undefined, dan font/package bermasalah. Jika tersedia, ekstrak teks PDF dan bandingkan urutan/kelengkapan konten penting dengan sumber. Periksa semua aset dan file `.bib` terkemas di folder final atau gunakan path relatif yang valid. Jangan mengklaim PDF/A, aksesibilitas formal, atau kepatuhan penerbit telah terpenuhi tanpa pemeriksaan khusus.

Nyatakan status tiap gerbang: **konten dipertahankan**, **compile berhasil/gagal**, **QA visual dilakukan/tidak tersedia**, dan **isu terbuka**. Jika renderer atau alat pemeriksaan tidak tersedia, jelaskan batas tersebut secara spesifik; jangan menyatakan dokumen production-ready hanya karena compile berhasil.

Simpan file final yang diminta di `workspace/<nama-project>/final/`. Untuk permintaan PDF melalui LaTeX, simpan `.tex` sumber bersama `.pdf` hasil compile. Tampilkan file yang dibuat, engine/metode yang benar-benar digunakan, hal yang belum terverifikasi, dan minta manusia memeriksa artifact sebelum dibagikan atau dipublikasikan.

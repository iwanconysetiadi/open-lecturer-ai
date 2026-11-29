---
description: Siapkan source LaTeX dan hasil PDF akademik yang dapat diperiksa.
agent: lecturer-lead
---

Bantu menyiapkan dokumen dari artifact ini: $ARGUMENTS

Gunakan skill `document-export`. Untuk PDF akademik, gunakan alur LaTeX: siapkan `.tex`, lalu compile `.pdf` dari file tersebut. Jangan memakai Word/DOCX sebagai perantara. Simpan `.tex` agar layout tetap dapat diedit dan PDF dapat dibuat ulang. DOCX hanya dibuat jika diminta secara eksplisit.

Jika sumber belum jelas, tanyakan hanya file sumber. Jika tujuan PDF sudah jelas, jangan tanyakan format ulang. Jika target masih belum jelas, tanyakan apakah pengguna ingin source `.tex`, PDF hasil compile dari LaTeX, atau keduanya. Jangan membuat DOCX atau format lain tanpa diminta.

Pertahankan isi akademik, data, citation, persamaan, tabel, figur/caption, dan referensi. Jangan menulis ulang klaim ilmiah saat menata dokumen. Jika sumbernya Markdown, pertahankan file itu dan buat `.tex` sebagai source layout; jangan menggantinya.

- `.tex`: source LaTeX yang dapat diedit; buat `main.tex` dan struktur tambahan hanya bila panjang/kebutuhan naskah memerlukannya.
- Untuk buku, diktat, atau naskah panjang, gunakan template **ModernBasicBook**: https://github.com/mkeet/BookTemplates/tree/main/ModernBasicBook. Ikuti struktur kelas dan paket template; jangan menggantinya dengan layout artikel generik.
- `.pdf`: compile dari `.tex` memakai engine yang kompatibel dengan template dan paketnya. ModernBasicBook memakai kelas dan paket LaTeX klasik; periksa petunjuk upstream dan tool yang tersedia sebelum memilih engine. Jangan memaksa XeLaTeX/LuaLaTeX jika tidak kompatibel.
- `.docx`: hanya jika diminta; bukan jalur default untuk membuat PDF.
- `.md`: pertahankan source Markdown jika itu file sumber.

Jangan memasang dependency atau mengirim dokumen ke layanan eksternal tanpa diminta. Jika engine/paket yang dibutuhkan tidak tersedia, buat atau pertahankan `.tex` bila diminta dan jelaskan langkah compile yang bisa dilakukan; jangan mengaku PDF sudah dibuat.

ModernBasicBook berlisensi CC BY-NC-SA 3.0. Pertahankan atribusi dan ketentuan lisensinya jika file template digunakan atau dimodifikasi. Naskah pengguna tetap milik pengguna.

Jika PDF dapat dirender, lakukan visual QA: cek overflow, persamaan, tabel, figur/caption, heading, halaman kosong, nomor halaman, bibliografi, dan keterbacaan. Compile sukses tidak menjamin layout benar. Jangan menyebut jumlah halaman sebelum memeriksa PDF hasil render.

Simpan file final yang diminta di `workspace/<nama-project>/final/`. Untuk permintaan PDF melalui LaTeX, simpan `.tex` sumber bersama `.pdf` hasil compile. Tampilkan file yang dibuat, engine/metode yang benar-benar digunakan, hal yang belum terverifikasi, dan minta manusia memeriksa artifact sebelum dibagikan atau dipublikasikan.

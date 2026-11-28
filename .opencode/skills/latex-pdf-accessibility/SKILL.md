---
name: latex-pdf-accessibility
description: Improve and audit LaTeX PDF navigation and accessibility, including semantic structure, language, metadata, bookmarks, text extraction, and honest reporting of tagging limits.
---

# Navigasi dan Aksesibilitas PDF LaTeX

Tingkatkan akses dan navigasi dokumen dengan fitur yang benar-benar didukung oleh engine dan paket yang digunakan.

## Alur kerja
1. Identifikasi engine, class, bahasa dokumen, target pembaca, dan batasan institusi.
2. Gunakan heading semantik berurutan, teks tautan yang bermakna, caption, label, dan bahasa dokumen yang benar.
3. Isi metadata judul, penulis sesuai informasi pengguna, subjek, dan bahasa; jangan mengarang identitas.
4. Pastikan bookmark PDF mengikuti struktur dokumen dan karakter Unicode dapat dicari/diekstrak.
5. Untuk gambar bermakna, sediakan deskripsi tekstual yang sesuai dukungan toolchain. Jangan menyebut PDF aksesibel sepenuhnya hanya karena memiliki bookmark.
6. Periksa urutan baca, kontras, teks ekstraksi, tautan, dan struktur tag dengan pemeriksa yang tersedia. Laporkan pemeriksaan yang tidak dapat dilakukan.
7. Jangan mengubah isi atau template institusi yang diwajibkan tanpa persetujuan.

## Keluaran
- Perubahan struktur/metadata dan engine/paket yang dipakai.
- Hasil pemeriksaan navigasi, ekstraksi teks, tag, dan deskripsi gambar.
- Batasan aksesibilitas yang masih ada dan langkah verifikasi manual.

Klaim kepatuhan PDF/UA atau aksesibilitas penuh hanya boleh dibuat setelah pengujian terhadap standar dan alat yang relevan.

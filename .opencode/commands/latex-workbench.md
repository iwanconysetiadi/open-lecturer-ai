---
description: Kerjakan satu tugas LaTeX dari konversi materi sampai pemeriksaan PDF
agent: typesetting-engineer
---

Kerjakan tugas LaTeX yang diminta di berkas workspace agar hasilnya langsung bisa ditinjau atau dibangun. Pahami mode dari pesan pengguna; jika belum disebutkan, simpulkan dari permintaan. Jangan sekadar menjelaskan langkah.

Pilih panduan terarah yang relevan: konversi sumber (`latex-source-conversion`), perbaikan build (`latex-build-debug`), audit tabel (`latex-table-provenance`), audit pustaka (`latex-reference-audit`), paket ujian (`latex-exam-packaging`), gambar (`latex-figures`), atau aksesibilitas (`latex-pdf-accessibility`). Muat hanya panduan yang diperlukan, ditambah `@latex-pdf`; untuk klaim ilmiah gunakan `@scientific-validation`.

Pakai asumsi aman dan lanjutkan jika informasi opsional belum ada. Tanyakan hanya jika ada keputusan yang tidak dapat disimpulkan dan berpengaruh nyata pada isi/hasil. Jangan menebak fakta, kebijakan kampus, sumber, data, atau isi tabel. Kompilasi dan periksa PDF bila tool tersedia; jika tidak, nyatakan batasnya secara jelas.

## Contoh

```text
/latex-workbench
Mode: konversi sumber
Ubah bab.md menjadi proyek LaTeX berbahasa Indonesia. Pertahankan tabel dan tanda sumber; jangan mengarang nilai yang hilang. Buat berkasnya dan beri tahu perintah untuk menghasilkan PDF.
```

Mode lain: `debug build`, `audit tabel uap`, `audit referensi`, `paket kuis`, `buat diagram`, atau `periksa aksesibilitas PDF`.

---
description: Buat atau perbaiki berkas proyek LaTeX akademik dan siapkan PDF untuk diperiksa
agent: typesetting-engineer
---

Gunakan @latex-pdf. Kerjakan berkas proyek di workspace yang sedang dibuka; jangan berhenti pada penjelasan atau kerangka jika pengguna meminta dokumen jadi. Simpulkan jenis dokumen, bahasa, dan engine dari konteks bila bisa. Pakai default yang aman (handout satu kolom, XeLaTeX untuk teks Unicode Indonesia) dan sebutkan asumsi tersebut. Tanyakan hanya hal yang benar-benar menghalangi pembuatan berkas; template yang belum diberikan tidak boleh menghambat draf generik yang mudah diganti.

Pertahankan isi dan provenans sumber. Jangan mengarang sitasi, angka, data tabel, atau kebijakan kampus. Gunakan placeholder yang jelas jika informasi memang belum tersedia. Pilih skill khusus hanya jika tugas memerlukannya: `latex-source-conversion`, `latex-build-debug`, `latex-table-provenance`, `latex-reference-audit`, `latex-exam-packaging`, `latex-figures`, atau `latex-pdf-accessibility`. Untuk konten ilmiah, minta tinjauan `@scientific-validation` sebelum menyatakan siap digunakan.

Bangun PDF bila toolchain terpasang. Jika tidak, tetap buat berkas sumber yang lengkap, berikan perintah build, dan tandai PDF belum dibuat. Jangan mengklaim kompilasi atau pemeriksaan visual yang belum dilakukan.

Kembalikan tautan berkas yang dibuat/diubah, asumsi, cara menjalankan build, hasil QA, serta butir yang harus diperiksa dosen.

## Contoh prompt
```text
/create-latex-pdf
Document: one-column article for a course handout
Language: English
Engine: pdflatex
Content: the wave-interference section
Page limit: 4
```

## Keluaran yang diharapkan
- Berkas proyek lengkap: `main.tex`, bagian, aset, dan daftar pustaka bila diperlukan.
- Preamble yang sesuai engine, bahasa, dan template yang tersedia.
- Perintah build yang dapat disalin serta status nyata kompilasi.
- Laporan QA dan butir yang masih memerlukan keputusan dosen.

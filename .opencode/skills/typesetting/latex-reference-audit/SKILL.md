---
name: latex-reference-audit
description: Audit citations and bibliography entries in LaTeX for traceability, source support, citation-key consistency, and missing metadata without inventing references.
---

# Audit Sitasi dan Daftar Pustaka LaTeX

Pastikan pembaca dapat melacak klaim ke sumber yang benar. Kehadiran entri `.bib` tidak dengan sendirinya membuktikan kebenaran sitasi.

## Alur kerja
1. Inventarisasi perintah sitasi dalam `.tex`, kunci di `.bib`, dan backend yang dipakai (`biblatex`/biber atau BibTeX/natbib).
2. Temukan kunci hilang, duplikat, tidak dipakai, metadata kosong, dan perintah sitasi yang tidak cocok dengan backend.
3. Cocokkan metadata dengan sumber asli atau rekaman yang disediakan. Jika perlu penelusuran, gunakan penerbit, DOI, katalog, atau repositori resmi; bedakan metadata terverifikasi dari klaim yang didukung sumber.
4. Periksa apakah sumber benar-benar mendukung klaim yang dirujuk, bukan hanya topiknya serupa.
5. Jangan menyusun judul, penulis, DOI, halaman, tahun, atau isi sumber dari dugaan. Catat kekosongan sebagai TODO berlabel.
6. Berikan perintah kompilasi bibliografi yang sesuai backend dan jalankan bila tersedia.

## Keluaran
- Temuan sitasi yang rusak atau tidak terlacak.
- Metadata yang diverifikasi dan sumber pengecekannya.
- Entri yang masih menunggu informasi pengguna.
- Status resolusi sitasi di hasil build.

Keputusan relevansi dan kecukupan pustaka tetap memerlukan penilaian dosen atau peneliti.

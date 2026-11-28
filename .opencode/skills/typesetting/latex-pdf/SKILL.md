---
name: latex-pdf
description: Bangun PDF akademik yang reproducible (dapat direproduksi) dan profesional dari sumber LaTeX, termasuk artikel, laporan, tesis, slide, ujian, dan dokumen kurikulum. Gunakan ketika dosen menginginkan PDF yang sudah ditata (typeset), proyek LaTeX, atau dokumen siap cetak.
---

# Produksi PDF dengan LaTeX

Hasilkan PDF akademik siap cetak dari sumber LaTeX yang dikendalikan versi, dengan standar penata huruf profesional dan sarjana yang teliti.

## Kerangka Keilmuan
- Pisahkan konten dari presentasi: gunakan markup semantik, bukan pengaturan spasi manual.
- Utamakan build yang reproducible (dapat direproduksi): engine yang dipin, latexmk, dan struktur proyek (project tree) yang bersih.
- Kualitas tipografi adalah bagian dari kredibilitas akademik: hierarki konsisten, font tertanam (embedded), dan referensi yang benar.
- Integritas daftar pustaka tidak bisa ditawar: jangan pernah mengarang entri.
- Aksesibilitas dan metadata penting untuk penggunaan institusional dan pengarsipan.
- Ikuti template institusi bila ada; tingkatkan tipografi tanpa melanggar kepatuhan.

## Masukan
- Jenis dokumen: artikel, laporan, tesis, slide beamer, ujian, RPS, atau handout.
- Sumber konten dan struktur yang diperlukan.
- Template atau class yang diwajibkan institusi, jika ada.
- Persyaratan bahasa dan aksara (misalnya bahasa Indonesia atau Inggris).
- Sumber daftar pustaka, gambar, tabel, satuan, dan batas halaman.
- Engine target dan distribusi TeX yang tersedia di mesin.

## Pemilihan Toolchain
- Gunakan `pdflatex` untuk dokumen aksara Latin standar dengan font Type 1.
- Gunakan `xelatex` atau `lualatex` dengan `fontspec` untuk Unicode, font sistem, atau aksara kompleks.
- Gunakan `latexmk -pdf`, `latexmk -xelatex`, atau `latexmk -lualatex` untuk menjalankan ulang secara otomatis.
- Gunakan `biber` dengan `biblatex`, atau `bibtex` dengan `natbib`, tetapi jangan mencampur backend.
- Periksa engine sebelum kompilasi; jika tidak ada engine yang terpasang, serahkan proyek siap kompilasi dengan instruksi build yang tepat.

## Alur Kerja
1. Pastikan jenis dokumen, template, bahasa, engine, dan batas halaman.
2. Buat struktur yang bersih: `main.tex`, `sections/`, `figures/`, `references.bib`, dan file build atau `latexmkrc`.
3. Atur document class dan hanya paket yang benar-benar diperlukan.
4. Konfigurasikan bahasa, font, geometry, microtype, header, dan metadata.
5. Gunakan struktur semantik: sections, label, `\ref`, `\autoref` atau `\cref`, dan `\cite`.
6. Tata persamaan dengan `amsmath`, satuan dengan `siunitx`, tabel dengan `booktabs`, dan gambar sebagai PDF vektor.
7. Pastikan entri daftar pustaka terverifikasi; jangan sertakan placeholder atau sitasi sementara pada berkas final.
8. Kompilasi dengan latexmk, selesaikan referensi dan daftar pustaka, dan perbaiki semua galat.
9. Periksa peringatan: referensi tak terdefinisi, sitasi hilang, overfull box, dan masalah font.
10. Verifikasi PDF: jumlah halaman, font tertanam, metadata, bookmark, teks dapat diekstrak, serta tata letak setiap halaman melalui render visual.
11. Catat perintah build dan versi engine yang tepat.

## Template Keluaran
```text
Project tree:
main.tex
sections/
figures/
references.bib
latexmkrc or build command

Build:
latexmk -pdf main.tex

QA checklist:
- Compiles from a clean tree
- No undefined references or citations
- Fonts embedded
- Page limit respected
- Bibliography verified
- Metadata and bookmarks present
```

## Standar Mutu Ahli
- [ ] Build dapat direproduksi dari checkout yang bersih.
- [ ] Tidak ada spasi manual atau referensi silang yang di-hardcode.
- [ ] Semua sitasi dan referensi terselesaikan; tidak ada entri yang dikarang.
- [ ] Font tertanam dan tipografi konsisten.
- [ ] Tabel dan gambar mengikuti konvensi akademik.
- [ ] Satuan dan persamaan ditata dengan paket khusus.
- [ ] Metadata PDF, bookmark, dan aksesibilitas dasar telah diatur.
- [ ] Kepatuhan terhadap template institusi dipertahankan.
- [ ] Edisi mahasiswa tidak memuat draft/pratinjau, placeholder, komentar penyunting, atau kunci jawaban dosen.
- [ ] Semua halaman, tabel, diagram, dan persamaan terbaca tanpa teks terpotong atau halaman kosong yang tidak disengaja.
- [ ] Sumber LaTeX dan instruksi build disertakan untuk artefak yang diminta siap produksi.

## Pertimbangan Profesional dan Trade-off
- Kesetiaan pada template versus kualitas tipografi: pertahankan struktur yang diwajibkan, tingkatkan hanya yang diizinkan.
- Pilihan engine: Unicode dan font sistem sering memerlukan XeLaTeX atau LuaLaTeX.
- Minimalisme paket: lebih sedikit paket mengurangi konflik dan kerapuhan build.
- `minted` versus `listings`: `minted` memerlukan shell escape dan Pygments; `listings` lebih portabel.
- Penempatan gambar manual versus perilaku float: utamakan kontrol float daripada posisi paksa.

## Mode Kegagalan
- Menggunakan `\\` dan spasi manual untuk tata letak.
- Meng-hardcode nomor bagian atau persamaan.
- Mengabaikan overfull box dan referensi tak terdefinisi.
- Entri daftar pustaka yang hilang atau dikarang.
- Mencampur backend `bibtex` dan `biber`.
- Mengirim PDF yang fontnya tidak tertanam.
- Membiarkan catatan internal, jawaban pengajar, atau placeholder masuk ke edisi mahasiswa.
- Merusak template institusi agar tampak lebih bagus.

## Protokol Tinjauan
- Build bersih di direktori baru.
- Tinjauan log untuk galat dan peringatan.
- Bukti visual setiap halaman.
- Audit daftar pustaka dan referensi silang.
- Pemeriksaan metadata dan aksesibilitas.

## Serah Terima
Kirim klaim konten ke `scientific-validation` dan PDF akhir ke dosen untuk persetujuan. Serahkan struktur sumber, perintah build, dan laporan QA secara bersamaan.

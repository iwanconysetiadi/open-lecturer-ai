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

## Buku ajar dan diktat cetak

- Pilih class `book` atau class institusi yang sesuai dengan struktur naskah. Pertahankan tingkatan bab dan bagian, daftar isi, header/footer, nomor halaman, metadata, dan bookmark yang konsisten.
- Untuk A4, tetapkan ukuran kertas eksplisit dan gunakan bidang teks sebesar mungkin dengan margin dalam/luar, header, dan footer yang tetap aman untuk printer atau penjilidan. Hindari margin yang lebar tanpa alasan dan jangan membuat isi menempel ke tepi kertas.
- Gunakan ukuran huruf isi yang nyaman dibaca pada cetakan (umumnya 11–12 pt), panjang baris yang wajar, jarak baris konsisten, serta pemisahan paragraf yang terkontrol. Jangan memenuhi target halaman dengan memperbesar huruf, spasi, atau pemaksaan halaman.
- Jika pengguna menentukan jumlah halaman, ukur dari PDF hasil build final. Capai jumlah itu lewat cakupan dan kedalaman materi yang relevan; catat jumlah aktual dan periksa halaman yang terlalu kosong atau terlalu padat.
- Jaga heading tetap bersama paragraf pertama, hindari widow/orphan, tabel atau gambar yang terpisah dari caption, dan float yang jauh dari pembahasannya. Pecah tabel panjang secara wajar dan ulangi kepala tabel bila perlu.
- Render semua halaman PDF untuk inspeksi. Pastikan setiap halaman A4 terisi secara seimbang, font dan diagram terbaca, persamaan tidak terpotong, margin cetak cukup, serta tidak ada halaman kosong yang tidak disengaja.

## Saat pengguna memberi PDF sebagai acuan visual

- Periksa metadata, ukuran kertas, dan contoh halaman yang mewakili sampul, halaman awal, pembuka bab, teks berjalan, persamaan, tabel/gambar, serta lampiran.
- Terjemahkan ciri visual yang relevan ke aturan LaTeX yang konsisten: ukuran huruf, margin, indentasi, hierarki judul, header/footer, nomor halaman, caption, dan gaya contoh/definisi.
- Terapkan gaya pada seluruh dokumen dan tinjau ulang semua halaman hasil render. Pertahankan isi, sumber, dan kebenaran akademik dokumen yang sedang dikerjakan.
- Tiru tata letak, bukan identitas, klaim, status draf, checklist, atau isi unik dari PDF acuan. Bila format acuan memuat catatan internal atau label pratinjau, jangan salin ke edisi mahasiswa final.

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

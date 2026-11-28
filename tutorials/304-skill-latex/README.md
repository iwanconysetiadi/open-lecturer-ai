# Pilih Skill LaTeX yang Tepat

## Tujuan

Gunakan panduan spesialis untuk mengerjakan satu bagian pekerjaan LaTeX dengan teliti. Cocok untuk dosen yang sudah membuka proyek Open Lecturer AI di OpenCode Desktop.

## Cara memanggil

Ada dua cara. **Untuk mulai cepat, pakai command** di kotak prompt OpenCode. **Untuk tugas khusus, sebut Skill dengan `@`** dalam prompt biasa. OpenCode dapat menyarankan Skill yang cocok otomatis, tetapi penyebutan `@id-skill` memintanya secara eksplisit.

| Kebutuhan | Skill yang dipanggil |
|---|---|
| Mengubah Markdown/materi ke LaTeX sambil menjaga isi | `@latex-source-conversion` |
| Memperbaiki galat kompilasi dari log | `@latex-build-debug` |
| Memeriksa tabel, satuan, dan nilai yang belum terverifikasi | `@latex-table-provenance` |
| Memeriksa sitasi dan berkas `.bib` | `@latex-reference-audit` |
| Menyiapkan file soal dan kunci dosen terpisah | `@latex-exam-packaging` |
| Membuat atau menata diagram/grafik akademik | `@latex-figures` |
| Memeriksa navigasi dan aksesibilitas PDF | `@latex-pdf-accessibility` |
| Membuat dokumen LaTeX/PDF dari awal | `/create-latex-pdf` |
| Meminta alur kerja LaTeX dan memilih mode | `/latex-workbench` |

ID Skill di tabel dapat dipakai persis setelah tanda `@`. Skill merupakan panduan yang dipakai di dalam percakapan; nama Skill tidak diketik sebagai slash command.

## Skill akademik lain yang siap dipakai

Proyek juga menyediakan Skill berikut. Panggil dengan menulis ID setelah `@` di prompt OpenCode.

| Bidang | Pemanggilan | Kegunaan |
|---|---|---|
| Tujuan belajar | `@learning-objectives` | Menyusun capaian yang terukur dan selaras |
| Diktat | `@lecture-notes` | Menulis catatan kuliah dan contoh terstruktur |
| Ringkasan materi | `@material-summary` | Merangkum bahan sambil membedakan isi sumber dan sintesis |
| Tugas | `@assignment-design` | Merancang tugas dan instruksi mahasiswa |
| Kuis/ujian | `@quiz-exam` | Membuat soal yang selaras dengan capaian |
| Rubrik | `@assessment-rubric` | Menyusun kriteria dan level performa |
| Praktikum | `@lab-report` | Menyusun prosedur, keselamatan, dan format laporan |
| Presentasi | `@ppt-structure` | Membuat alur slide untuk pengajaran |
| RPS | `@rps-cpmk` | Menyelaraskan CPMK, kegiatan, dan asesmen dari informasi yang diberikan |
| Ringkasan artikel | `@paper-summary` | Mengambil pertanyaan, metode, temuan, dan keterbatasan dari paper |
| Tinjauan literatur | `@literature-review` | Mengorganisasi sintesis berbasis sumber yang tersedia |
| Analisis data | `@data-analysis` | Menganalisis data dengan asumsi, satuan, dan batasan eksplisit |
| Validasi ilmiah | `@scientific-validation` | Meninjau hitungan, bukti, satuan, dan klaim sebelum digunakan |
| Pemeriksaan AI-slop | `@ai-slop-review` | Menandai tulisan generik/berulang dan menyarankan edit konkret |
| Membuat Skill | `@skill-authoring` | Mengubah prosedur berulang menjadi Skill yang dapat dipakai ulang |
| Produksi PDF LaTeX | `@latex-pdf` | Menata proyek dan alur build PDF akademik |

Contoh gabungan:

```text
/create-diktat
@learning-objectives @lecture-notes
Susun diktat pengantar interferensi dua gelombang untuk mahasiswa tahun kedua.
Gunakan bahan kuliah yang saya lampirkan; tandai hal yang belum didukung sumber.
```

## Coba: konversi satu bab

Lampirkan berkas Markdown, lalu kirim:

```text
/latex-workbench
Mode: konversi sumber
Ubah bab ini menjadi proyek LaTeX berbahasa Indonesia untuk handout mahasiswa.
Pertahankan isi, persamaan, satuan, tabel, sitasi, dan tanda provenans. Jangan
mengarang data yang hilang. Buat berkas proyek di workspace dan berikan perintah
build serta daftar pemeriksaan dosen.
```

Untuk meminta panduan spesifik tanpa command, ketik:

```text
@latex-source-conversion Tolong konversi bab.md menjadi berkas LaTeX yang bisa dibangun. Buat berkasnya, jangan hanya memberi contoh kode. Tandai bagian yang ambigu.
```

## Coba: perbaiki kompilasi

Lampirkan atau buka log galat dan proyek yang terkait:

```text
@latex-build-debug
Cari penyebab galat pertama dari log ini. Perbaiki dengan perubahan sekecil mungkin,
jangan mengubah isi ilmiah, lalu jalankan ulang build jika tersedia. Laporkan
perintah dan hasil yang benar-benar terjadi.
```

## Contoh pekerjaan lain

```text
@latex-table-provenance Audit tabel uap ini terhadap sumber edisi yang saya lampirkan. Jangan isi nilai yang tidak ada; beri tanda pada sel yang belum cocok.
```

```text
@latex-reference-audit Cocokkan sitasi di bab.tex dengan references.bib dan PDF sumber yang saya berikan. Laporkan kunci hilang dan metadata yang belum terverifikasi.
```

```text
@latex-exam-packaging Buat versi mahasiswa dan versi dosen dari soal ini. Gunakan ID soal yang sama, pisahkan kunci jawaban, dan jangan menebak kebijakan skor.
```

Lampirkan sumber atau buka berkasnya di workspace. Skill memberi prosedur kerja; dosen tetap memeriksa isi, kebenaran akademik, pemisahan kunci, dan kelayakan membagikan hasil.

## Jika hasil belum menjadi berkas

Katakan: **“Tolong buat atau perbarui berkas di workspace, bukan hanya tampilkan kode di chat.”** Untuk PDF, periksa apakah distribusi LaTeX dan `latexmk` sudah terpasang. Jika belum, OpenCode tetap dapat menyiapkan sumber LaTeX, tetapi PDF belum terbangun.

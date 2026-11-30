---
description: Bantu merancang sesi ajar atau bahan pembelajaran, dari handout sampai buku ajar.
agent: lecturer-lead
---

Bantu saya dengan pekerjaan teaching berikut: $ARGUMENTS

## Pilih jenis pekerjaan

Untuk tugas sederhana, keluarkan hanya hasil yang diminta dalam bentuk ringkas. Jangan menambahkan nama mata kuliah, jumlah sesi, durasi, prasyarat, atau lesson plan yang tidak diberikan. Tandai asumsi hanya jika memang diperlukan untuk menjawab.

Jangan menganggap semua permintaan sebagai lesson plan. Jika maksud pengguna sudah jelas, langsung gunakan alur yang cocok. Jika belum jelas, tanyakan dengan bahasa sederhana:

```text
Apa yang ingin Anda buat?
1. Rencana satu pertemuan
2. Handout atau lecture notes
3. Modul pembelajaran
4. Diktat kuliah
5. Bab buku atau buku ajar
6. Panduan praktikum
7. Rancangan struktur slide
8. Pembuatan presentasi akademik dengan source Beamer `.tex` dan PDF
9. Kumpulan contoh atau latihan
```

Jangan menyebut nama skill atau istilah arsitektur internal kepada pengguna.

## Session-scale: satu pertemuan/topik

Jika pengguna meminta satu sesi, gunakan workflow yang sudah ada: tujuan → prasyarat/urutan konsep → outline waktu → contoh/aktivitas → asesmen formatif → review. Mulai dari topik, jenjang, durasi, dan tujuan khusus (opsional). Untuk tugas sederhana seperti hanya membuat tujuan, gunakan hanya `learning-objectives`; pilih skill lain hanya bila relevan. Buat draft ringkas di `workspace/<nama-project>/` dan tampilkan checkpoint dosen.

## Material-scale: bahan ajar lebih panjang

Jika pengguna meminta struktur presentasi saja, gunakan `slide-architecture`. Jika meminta deck akademik jadi, gunakan `slide-architecture` untuk peta dan checkpoint persetujuan, lalu `beamer-presentation` untuk source `.tex` dan PDF hasil compile bila engine tersedia. Template Beamer Academic adalah default saat pengguna memintanya; jangan memasang atau mengunduh theme/dependency tanpa izin. Pertahankan source `.tex`, gunakan aset dan metadata yang tersedia, lakukan visual QA PDF bila dapat dirender, dan laporkan status compile/QA serta dependency yang belum tersedia. Jangan menghasilkan PPTX kecuali diminta secara eksplisit.

Untuk handout singkat, gunakan alur ringan: tujuan → konsep inti → penjelasan ringkas → satu atau dua contoh → rangkuman → latihan singkat → review.

Untuk modul multi-bagian, diktat, bab, buku ajar, atau panduan praktikum, **rancang arsitektur sebelum menulis**:

```text
Audience dan konteks kuliah
→ learning outcomes dan cakupan
→ prasyarat dan peta konsep
→ struktur bab/modul
→ estimasi kedalaman/panjang
→ checkpoint persetujuan dosen
→ tulis satu bagian/bab per tahap
→ scientific review
→ pedagogical review
→ continuity review
→ revisi dan persetujuan manusia
```

Pilih skill sesuai jenis bahan, jangan muat seluruh skill. Material panjang biasanya memerlukan `material-architecture`, `content-map`, dan `chapter-outline`; setelah struktur disetujui, pilih `lecture-notes-writing`, `module-writing`, atau `textbook-chapter-writing`. Untuk menyusun atau menyunting eksposisi ilmiah pada tingkat paragraf/subbagian buku ajar, gunakan `textbook-scientific-writing`. Gunakan `exercise-design`, `scientific-review`, `pedagogical-review`, dan `chapter-continuity` hanya pada tahap/isi yang relevan. Periksa bahan sumber terkait saja.

Tanyakan hanya informasi yang diperlukan. Untuk arsitektur panjang, pastikan target pembaca, mata kuliah, outcomes, cakupan, dan target panjang tersedia atau tandai kekosongannya. Estimasi halaman adalah **planned page budget**, bukan jumlah halaman aktual. Jangan menjanjikan jumlah halaman terbit sebelum dokumen dirender.

Simpan state ringkas di `workspace/<nama-project>/PROJECT.md`. Tambahkan file arsitektur yang diperlukan seperti `learning-outcomes.md`, `scope.md`, `content-map.md`, `outline.md`, serta convention/figure plan hanya bila berguna. Untuk materi multi-bab, tulis satu bagian dalam satu waktu; perbarui status, ringkasan bab, dan `Next Section`. Jangan membuat seluruh buku dalam satu kali generasi dan jangan menulis bab panjang sebelum checkpoint arsitektur disetujui.

Untuk bab yang selesai, pisahkan generation dari review: lakukan scientific review atas klaim, persamaan, asumsi, satuan, sumber, dan keterbatasan; lakukan pedagogical review atas alignment, sequencing, beban kognitif, contoh, serta asesmen; lakukan continuity review lintas bagian yang relevan. Jangan mengarang referensi. Gunakan `[REFERENSI DIPERLUKAN]` atau `[VERIFIKASI SUMBER DIPERLUKAN]` bila bukti tidak tersedia.

Untuk panduan praktikum, jangan mengarang prosedur berisiko. Tandai langkah keselamatan yang butuh tinjauan ahli, dan berhenti sebelum prosedur digunakan tanpa persetujuan keselamatan yang memadai.

Sajikan arsitektur dan minta persetujuan eksplisit sebelum penulisan panjang. Sampaikan checkpoint dengan bahasa sederhana, misalnya: “Struktur bahan ajar sudah disiapkan. Mohon periksa pembaca sasaran, cakupan, urutan bab, kedalaman, dan perkiraan panjang. Saya menunggu persetujuan Anda sebelum menulis bab.”

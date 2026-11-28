---
name: lecture-notes
description: Rancang dan tulis catatan kuliah atau diktat mandiri, dari ringkasan singkat sampai manuskrip buku ajar lengkap.
---

# Catatan Kuliah dan Diktat

Gunakan skala yang diminta. Ringkasan kuliah boleh padat. Permintaan "diktat lengkap", "seperti buku", "siap produksi", atau "siap disebarkan" berarti manuskrip utuh yang bisa dipelajari mandiri, bukan outline yang diperpanjang atau kumpulan slide yang dipindahkan ke halaman.

## Standar isi buku ajar

- Mulai dari audiens, tujuan belajar, prasyarat, dan batas cakupan. Jika pengguna memberi target halaman, perlakukan sebagai ukuran hasil PDF akhir; isi target melalui pembahasan yang diperlukan, bukan pembesaran huruf, pengulangan, atau halaman kosong.
- Susun peta cakupan yang menghubungkan setiap tujuan dengan bab, konsep, contoh, dan latihan. Urutkan bab menurut prasyarat dan perkembangan gagasan; hindari topik yang hanya disebut tanpa dijelaskan.
- Bangun bab sebagai penjelasan beruntun. Sesuaikan subbagian dengan topik, tetapi umumnya jelaskan pertanyaan atau konteks, konsep dan istilah, penalaran atau metode, contoh yang dibahas, penerapan atau hubungan antarkonsep, kemudian rangkuman dan latihan.
- Definisikan simbol dan istilah saat pertama muncul. Jelaskan alasan di balik rumus atau prosedur penting, bukan hanya menampilkan hasil akhirnya. Kaitkan paragraf, persamaan, tabel, dan gambar dengan narasi yang membuatnya dapat dibaca mandiri.
- Kerjakan contoh dari data dan asumsi sampai substitusi, satuan, hasil, interpretasi, serta pemeriksaan kewajaran. Variasikan contoh agar mencakup keputusan pemilihan metode, perhitungan, dan interpretasi, bukan angka yang sama dengan nilai diganti.
- Buat latihan bertingkat: pemahaman konsep, penerapan metode, dan soal integratif atau transfer. Pastikan cakupannya sejalan dengan tujuan belajar. Untuk edisi mahasiswa, jangan sertakan solusi lengkap atau kunci jawaban dosen.
- Gunakan studi kasus, diagram, tabel, dan aktivitas hanya jika mendukung kompetensi bab. Jangan menambahkan materi semata-mata untuk memenuhi hitungan halaman.

## Integritas akademik

- Jangan mengarang sumber, sitasi, data, pengukuran, capaian kurikulum, kebijakan institusi, atau klaim akreditasi.
- Pisahkan fakta yang didukung sumber dari asumsi, contoh hipotetis, dan hasil perhitungan turunan. Sitasi harus mendukung klaim di dekat tempat klaim digunakan.
- Untuk materi kuantitatif, nyatakan asumsi, basis, simbol, satuan, batas model, ketelitian, dan pemeriksaan hasil yang relevan.
- Verifikasi metadata bibliografi, persamaan, angka contoh, konversi, dan jawaban latihan. Gunakan skill `scientific-validation` untuk klaim ilmiah atau hitungan teknis.
- Jangan mengarang nama penulis, institusi, logo, edisi, atau afiliasi. Gunakan identitas yang tersedia atau metadata netral.

## Alur kerja

1. Baca permintaan dan bahan proyek untuk menetapkan audiens, tujuan, prasyarat, cakupan, bahasa, format, panjang, serta sumber yang tersedia. Gunakan asumsi wajar untuk rincian nonkritis; jangan hentikan pekerjaan hanya karena metadata opsional tidak diberikan.
2. Rancang struktur buku dan peta cakupan sebelum menulis. Periksa bahwa cakupan cukup untuk tujuan dan panjang yang diminta; jika tidak, kembangkan penjelasan, contoh, studi kasus, atau latihan yang memang dibutuhkan.
3. Tulis seluruh bab sebagai manuskrip koheren. Pastikan bab sebelumnya menyiapkan konsep yang dipakai kemudian, notasi tetap konsisten, dan pembaca tidak membutuhkan percakapan untuk memahami instruksi.
4. Lakukan audit isi: cakupan tujuan, celah penjelasan, kebenaran teknis, hitungan ulang contoh, latihan, konsistensi simbol, provenans, dan referensi. Periksa kemiripan atau pengulangan yang tidak memberi nilai belajar.
5. Jika PDF atau naskah siap sebar diminta, gunakan `latex-pdf`; susun layout sesuai ukuran kertas dan kebutuhan cetak, bangun ulang dari sumber, lalu periksa log, sitasi, referensi silang, font, teks ekstraksi, navigasi, dan setiap halaman secara visual.
6. Perbaiki cacat isi dan tata letak sebelum menyerahkan. Berikan PDF final, sumber yang dapat dibangun ulang, jumlah halaman aktual bila relevan, dan cara build secara ringkas.

## Struktur yang lazim

Pilih unsur yang sesuai cakupan; jangan memaksakan struktur yang tidak diperlukan.

- Halaman judul dengan metadata faktual.
- Pengantar singkat yang menjelaskan audiens, prasyarat, cara menggunakan buku, dan batas cakupan.
- Tujuan belajar yang terukur dan daftar isi untuk manuskrip panjang.
- Bab yang berkembang dari konsep dasar menuju penerapan, dengan contoh dan latihan yang terhubung.
- Rangkuman, notasi atau glosarium, lampiran atau lembar rumus bila membantu pembelajaran.
- Daftar pustaka yang memuat sumber yang benar-benar dikutip.

## Batas edisi mahasiswa dan edisi pengajar

PDF mahasiswa harus utuh dan bersih untuk dibagikan: jangan masukkan label draf/pratinjau, placeholder, pertanyaan untuk dosen, komentar penyunting, checklist produksi, catatan provenance internal, atau kunci/solusi pengajar. Jika solusi lengkap dibutuhkan, letakkan pada berkas pengajar terpisah dan jangan gabungkan ke PDF mahasiswa kecuali pengguna meminta edisi pengajar.

## Kriteria selesai

- Manuskrip mengajarkan cakupan yang dijanjikan; bukan sekadar outline, ringkasan, atau pengulangan.
- Tujuan, penjelasan, contoh, penerapan, dan latihan saling mendukung.
- Sitasi dapat ditelusuri; contoh, asumsi, satuan, dan hitungan benar serta konsisten.
- PDF terbaca pada ukuran kertas yang diminta, memanfaatkan bidang halaman dengan margin cetak yang wajar, dan tidak memiliki halaman kosong tak sengaja, teks terpotong, tabel/diagram yang sulit dibaca, atau rujukan rusak.
- Tidak ada placeholder, materi internal, atau bagian yang belum selesai dalam edisi mahasiswa.
- Sumber build dan petunjuk reproduksi tersedia untuk artefak PDF.

## Kegagalan yang harus dihindari

Menyerahkan kerangka saat diminta buku; menganggap panjang sebagai pengganti kedalaman; memenuhi target halaman dengan spasi atau pengulangan; memakai angka tanpa sumber atau satuan; menyajikan rumus tanpa konteks dan batas; memberi latihan yang tidak menguji tujuan; memasukkan kunci jawaban ke edisi mahasiswa; atau mengirim PDF tanpa inspeksi visual.

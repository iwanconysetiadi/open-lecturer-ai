---
description: Tulis diktat utuh seperti buku ajar dan, bila diminta, hasilkan PDF final siap dibagikan.
agent: teaching-assistant
---

Buat dan selesaikan artefak diktat untuk topik, audiens, dan konteks mata kuliah yang tersedia. Periksa berkas proyek yang relevan sebelum menulis agar cakupan dan istilah konsisten. Jika pengguna memberi PDF acuan, periksa ciri visual pada sampul, halaman awal, halaman bab, dan halaman berisi persamaan/tabel, lalu terapkan gaya yang relevan ke seluruh dokumen tanpa menyalin isi atau catatan internal acuan. Jalankan tugas sampai manuskrip final selesai; jangan berhenti setelah memberi outline, rencana, atau contoh satu bab jika pengguna meminta diktat lengkap.

Gunakan `@learning-objectives` untuk tujuan belajar dan `@lecture-notes` untuk desain serta penulisan manuskrip. Untuk materi ilmiah/kuantitatif gunakan `@scientific-validation`; untuk PDF gunakan `@latex-pdf`. Tinjau draf final dengan `@ai-slop-review` untuk menemukan repetisi dan isi pengisi, tanpa menghapus pengulangan yang memang mendukung pembelajaran.

## Jika diminta diktat lengkap, seperti buku, atau siap produksi

1. Tetapkan audiens, prasyarat, tujuan, cakupan bab, bahasa, bentuk akhir, sumber, dan target halaman dari permintaan serta bahan proyek. Gunakan asumsi wajar untuk rincian nonkritis; jangan mengarang identitas penulis/institusi, kebijakan, capaian resmi, data, atau sumber.
2. Rancang peta cakupan yang memasangkan tujuan belajar dengan bab, konsep, contoh, dan latihan. Pastikan cakupan menjelaskan konsep sampai dapat digunakan, bukan hanya menyebut topik.
3. Tulis manuskrip utuh yang berdiri sendiri. Sertakan bagian awal yang membantu pembaca, bab yang berurutan dan saling menyiapkan, contoh terurai, aplikasi, rangkuman, latihan bertingkat, serta glosarium/lampiran/referensi bila memang berguna.
4. Audit isi dan hitungan: verifikasi sumber, rumus, satuan, asumsi, angka contoh, batas model, jawaban latihan, istilah, provenans, dan konsistensi antarbagian. Perbaiki pengulangan, lompatan konsep, serta subbagian yang belum dijelaskan.
5. Jika PDF diminta, simpan sumber yang dapat dibangun ulang dan hasilkan PDF mahasiswa final. Tata letak harus sesuai ukuran kertas dan memanfaatkan bidang A4 secara wajar dengan margin aman untuk cetak. Jika ada target seperti 40 halaman, hitung halaman dari PDF akhir dan capai lewat materi yang diperlukan, bukan dengan memperbesar huruf, spasi kosong, atau mengulang isi.
6. Periksa build dari sumber: log, sitasi dan rujukan silang, font tertanam, teks ekstraksi, navigasi, tabel/diagram, serta semua halaman secara visual. Benahi halaman kosong tak sengaja, ruang halaman yang tidak wajar, teks terpotong, atau elemen terlalu kecil.
7. Serahkan hanya artefak yang diminta. Edisi mahasiswa tidak boleh berisi label draf/pratinjau, placeholder, komentar penyunting/dosen, checklist internal, atau kunci dan solusi pengajar. Jika diperlukan, simpan kunci dalam berkas pengajar terpisah.

## Jika diminta ringkasan kuliah

Jangan memperluasnya menjadi buku tanpa diminta. Hasilkan catatan ringkas dengan tujuan, struktur, dan kedalaman yang sepadan dengan permintaan.

## Contoh pemanggilan

```text
/create-diktat
Topik: Sifat zat murni, tabel uap, dan model gas ideal
Audiens: Mahasiswa tahun kedua Teknik
Keluaran: Buku/diktat PDF A4 sekitar 40 halaman, siap dibagikan
Cakupan: Diagram fasa, tabel saturasi dan panas lanjut, kualitas, gas ideal, contoh hitung, latihan
Sumber: NISTIR 5078 dan formulasi IAPWS
```

Jika informasi seperti nama dosen, logo, atau template institusi tidak tersedia, jangan mengarangnya; gunakan desain netral. Jangan meminta klarifikasi untuk rincian opsional yang tidak menghalangi penyelesaian.

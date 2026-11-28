---
name: lecture-notes
description: Buat materi kuliah lengkap, diktat, bab buku, atau handout yang sesuai tujuan dan audiens. Gunakan untuk naskah pengajaran, termasuk PDF final yang siap dibagikan bila diminta.
---

# Catatan Kuliah dan Diktat

Hasilkan materi yang dapat dipelajari mandiri, benar secara akademik, runtut, dan sesuai tingkat mahasiswa. Tentukan skala dari permintaan: ringkasan kuliah menjadi catatan ringkas; “diktat lengkap”, “seperti buku”, “siap produksi”, atau “siap disebarkan” berarti naskah lengkap dan artefak final, bukan kerangka.

## Prinsip

- Jangan mengarang sumber, data, sitasi, capaian kurikulum, atau kebijakan institusi.
- Pertahankan provenans: rujuk klaim dan angka pada sumber yang benar-benar digunakan; bedakan fakta sumber dari perhitungan turunan melalui penjelasan dan sitasi.
- Untuk hitungan, nyatakan asumsi, simbol, satuan, batas keberlakuan, dan pemeriksaan hasil.
- Susun alur dari prasyarat dan intuisi ke konsep, metode, contoh, penerapan, dan latihan.
- Sejajarkan tujuan belajar, isi, contoh, aktivitas, dan asesmen.
- Gunakan diagram, tabel, persamaan, dan contoh yang benar-benar membantu pemahaman; gambar untuk publikasi harus menjadi aset final yang terbaca, bukan placeholder.
- Materi untuk mahasiswa harus berdiri sendiri. Jangan memasukkan komentar penyunting, status pratinjau/draf, catatan internal dosen, checklist publikasi, pertanyaan untuk meminta informasi kepada dosen, penanda provenance internal, atau solusi pengajar ke PDF mahasiswa.
- Sertakan hanya sumber yang diverifikasi. Bila metadata bibliografis belum diketahui, jangan menebak edisi, halaman, penulis, DOI, atau tautan.
- Jangan mengarang nama penulis, institusi, logo, edisi, atau afiliasi. Gunakan hanya identitas yang tersedia atau metadata netral.

## Alur kerja

1. Tetapkan audiens, cakupan, prasyarat, bahasa, dan bentuk keluaran dari permintaan dan berkas proyek. Gunakan asumsi umum yang aman bila detail tidak tersedia.
2. Rancang tujuan terukur dan peta konsep. Pastikan urutan mengikuti ketergantungan konsep.
3. Tulis penjelasan lengkap dalam bahasa yang sesuai; definisikan istilah dan simbol sebelum digunakan.
4. Sertakan contoh kerja dengan langkah, satuan, asumsi, interpretasi, dan pemeriksaan kewajaran. Tambahkan penerapan dan latihan berjenjang.
5. Verifikasi sumber, rumus, nilai numerik, sitasi, konversi satuan, konsistensi notasi, dan keselarasan tujuan-asesmen. Gunakan `scientific-validation` untuk konten teknis.
6. Jika keluaran PDF atau naskah siap sebar diminta, gunakan `latex-pdf` dan hasilkan PDF akhir beserta sumber yang dapat dibangun ulang. Kompilasi, periksa log dan teks hasil ekstraksi, font, navigasi, tabel/diagram, dan setiap halaman secara visual.
7. Benahi semua cacat sebelum menyerahkan. Serahkan artefak final, sumber, dan cara membangun ulang dengan ringkas.

## Bentuk naskah panjang

Pilih struktur sesuai disiplin dan cakupan. Buku atau diktat lengkap biasanya mencakup:

- halaman judul yang tidak mengarang identitas;
- pengantar singkat, audiens/prasyarat, dan tujuan belajar;
- daftar isi bila naskah cukup panjang;
- bab dengan bagian yang saling tersambung, definisi, penalaran, persamaan, gambar/tabel, contoh kerja, penerapan, dan pemeriksaan pemahaman;
- rangkuman dan latihan mandiri;
- daftar pustaka yang terverifikasi.

Solusi lengkap, kunci penilaian, catatan pengajar, atau checklist internal ditempatkan pada berkas dosen terpisah dan tidak disertakan di PDF mahasiswa kecuali pengguna secara eksplisit meminta edisi pengajar.

## Kriteria final siap dibagikan

- Isi selesai, utuh, dan dapat dipahami tanpa percakapan atau instruksi penyunting.
- Tidak ada placeholder, label “pratinjau/draf”, bagian kosong, penanda sementara, atau klaim yang belum didukung.
- Sitasi dan daftar pustaka nyata serta cocok dengan materi.
- Contoh dan latihan sesuai tujuan; jawaban numerik telah dihitung ulang.
- PDF terkompilasi bersih, teks dapat diekstrak, huruf terbaca, semua diagram/tabel terbaca, tidak ada teks terpotong, halaman kosong yang tak disengaja, rujukan rusak, atau font hilang.
- Sumber LaTeX dan instruksi build disertakan untuk reproduksibilitas.

## Mode kegagalan

Kerangka yang diserahkan saat pengguna meminta buku final; angka tanpa sumber; sitasi rekaan; contoh tanpa satuan; diagram placeholder; kunci jawaban yang bocor ke edisi mahasiswa; catatan tinjauan internal di dalam PDF; atau PDF yang dikompilasi tanpa pemeriksaan isi dan tata letak.

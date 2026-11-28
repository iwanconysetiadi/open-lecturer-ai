# Satu Prompt Menjadi PDF LaTeX

## Tujuan

Contoh ini menunjukkan alur yang bisa langsung dicoba: tempel satu prompt di OpenCode, minta proyek LaTeX dan PDF, lalu periksa hasil nyata sebelum dipakai.

## Coba dengan satu prompt

Buka proyek Open Lecturer AI di OpenCode Desktop, pastikan ada compiler XeLaTeX, lalu salin seluruh teks di bawah ini ke kotak prompt. Tidak perlu melampirkan berkas karena prompt sudah memuat isi contoh.

```text
/create-latex-pdf
Buat handout akademik satu halaman A4 berbahasa Indonesia dalam bentuk PDF siap cetak beserta sumber LaTeX-nya. Kerjakan berkas sungguhan di folder baru hasil-latex/gas-ideal/; jangan hanya menampilkan kode di chat. Jangan tanya hal tambahan karena semua isi dan batasan sudah diberikan.

Audiens: mahasiswa S1 (contoh). Topik: persamaan keadaan gas ideal. Tujuan belajar: mahasiswa dapat memakai PV=mRT untuk menghitung massa gas dan memeriksa satuannya.

Gunakan soal ini: sebuah tangki kaku bervolume V=0,50 m³ berisi udara pada tekanan absolut P=200 kPa dan suhu T=300 K. Gunakan R=0,287 kPa·m³/(kg·K). Tentukan massa udara. Asumsikan udara sebagai gas ideal dan tangki dalam keadaan setimbang. Laporkan hasil dengan dua angka signifikan mengikuti V=0,50 m³; tampilkan nilai hitung sebelum pembulatan.

Urutkan halaman menjadi tujuan, soal, asumsi, penyelesaian langkah demi langkah, pemeriksaan satuan, satu pertanyaan cek pemahaman, dan catatan provenans. Tulis bahwa angka soal adalah data latihan yang disediakan di prompt ini. Jangan menambah sitasi, tabel, logo, nama institusi, atau data lain.

Gunakan XeLaTeX untuk teks Indonesia, struktur LaTeX semantik, satuan yang konsisten, dan tata letak A4 satu kolom yang rapi. Simpan main.tex dan hasil PDF di folder tadi. Kompilasi PDF; periksa log, jumlah halaman, teks hasil ekstraksi, font, persamaan, margin, dan pemenggalan baris. Perbaiki masalah tata letak tanpa mengubah angka atau isi ilmiah. Jika compiler tidak tersedia atau gagal, tetap simpan sumber LaTeX dan nyatakan jelas PDF belum berhasil dibuat; jangan mengaku sudah memeriksa hasil yang belum ada. Sertakan perintah build dan daftar cek dosen.
```

OpenCode Desktop mengirim isi prompt ke agen proyek. Tunggu sampai ia menyebutkan lokasi berkas dan status kompilasi. Membuat berkas `.tex` saja belum berarti PDF sudah dihasilkan.

## Lihat contoh PDF yang sudah dibuat

Contoh hasil yang dikompilasi dan diperiksa ada di [folder contoh gas ideal](../../examples/latex/ideal-gas-handout/README.md): [buka PDF satu halaman](../../examples/latex/ideal-gas-handout/build/contoh-produksi.pdf). Sumber LaTeX disediakan agar dosen dapat mengubah dan membangunnya ulang.

Contoh ini siap dicetak sebagai handout generik. Sebelum digunakan di kelas, dosen tetap meninjau isi, pembulatan, dan kecocokan dengan template institusi.

## Jika kompilasi gagal

Salin galat pertama dari log ke OpenCode dan minta `@latex-build-debug` memperbaiki masalah kompilasi tanpa mengubah isi atau angka. Untuk dokumen lebih besar, minta `@scientific-validation` memeriksa persamaan, asumsi, dan satuan sebelum PDF dibagikan.

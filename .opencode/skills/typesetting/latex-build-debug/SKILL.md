---
name: latex-build-debug
description: Diagnose and repair LaTeX or latexmk build failures from source files and logs using the smallest safe change. Use when compilation fails or warnings need triage.
---

# Diagnosis Build LaTeX

Perbaiki masalah kompilasi tanpa mengubah isi akademik, angka, persamaan, sitasi, atau data sumber.

## Masukan
- Perintah build dan engine yang digunakan.
- Pesan galat pertama beserta konteks log.
- `main.tex`, berkas yang ditunjuk log, dan konfigurasi build yang relevan.

## Alur kerja
1. Temukan galat pertama yang menyebabkan kegagalan; pisahkan galat lanjutan yang mungkin hanya akibatnya.
2. Periksa engine, paket, nama berkas, encoding, kurung berpasangan, lingkungan, referensi silang, dan backend bibliografi.
3. Tentukan langkah reproduksi sebelum mengubah berkas. Jangan hapus artefak atau mengubah konfigurasi global tanpa alasan.
4. Lakukan perubahan terkecil pada markup atau konfigurasi. Jangan “memperbaiki” hasil hitung atau isi akademik untuk menghilangkan galat.
5. Jalankan ulang build dengan engine yang sama bila tersedia; catat perintah dan hasilnya.
6. Periksa log baru untuk galat, sitasi atau referensi yang belum terdefinisi, dan overfull box yang terlihat.
7. Jika build tetap gagal, berhenti pada diagnosis yang dapat dibuktikan dan berikan langkah berikutnya.

## Keluaran
- Galat pemicu dan lokasinya.
- Perubahan file beserta alasan.
- Status build ulang dan perintahnya.
- Peringatan tersisa serta tindakan yang masih memerlukan dosen.

Jangan mengklaim PDF berhasil dibangun tanpa menjalankan build dan memeriksa status prosesnya.

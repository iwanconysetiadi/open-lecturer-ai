# Analisis yang dapat diulang

Seseorang seharusnya dapat memahami dari mana hasil berasal dan bagaimana memperolehnya kembali. Tidak semua pekerjaan memerlukan paket dokumentasi besar; simpan informasi yang cukup untuk mengulang dan meninjau langkah penting.

## Catat bersama hasil

- Salinan input yang diizinkan atau referensi/path dan status privasinya.
- Pertanyaan analisis, desain data, unit, dan keputusan yang disetujui.
- Validasi, transformasi, eksklusi, imputasi, dan alasannya.
- Script dan konfigurasi yang menghasilkan hasil.
- Metode/model, asumsi, diagnostics, serta batas interpretasi.
- Versi bahasa dan library; random seed untuk proses stokastik.
- Tabel, grafik, caption, dan review manusia.

Pisahkan raw data dari hasil olahan. Jika input berisi data privat, jangan salin ke contoh publik atau commit ke repository. Gunakan placeholder atau data sintetis untuk dokumentasi.

Demo kalibrasi menyediakan script, konfigurasi, output, caption, dan metadata versi sebagai pola kecil yang dapat diperiksa. Semua input demo berstatus sintetis; jangan sitasi hasilnya sebagai bukti empiris.

Artifact yang telah ditinjau dapat dipakai ulang melalui command `/export` untuk Markdown, LaTeX, DOCX, atau PDF jika tool konversi tersedia. Pilih satu format yang diminta dan tinjau hasil akhir sebelum dibagikan.

# Analisis data akademik

Panduan ini membantu dosen atau guru memulai analisis tanpa perlu menulis kode. Mulai dari pertanyaan yang ingin dijawab dan file data yang tersedia. AI dapat memeriksa dan menghitung; peneliti tetap memilih metode, menilai asumsi, dan menyetujui interpretasi.

## Mulai dengan bahasa biasa

Jelaskan pertanyaan dan file yang tersedia, misalnya:

```text
Tolong ringkas jawaban untuk tiap pertanyaan di workspace/kelas-survei.csv. Ini survei kelas, satu baris per mahasiswa.
```

`/analyze` tersedia sebagai shortcut opsional.

Jika tujuan atau desain data belum jelas, AI seharusnya bertanya atau menandai informasi yang diperlukan, bukan menebak.

## Alur yang disarankan

1. **Kenali file:** format, baris/kolom, tipe data, unit, rentang, missing value, duplikasi, dan pola waktu.
2. **Validasi:** tampilkan masalah, dampaknya, pilihan tindakan, dan keputusan yang perlu dibuat manusia.
3. **Rencanakan metode:** hubungkan pertanyaan, desain data, variabel, asumsi, dan alternatif. Minta persetujuan sebelum metode inferensial atau transformasi data.
4. **Jalankan analisis yang disetujui:** simpan script dan konfigurasi agar langkahnya dapat diulang.
5. **Periksa hasil:** lihat diagnostics, tabel, grafik, serta batas interpretasi.

Ringkasan deskriptif sederhana tanpa transformasi dapat berjalan dengan checkpoint ringan. Penghapusan, imputasi, eksklusi, normalisasi, atau pemilihan model memerlukan keputusan manusia yang tercatat.

## Format dan privasi

CSV adalah titik awal paling sederhana. Jika file XLSX tidak dapat dibaca di lingkungan yang tersedia, ekspor salinan sheet yang relevan ke CSV melalui spreadsheet Anda. Jangan memasukkan nama, nomor identitas, nilai individual, atau data sensitif yang tidak diperlukan. Ikuti aturan institusi untuk data mahasiswa dan penelitian.

Raw data diperlakukan sebagai sumber tetap. Simpan versi kerja atau hasil transformasi secara terpisah, dokumentasikan tiap perubahan, dan jangan menimpa file sumber. Starter tidak memasang paket atau mengunggah file secara otomatis. Namun data yang Anda masukkan ke OpenCode/model dapat diproses sesuai aturan provider yang dipilih; pahami kebijakan tersebut sebelum memberikan data sensitif.

## Artefak

Untuk tugas yang memerlukannya, hasil di `workspace/<project>/` dapat mencakup `PROJECT.md`, catatan inspeksi dan validasi, script, konfigurasi, tabel, grafik, metadata software, serta `review/analysis-review.md`. Buat hanya file yang berguna untuk pertanyaan tersebut.

Lihat [demo kalibrasi](../examples/data-analysis/calibration/README.md) untuk contoh end-to-end berbasis data sintetis.

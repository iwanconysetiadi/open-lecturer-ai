# 11 — Menyusun asesmen dengan `/assess`

`/assess` membantu membuat draft latihan atau asesmen yang terhubung dengan tujuan belajar. AI tidak membuat soal acak: setiap soal perlu punya alasan jelas tentang kemampuan yang ingin diperiksa.

Jika pengguna meminta **bank soal** yang dapat digunakan kembali, gunakan skill `question-bank`: rencanakan distribusi topik, tuntutan kognitif, dan kesulitan, lalu simpan metadata ringkas dan tinjau duplikasi. Jangan memuat ulang atau membuat ulang seluruh bank untuk penambahan beberapa soal. Untuk contoh format, lihat `examples/assessment/question-bank-interferensi/`. Soal ujian aktif disimpan lokal di folder `workspace/` yang diabaikan Git.

## Mulai

Di percakapan OpenCode, ketik tujuan belajar, tujuan asesmen, dan format yang diinginkan. Jumlah soal opsional.

```text
/assess
Tujuan belajar: menjelaskan interferensi konstruktif dan destruktif
Tujuan asesmen: latihan formatif
Format: 1 pilihan ganda, 1 soal hitung, 1 jawaban singkat
```

Jika informasi penting kurang, AI menanyakan hanya yang diperlukan atau mengusulkan default kecil yang ditandai sebagai asumsi.

## Apa itu blueprint?

Blueprint adalah tabel rencana yang memasangkan tujuan belajar dengan jenis soal, tuntutan berpikir, jumlah, bobot, dan perkiraan kesulitan. Periksa tabel ini terlebih dahulu. Ia membantu melihat tujuan yang belum diuji atau soal yang tidak relevan sebelum soal ditulis.

Setelah blueprint, AI dapat menyusun draft soal dan kunci/pembahasan. Rubrik diperlukan terutama untuk jawaban terbuka: kriteria dan deskriptor membuat dasar umpan balik lebih jelas. Rubrik analytic menilai beberapa kriteria satu per satu; holistic memberi penilaian keseluruhan.

## Review dan kendali dosen

Periksa alignment dengan materi yang sudah diajarkan, kejelasan bahasa, kemungkinan tafsir ganda, waktu, tingkat kesulitan, aksesibilitas, kunci, satuan, serta jawaban alternatif yang sah. Untuk asesmen berdampak tinggi, lakukan review lebih teliti sesuai kebijakan institusi.

AI boleh memberi skor usulan beserta alasan dan ketidakpastian. Dosen harus meninjau, menyesuaikan, dan menyetujui nilai akhir. AI tidak menetapkan nilai final. Pisahkan kunci dari file soal sebelum dibagikan kepada mahasiswa.

Contoh kecil ada di `examples/assessment/interferensi/`. Contoh ini belum diuji pada mahasiswa dan bukan validasi psikometrik.

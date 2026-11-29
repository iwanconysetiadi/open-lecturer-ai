# 16 — Membuat bank soal yang dapat dipakai ulang

Gunakan `/assess` untuk satu paket soal. Tambahkan kata **bank soal** jika ingin kumpulan item terstruktur yang dipakai lintas latihan/asesmen.

```text
/assess
Buat bank soal kecil tentang Interferensi.
Learning outcomes: bedakan penguatan/pelemahan dan terapkan model sederhana.
Target awal: 3 soal
```

Alur dimulai dari learning outcomes, blueprint, distribusi topik dan tuntutan berpikir, lalu soal, kunci, rubrik bila perlu, serta review ambiguity dan duplikasi. Metadata tiap soal dibuat sederhana: ID, topik, outcome, level tuntutan, kesulitan, format, perkiraan waktu, dan status. Metadata dapat berupa tabel atau CSV agar mudah dibuka di spreadsheet; database tidak diperlukan.

Label kognitif harus sesuai pekerjaan nyata. Soal substitusi angka langsung bukan otomatis “Analyze”. Variasi soal perlu mengukur outcome yang sama, tetap diperiksa kesulitannya, dan memiliki solusi yang dicek.

## Rahasia soal

Bank soal ujian aktif mungkin bersifat rahasia. Simpan di folder lokal `workspace/` yang diabaikan Git pada starter ini. Jangan commit bank soal aktif ke repository publik atau mengunggahnya ke provider publik tanpa memahami aturan privasi dan akses. Demo di `examples/assessment/question-bank-interferensi/` hanya contoh publik, bukan soal ujian aktif.

Dosen menyetujui butir yang digunakan dan menetapkan semua nilai akhir.

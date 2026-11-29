# 10 — Menyiapkan sesi kuliah dengan `/teach`

Anda tidak perlu mengerti istilah teknis untuk mencoba. Buka percakapan OpenCode dan ketik command `/teach`; gunakan seperti meminta bantuan asisten untuk merancang kelas.

## Kapan digunakan?

Gunakan `/teach` untuk membuat tujuan belajar atau merancang satu sesi dari awal. Untuk permintaan sederhana seperti “buat tiga tujuan belajar”, AI cukup menggunakan panduan tujuan belajar. Rancangan sesi lengkap hanya dipakai bila Anda memang memintanya.

## Informasi awal

Mulai dari tiga hal dan satu pilihan opsional:

```text
/teach
Topik: Interferensi Gelombang
Jenjang: S1
Durasi: 100 menit
Tujuan khusus: (opsional)
```

Jika ada informasi penting yang belum ada, AI akan menanyakan yang diperlukan saja. Anda boleh memberi asumsi sementara untuk dikoreksi.

## Apa yang disusun?

Untuk sesi lengkap, AI menyiapkan tujuan belajar, prasyarat dan urutan konsep, outline waktu, contoh/aktivitas, asesmen formatif, lalu review singkat. Ia merencanakan terlebih dahulu dan tidak langsung membuat slide atau naskah panjang.

Jika Anda meminta penyimpanan artifact, draft yang relevan ditulis ke `workspace/<nama-project>/`. Artifact berarti hasil kerja berupa file yang bisa dibuka dan diedit. Tidak semua proyek perlu semua file; misalnya hanya tujuan belajar dan outline.

## Bagian yang harus direview dosen

Periksa apakah tujuan sesuai capaian mata kuliah, prasyarat benar, jumlah materi muat dalam waktu, contoh akurat, dan asesmen selaras. Tinjau asumsi dan rujukan. Minta perubahan atau setujui draft sebelum dipakai di kelas. Keputusan mengajar tetap pada pendidik.

Demo Interferensi Gelombang ada di `examples/teaching/interferensi/`; gunakan sebagai pola untuk ditinjau, bukan materi final.

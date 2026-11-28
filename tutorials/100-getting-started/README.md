# Memulai dengan OpenCode

Ikuti panduan ini satu kali untuk membuka proyek dan mencoba prompt pertama. Anda tidak perlu memakai Git atau terminal.

## Mengapa OpenCode?

Dalam satu aplikasi, Anda dapat memilih berbagai model AI. Untuk mulai tanpa biaya API, buka `/models` dan pilih model bertanda **Free** bila tersedia. Daftar serta batasnya dapat berubah. Jangan aktifkan billing atau auto-recharge jika ingin tetap di free tier. Periksa ketentuan privasi penyedia sebelum mengirim materi kuliah.

## Yang diperlukan

- Komputer dengan Windows, macOS, atau Linux.
- Koneksi internet.
- OpenCode Desktop dan akses ke satu model AI. Biaya atau langganan bergantung pada penyedia yang dipilih.

## Langkah 1: Pasang OpenCode

Unduh OpenCode Desktop dari [situs OpenCode](https://opencode.ai/desktop), pasang, lalu buka aplikasinya.

## Langkah 2: Unduh proyek ini

1. Buka halaman [Open Lecturer AI di GitHub](https://github.com/iwanconysetiadi/open-lecturer-ai).
2. Tekan tombol **Code**, lalu pilih **Download ZIP**.
3. Setelah unduhan selesai, ekstrak ZIP. Ingat lokasi folder `open-lecturer-ai`.

## Langkah 3: Buka proyek di OpenCode

Di OpenCode Desktop, pilih untuk membuka folder proyek, lalu pilih folder `open-lecturer-ai` yang tadi diekstrak. Mulai sesi baru. Folder yang benar berisi berkas `AGENTS.md`.

## Langkah 4: Hubungkan model

Di sesi proyek, mulai dengan:

1. Ketik `/models` dan pilih model bertanda **Free** bila ingin mulai tanpa biaya API.
2. Jika model yang Anda perlukan belum muncul, ketik `/connect`, pilih penyedia, dan ikuti petunjuk di layar.
3. Jika memakai ChatGPT Plus/Pro, pilih login ChatGPT bila tersedia; pemakaian mengikuti kuota paket. Jangan memilih model berbayar atau mengaktifkan billing jika ingin tetap di free tier.

Biaya dan aturan penyimpanan data berbeda antarpenyedia. Jangan masukkan data mahasiswa atau dokumen rahasia sebelum memastikan aturan institusi dan penyedia mengizinkannya. Untuk bantuan, lihat [panduan penyedia OpenCode](https://opencode.ai/docs/providers/).

## Langkah 5: Coba prompt pertama

Ketik atau salin ini ke sesi:

```text
Jelaskan tujuan repositori ini dalam lima poin singkat. Jawab dalam bahasa Indonesia.
```

Jika berhasil, Anda akan melihat ringkasan singkat tentang proyek. Untuk menghemat token, ajukan satu tugas dengan batas keluaran yang jelas dan lampirkan hanya sumber yang relevan. Setelah itu, coba tugas kuliah:

```text
/create-summary
Sumber: examples/physics/wave-interference/course-brief.md
Audiens: mahasiswa Fisika Teknik tahun kedua
Panjang: handout satu halaman
Jawab dalam bahasa Indonesia.
```

## Jika ada masalah

- **Tidak ada model yang muncul:** jalankan `/connect` lagi dan selesaikan pengaturan penyedia.
- **Folder proyek tidak terbuka:** pastikan Anda mengekstrak ZIP dan memilih folder yang berisi `AGENTS.md`.
- **Jawaban tidak tepat:** periksa klaim terhadap bahan sumber. AI dapat membuat kesalahan.

Sekarang pilih [tutorial sesuai kebutuhan](../README.md). Anda tidak perlu mengerjakan tutorial lain secara berurutan.

# Memulai dengan OpenCode

Panduan ini membantu Anda membuka proyek dan menjalankan satu prompt. Akun berbayar tidak diperlukan jika Anda memilih model gratis yang tersedia.

## Yang diperlukan
- Windows 10/11, macOS, atau Linux.
- Koneksi internet.
- OpenCode Desktop dan satu model yang dapat dipilih.

## Langkah 1: Pasang dan buka aplikasi
Unduh OpenCode Desktop dari [halaman unduhan](https://opencode.ai/desktop), pasang, lalu buka aplikasinya. Jika Anda memilih versi terminal, petunjuknya ada di [halaman instalasi](https://opencode.ai/download).

## Langkah 2: Pilih model
Di sesi OpenCode, jalankan `/connect`, pilih penyedia, lalu ikuti petunjuknya. Setelah itu jalankan `/models` dan pilih salah satu model yang tampil. Akun dan model berbayar bersifat opsional.

Jika daftar model kosong, selesaikan koneksi penyedia terlebih dahulu. Lihat [panduan penyedia](https://opencode.ai/docs/providers/) bila diperlukan.

## Langkah 3: Buka proyek dan coba prompt
1. Buka folder `open-lecturer-ai` di OpenCode Desktop dan mulai sesi baru.
2. Pastikan `AGENTS.md` terlihat di akar folder proyek.
3. Kirim prompt ini:

   ```text
   Jelaskan tujuan repositori ini dalam lima poin singkat. Jawab dalam bahasa Indonesia.
   ```

4. Jika sudah berhasil, coba satu tugas akademik:

   ```text
   /create-summary
   Sumber: examples/physics/wave-interference/course-brief.md
   Audiens: mahasiswa Fisika Teknik tahun kedua
   Panjang: handout satu halaman
   Jawab dalam bahasa Indonesia.
   ```

## Tanda berhasil
Prompt pertama menghasilkan ringkasan singkat tentang isi proyek. Prompt kedua menghasilkan draf ringkasan materi yang dapat Anda cocokkan dengan `course-brief.md`.

## Sebelum memasukkan materi
Ketentuan model berbeda-beda. Jangan masukkan data mahasiswa, riset belum terbit, atau dokumen rahasia ke model sebelum memastikan hal itu sesuai kebijakan institusi dan ketentuan penyedia. Jangan bagikan API key.

## Jika terjadi kendala
- **Model tidak muncul:** jalankan `/connect` dan selesaikan pengaturan penyedia, lalu periksa `/models` lagi.
- **Folder tidak dikenali:** buka folder proyek yang berisi `AGENTS.md` dan mulai sesi baru.
- **Jawaban tidak konsisten:** periksa klaim penting terhadap sumber dan catat model yang digunakan.

Setelah ini, pilih tutorial yang sesuai kebutuhan Anda di [indeks tutorial](../README.md). Tidak perlu mengerjakannya secara berurutan.

# Mulai di sini — Open Lecturer AI di OpenCode Desktop

Panduan ini untuk dosen/guru yang ingin mulai tanpa coding, Git, atau terminal.

## 1. Pasang OpenCode Desktop

Unduh OpenCode Desktop dari [situs resmi](https://opencode.ai/download), pasang, lalu buka aplikasinya. Nama menu dapat berubah antarversi; cari tindakan untuk membuka folder atau project.

OpenCode adalah host aplikasi. Open Lecturer AI adalah repository yang berisi instruksi akademik, command opsional, skill, contoh, dan template. Tidak ada aplikasi desktop Open Lecturer AI terpisah.

## 2. Unduh dan ekstrak repository

Di halaman GitHub repository, pilih **Code → Download ZIP**, lalu ekstrak arsipnya. Git tidak dibutuhkan untuk mencoba.

## 3. Buka root repository

Di OpenCode Desktop, buka folder `open-lecturer-ai` hasil ekstraksi. Pilih folder yang langsung berisi:

```text
open-lecturer-ai/
├── README.md
├── AGENTS.md
├── opencode.jsonc
└── .opencode/
```

Jangan buka folder `workspace/` sebagai project. Jika root yang terbuka salah, OpenCode dapat melewatkan pengaturan dan command repository.

## 4. Mulai sesi dan pilih mode

Mulai sesi baru pada project tersebut.

- **Lecturer Lead**: pilihan utama untuk meminta AI membuat, menganalisis, atau merevisi pekerjaan akademik. Ini default project.
- **Plan**: diskusikan dan pertajam ide, bandingkan metode, atau tentukan arah sebelum meminta pekerjaan dibuat.

Anda boleh langsung mengetik secara natural. Command di bawah hanya shortcut; pengguna biasa tidak perlu menghafalnya.

## 5. Coba percakapan pertama

Pilih Lecturer Lead, lalu kirim:

```text
Buat rancangan kuliah 100 menit tentang interferensi untuk mahasiswa S1.
```

Contoh lain:

```text
Buat 5 soal konseptual tentang hukum Newton beserta rubrik singkat.
Bantu saya mempersempit ide penelitian tentang penggunaan AI oleh mahasiswa.
Analisis data kalibrasi sensor ini dan buat grafik yang sesuai.
```

Tinjau dan revisi hasilnya sebelum dipakai. Untuk keputusan penting seperti metode, nilai akhir, kesimpulan, atau publikasi, keputusan tetap pada dosen/peneliti.

## 6. Koneksi model

OpenCode memerlukan model/provider yang dapat Anda akses. Open Lecturer AI tidak mewajibkan provider berbayar, subscription, atau model tertentu. Pilih koneksi gratis/lokal bila tersedia dan sesuai; biaya, privasi, dan syarat layanan bergantung pada koneksi itu. Jangan tempelkan API key atau kata sandi ke percakapan atau file project.

## 7. Menemukan hasil

Jawaban pendek muncul di chat. Bila meminta hasil reusable sebagai file, Open Lecturer AI menaruh project artifact di `workspace/<nama-project>/`. Folder itu lokal dan diabaikan Git. File contoh yang sudah disediakan ada di `examples/`; template awal ada di `templates/`.

Minta lokasi file bila belum jelas. Untuk pekerjaan yang akan dilanjutkan, buka `PROJECT.md` di folder project agar tujuan, keputusan, artifact saat ini, dan langkah berikutnya tetap ringkas.

## Bantuan cepat

- Lecturer Lead atau Plan tidak terlihat: pastikan root repository yang benar terbuka, lalu buat sesi baru dan periksa daftar agent.
- Command tidak terlihat: gunakan permintaan bahasa biasa terlebih dahulu; command hanya shortcut. Jika tetap ingin memakainya, mulai sesi baru setelah root project benar.
- OpenCode belum dapat menjawab: pilih atau hubungkan provider/model yang tersedia di aplikasi. Repository tidak membawa akses model.
- Hasil file tidak ditemukan: periksa lokasi yang disebut assistant dan folder `workspace/<nama-project>/`; jangan menganggap jawaban chat otomatis tersimpan sebagai file.
- Perilaku lama muncul: ikuti [troubleshooting konfigurasi](troubleshooting/configuration.md).
- OpenCode tidak bisa membuka folder: ekstrak ZIP sampai menjadi folder biasa, bukan membuka ZIP; pilih direktori repository yang berisi `README.md` dan `opencode.jsonc`.

Lihat juga [README](../README.md), [contoh teaching](../examples/teaching/interferensi/README.md), dan [prinsip free-first](00-prinsip-free-first.md).

# 01 — Mulai di sini (tanpa perlu bisa coding)

Kalau Anda belum pernah memakai terminal atau Git, tidak masalah. Untuk mencoba, kita hanya memasang OpenCode, membuka folder proyek, lalu mengetik satu permintaan. Anda tidak perlu mengedit file konfigurasi.

## Langkah 1 — Pasang OpenCode

Buka [situs resmi OpenCode](https://opencode.ai) di browser, ikuti petunjuk pemasangan untuk komputer Anda, lalu buka aplikasinya sesuai instruksi tersebut. Cara pemasangan dapat berbeda menurut Windows, Mac, atau Linux. OpenCode adalah aplikasi untuk bekerja dengan AI dari folder berisi file.

OpenCode sendiri gratis/open-source. Agar model AI dapat menjawab, Anda perlu memilih koneksi/model yang tersedia di aplikasi. Periksa biaya, privasi, dan kebijakan institusi sebelum mengirim bahan kuliah atau data riset. OpenCode Go maupun provider berbayar tertentu bukan syarat proyek ini.

## Langkah 2 — Unduh folder proyek (cara paling mudah)

1. Buka halaman repository Open Lecturer AI di GitHub menggunakan browser.
2. Klik tombol **Code**, lalu pilih **Download ZIP**.
3. Buka file ZIP yang terunduh dan pilih **Extract All / Ekstrak Semua**.
4. Ingat lokasi folder `open-lecturer-ai` hasil ekstraksi. GitHub adalah situs untuk menyimpan dan berbagi repository; folder hasil ekstraksi berada di komputer Anda.

Jika Anda menerima folder proyek dari rekan, gunakan folder tersebut dan lewati unduhan.

## Langkah 3 — Buka PowerShell di folder proyek (Windows)

1. Buka File Explorer dan cari folder `open-lecturer-ai`.
2. Klik kanan ruang kosong di dalam folder. Pilih **Open in Terminal** atau **Open PowerShell window here** (nama menu berbeda menurut versi Windows).
3. Jendela terminal/PowerShell adalah tempat mengetik perintah teks. Pastikan lokasinya folder `open-lecturer-ai`.

Jika menu tersebut tidak ada: buka PowerShell dari menu Start, ketik `cd ` (huruf c, d, dan satu spasi), seret folder `open-lecturer-ai` dari File Explorer ke jendela PowerShell, lalu tekan Enter. `cd` artinya berpindah ke folder.

Di Mac/Linux, buka Terminal pada folder proyek dengan cara yang tersedia di sistem Anda.

## Langkah 4 — Buka OpenCode

**Buka di mana:** jendela PowerShell/Terminal yang sedang berada di folder proyek.
**Ketik:**

```powershell
opencode
```

Tekan Enter. Perintah ini membuka OpenCode dengan aturan dan command dari folder proyek. Jika layar OpenCode sudah terbuka, percakapan di dalamnya adalah tempat Anda mengetik permintaan akademik—bukan jendela PowerShell.

## Langkah 5 — Pilih koneksi AI

Ikuti petunjuk OpenCode untuk memilih atau menghubungkan model/provider yang tersedia bagi Anda. Nama provider berarti layanan atau sumber model AI; model adalah AI yang menghasilkan jawaban. Anda tidak perlu memahami istilah ini lebih jauh untuk mencoba command. Pilihan dan biaya bergantung pada koneksi yang digunakan. Gunakan model lokal bila sudah tersedia dan sesuai kebutuhan.

Jangan menempelkan kata sandi/API key ke chat atau file proyek. Jika organisasi Anda memiliki aturan penggunaan AI, ikuti aturan itu.

## Langkah 6 — Coba permintaan pertama

**Buka di mana:** kotak percakapan OpenCode setelah program berjalan.
**Ketik:**

```text
/teach
Topik: Interferensi Gelombang
Jenjang: S1
Durasi: 100 menit
```

OpenCode akan mengusulkan tujuan dan urutan materi. Periksa apakah sesuai mata kuliah Anda; koreksi atau setujui sebelum meminta pengembangan lebih lanjut. Cobalah demo file di `examples/teaching/interferensi/`.

## Jika mengalami masalah

- **“opencode is not recognized” / perintah tidak dikenali:** OpenCode mungkin belum terpasang atau terminal perlu ditutup lalu dibuka kembali setelah instalasi. Ulangi pemasangan dari situs resminya.
- **OpenCode terbuka tetapi belum dapat menjawab:** ikuti petunjuk koneksi/model di aplikasi. Repository tidak menyediakan akun model.
- **Command `/teach` tidak muncul:** pastikan OpenCode dibuka dari folder `open-lecturer-ai`, bukan folder lain. Tutup OpenCode, buka PowerShell pada folder proyek, lalu ketik `opencode` lagi.
- **Folder proyek tidak ditemukan:** di File Explorer, buka folder hasil ekstraksi ZIP dan pastikan memilih folder di dalamnya yang berisi `README.md`.
- **Perintah salah ketik:** gunakan tombol panah atas untuk memanggil perintah terakhir, perbaiki, lalu tekan Enter. Tidak ada file proyek yang dihapus oleh langkah quick start ini.

## Opsional — cara pengguna Git

Git adalah alat untuk mengambil dan memperbarui proyek. Jika sudah terpasang, buka PowerShell/Terminal pada lokasi tempat Anda ingin menyimpan proyek:

```powershell
git clone <URL-repository>
cd open-lecturer-ai
opencode
```

Ganti `<URL-repository>` dengan alamat repository. Baris `cd open-lecturer-ai` berpindah ke folder yang baru diunduh. Untuk mencoba pertama kali, Download ZIP lebih sederhana.

Mulai cukup dengan memakai command. Tutorial selanjutnya menjelaskan cara kerjanya; membuat atau mengubah skill adalah tahap opsional untuk pengguna yang ingin membangun.

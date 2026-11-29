# Mengaktifkan halaman GitHub Pages

Repository ini menyediakan landing page statis di `index.html` dengan stylesheet `styles.css`. Halaman dapat diterbitkan langsung dari branch `master`; tidak memerlukan framework, build step, API key, atau layanan backend.

## Aktifkan sekali di GitHub

1. Buka repository [Open Lecturer AI di GitHub](https://github.com/iwanconysetiadi/open-lecturer-ai).
2. Pilih **Settings** → **Pages**.
3. Pada **Build and deployment**, pilih **Deploy from a branch**.
4. Pilih branch `master` dan folder `/(root)`, lalu tekan **Save**.
5. Tunggu proses deployment selesai. GitHub akan menampilkan alamat halaman pada bagian Pages.

Halaman proyek ini akan tersedia di `https://iwanconysetiadi.github.io/open-lecturer-ai/` setelah Pages aktif dan perubahan repository sudah di-push.

## Memperbarui halaman

Edit `index.html` untuk konten dan struktur, atau `styles.css` untuk tampilannya. Setelah perubahan masuk ke branch `master`, GitHub Pages akan membangun ulang situs. Periksa tampilan pada ponsel dan desktop serta pastikan tautan unduh, repository, dan dokumentasi berfungsi.

Jika halaman belum muncul, pastikan sumber Pages tetap `master` + `/(root)`, file `index.html` berada di root repository, dan deployment terbaru berstatus berhasil pada **Settings → Pages**.

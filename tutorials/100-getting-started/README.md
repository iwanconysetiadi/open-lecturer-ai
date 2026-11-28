# Memulai dengan OpenCode

## Tujuan
Instal OpenCode Desktop, hubungkan model, buka proyek ini, dan selesaikan sesi pertama. Model gratis tersedia tanpa akun, sehingga Anda dapat mulai tanpa biaya.

## Sebelum Anda mulai
- Windows 10/11, macOS, atau Linux.
- Koneksi internet.
- Tidak diperlukan langganan AI berbayar untuk model gratis. Penyedia berbayar bersifat opsional.

## Langkah 1 - Instal OpenCode Desktop
1. Buka halaman unduhan: https://opencode.ai/desktop
2. Unduh build untuk platform Anda:
   - Windows x64: `opencode-desktop-win-x64.exe`
   - Windows ARM64: `opencode-desktop-win-arm64.exe`
   - macOS Apple silicon atau Intel: `.dmg` yang sesuai
   - Linux: `.deb`, `.rpm`, atau `.AppImage`
3. Jalankan installer dan luncurkan OpenCode.
4. Unduhan langsung Windows x64 opsional: https://opencode.ai/update/api/latest/desktop/opencode/opencode-desktop-win-x64.exe

Jika Anda lebih suka terminal daripada aplikasi desktop, lihat opsi instalasi di https://opencode.ai/download.

## Langkah 2 - Buat akun (opsional)
Model gratis berfungsi tanpa akun. Buat akun OpenCode Console hanya jika Anda menginginkan model berbayar, kredit, atau ruang kerja tim.

1. Buka https://opencode.ai/console
2. Masuk dengan akun Anda.
3. Tambahkan detail penagihan hanya jika Anda berencana menggunakan model berbayar.
4. Salin API key hanya jika Anda ingin menghubungkan secara manual.

Jauhkan API key dari berkas bersama, tangkapan layar, dan repositori ini.

## Langkah 3 - Hubungkan model ke aplikasi
1. Buka sesi di OpenCode Desktop.
2. Jalankan `/connect`.
3. Pilih `OpenCode` untuk model gratis dan Console, atau penyedia lain yang sudah Anda gunakan.
4. Selesaikan alur masuk, atau tempel API key saat diminta.
5. Jalankan `/models` dan pilih model yang tersedia.

Model gratis muncul di bawah penyedia `opencode`. Ketersediaan penyedia dan model bergantung pada proyek; jika daftar kosong, selesaikan penyiapan penyedia terlebih dahulu. Lihat https://opencode.ai/docs/providers/ untuk detail penyedia.

## Langkah 4 - Buka proyek ini
1. Di OpenCode Desktop, pilih untuk membuka proyek.
2. Pilih folder `open-lecturer-ai`.
3. Pastikan proyek memuat `AGENTS.md` dan `opencode.jsonc`.
4. Mulai sesi baru di proyek ini.

## Langkah 5 - Sesi pertama dengan model gratis
1. Jalankan `/models` dan pilih model gratis, misalnya `opencode/deepseek-v4.1-flash-free`.
2. Mulai dengan prompt berisiko rendah:

   ```text
   Summarize the purpose of this repository in five bullet points.
   ```

3. Lalu coba command akademik dari proyek ini:

   ```text
   /create-summary
   Source: the wave-interference course brief in examples/physics/wave-interference
   Audience: second-year Engineering Physics
   Length: one-page revision handout
   ```

4. Tinjau keluaran terhadap sumber dan kebijakan mata kuliah Anda sebelum menggunakannya.

## Model gratis dan privasi
- Model gratis adalah penawaran waktu terbatas dan dapat berubah, hilang, atau diganti.
- Beberapa model gratis menyimpan prompt atau menggunakannya untuk meningkatkan model. Jangan tempel catatan mahasiswa, riset yang belum dipublikasikan, atau dokumen rahasia.
- Untuk menyembunyikan model gratis, atur `OPENCODE_DISABLE_FREE_MODELS=1` pada proses server.
- Untuk data institusi, ikuti kebijakan institusi Anda dan utamakan penyedia dengan ketentuan penyimpanan data yang dapat diterima. Lihat https://opencode.ai/docs/models/ dan https://opencode.ai/docs/console/models/.

## Daftar periksa
- [ ] OpenCode Desktop terpasang dan diluncurkan.
- [ ] Penyedia terhubung dan setidaknya satu model terlihat di `/models`.
- [ ] Proyek terbuka dan `AGENTS.md` dimuat.
- [ ] Sesi pertama selesai dengan model gratis.
- [ ] Aturan privasi data ditinjau sebelum menempel materi sumber.

## Pemecahan masalah
- **Tidak ada model yang muncul:** selesaikan `/connect`, lalu buka kembali `/models`; penyedia harus tersedia di proyek ini.
- **Model gratis tidak ada:** perbarui OpenCode, pastikan model gratis tidak dinonaktifkan, dan periksa ketersediaan terkini di `/models`.
- **Model menjawab secara tidak konsisten:** kualitas model gratis bervariasi; catat pengenal model dan periksa ulang klaim penting.
- **Instruksi proyek diabaikan:** pastikan folder yang benar terbuka dan `AGENTS.md` ada di akar proyek.

## Langkah berikutnya
Lanjutkan dengan tutorial pengajaran secara berurutan, dimulai dari `101-create-diktat`. Lihat indeks tutorial di `tutorials/README.md`.

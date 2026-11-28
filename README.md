# Open Lecturer AI

**Alat bantu terbuka untuk membuat draf bahan ajar, asesmen, dan materi riset dengan AI—lalu memeriksanya sebelum digunakan.** Dirancang untuk dosen. Anda bisa mencobanya tanpa menulis kode.

Open Lecturer AI dijalankan di aplikasi [OpenCode Desktop](https://opencode.ai/desktop). Anggap OpenCode sebagai ruang kerja, dan proyek ini sebagai kumpulan contoh serta panduan yang Anda gunakan di dalamnya.

## Mulai dalam beberapa langkah

1. **Pasang OpenCode Desktop** dari [situs resminya](https://opencode.ai/desktop).
2. **Unduh proyek ini.** Di halaman GitHub, pilih **Code → Download ZIP**, lalu ekstrak berkasnya. [Unduh ZIP langsung](https://github.com/iwanconysetiadi/open-lecturer-ai/archive/refs/heads/master.zip). Anda tidak perlu memasang Git.
3. **Buka folder proyek** yang sudah diekstrak di OpenCode Desktop.
4. **Pilih model.** Di kolom percakapan, ketik `/models`, lalu pilih model bertanda **Free** jika tersedia. Untuk pilihan lain, ikuti [panduan koneksi GPT, Claude, atau Gemini](tutorials/108-connect-models/README.md). Model gratis dapat memiliki kuota dan aturan privasi yang berbeda.
5. **Ketik permintaan Anda** di kolom percakapan. Contoh, salin ini dan tempelkan bahan kuliah Anda di bagian bawah:

   ```text
   Ringkas bahan kuliah berikut untuk mahasiswa tahun kedua dalam bahasa Indonesia.
   Batasi ringkasan menjadi 5 poin. Pertahankan konsep dan persamaan penting.
   Jangan menambah sumber atau fakta yang tidak ada di bahan. Tandai bagian
   yang perlu saya periksa.

   BAHAN KULIAH:
   [tempel bahan di sini]
   ```

Jika perlu bantuan langkah demi langkah, ikuti [Tutorial Memulai](tutorials/100-getting-started/README.md).

## Pilih tugas

- **Menyiapkan bahan kuliah:** [diktat](tutorials/101-create-diktat/README.md), [ringkasan](tutorials/102-summarize-material/README.md), [presentasi](tutorials/104-create-ppt-structure/README.md), atau [RPS](tutorials/105-create-rps/README.md).
- **Menyusun penilaian:** [tugas](tutorials/103-create-assignment/README.md) atau [kuis](tutorials/106-create-quiz/README.md).
- **Membantu praktikum dan riset:** [laporan praktikum](tutorials/107-create-lab-report/README.md), [tinjauan literatur](tutorials/201-review-literature/README.md), atau [analisis data](tutorials/202-analyze-data/README.md).
- **Membuat dokumen PDF:** coba [satu prompt menjadi PDF LaTeX](tutorials/303-latex-thermodynamics/README.md) dan lihat [contoh PDF gas ideal](examples/latex/ideal-gas-handout/build/contoh-produksi.pdf).

Pilih satu tugas yang sesuai. Anda tidak perlu mempelajari semua panduan untuk mulai.

## Sebelum memakai hasilnya

- Periksa fakta, persamaan, dan angka dengan bahan sumber.
- Jangan masukkan data mahasiswa atau dokumen rahasia kecuali aturan institusi dan penyedia mengizinkannya.
- Sesuaikan hasil dengan kebutuhan mata kuliah dan tinjau sendiri sebelum dibagikan atau dinilai.

## Panduan lainnya

- [Semua tutorial](tutorials/README.md)
- [Panduan model gratis dan hemat token](tutorials/108-connect-models/README.md)
- [Peta folder Skill](tutorials/304-skill-map/README.md) — untuk yang ingin tahu kemampuan khusus di proyek.
- [Peta berkas proyek](PROJECT-MAP.md) dan [panduan kontributor](CONTRIBUTING.md)

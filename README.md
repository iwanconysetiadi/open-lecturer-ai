# Open Lecturer AI

**Buat draf bahan ajar, asesmen, dan dukungan riset dengan bantuan AI—lalu periksa sebelum digunakan.** Proyek ini menyediakan contoh dan panduan untuk dosen. Anda tidak perlu menulis kode untuk mencoba tugas-tugas yang sudah tersedia.

Open Lecturer AI berjalan di dalam [OpenCode Desktop](https://opencode.ai/desktop). Ini bukan aplikasi chat terpisah. Anda membuka folder proyek ini di OpenCode, lalu meminta bantuan lewat contoh prompt.

## Mengapa menggunakan OpenCode?

Anda bisa memilih berbagai model AI. Mulai dari model bertanda **Free** di `/models` atau model gratis dari penyedia yang Anda gunakan; pilihan, batas, dan ketentuan datanya dapat berubah. Proyek ini mengarahkan keluaran agar ringkas untuk menghemat token. Jangan aktifkan billing atau auto-recharge jika ingin menjaga biaya tetap nol. Baca [tutorial memilih model gratis dan hemat token](tutorials/108-connect-models/README.md) serta [informasi model OpenCode](https://opencode.ai/docs/models/).

## Mulai di sini

1. **Pasang OpenCode Desktop.** Unduh dari [situs OpenCode](https://opencode.ai/desktop) dan buka aplikasinya.
2. **Unduh proyek ini.** Pilih **Code → Download ZIP** di GitHub, lalu ekstrak ZIP ke folder yang mudah ditemukan. [Unduh ZIP langsung](https://github.com/iwanconysetiadi/open-lecturer-ai/archive/refs/heads/master.zip). Anda tidak perlu memakai Git.
3. **Buka foldernya.** Di OpenCode Desktop, buka folder hasil ekstrak `open-lecturer-ai` sebagai proyek.
4. **Hubungkan model.** Di sesi proyek, jalankan `/models` dan pilih model bertanda **Free** untuk mulai tanpa biaya API. Jika model tertentu diperlukan, jalankan `/connect` dan ikuti petunjuknya. Lihat [tutorial koneksi GPT, Claude, atau Gemini](tutorials/108-connect-models/README.md) untuk membandingkan akses gratis, langganan, dan API.
5. **Coba prompt pertama.** Salin ini ke sesi:

   ```text
   /create-diktat
   Topik: [topik kuliah Anda]
   Audiens: [program dan tingkat mahasiswa]
   Durasi: [lama pertemuan]
   Jawab dalam bahasa Indonesia.
   ```

Langkah bergambar dan bantuan jika macet ada di [Tutorial Memulai](tutorials/100-getting-started/README.md).

## Pilih yang ingin dibuat

- **Bahan kuliah:** [diktat](tutorials/101-create-diktat/README.md), [ringkasan](tutorials/102-summarize-material/README.md), atau [struktur presentasi](tutorials/104-create-ppt-structure/README.md).
- **Penilaian:** [tugas](tutorials/103-create-assignment/README.md), [kuis](tutorials/106-create-quiz/README.md), atau [RPS](tutorials/105-create-rps/README.md).
- **Praktikum, riset, dan penyuntingan:** [panduan praktikum](tutorials/107-create-lab-report/README.md), [tinjauan literatur](tutorials/201-review-literature/README.md), [analisis data](tutorials/202-analyze-data/README.md), [pemeriksaan draf](tutorials/203-validate-academic-output/README.md), atau [tinjauan tulisan generik dan berulang](tutorials/204-review-ai-slop/README.md).
- **Hasil siap dibagikan:** [ekspor PDF](tutorials/301-export-latex-pdf/README.md).

Anda cukup memilih satu tutorial yang sesuai kebutuhan. Tidak perlu mempelajari semua bagian proyek.

## Sebelum memakai hasil AI

- Cocokkan fakta dan persamaan dengan sumber asli.
- Gunakan CPL, aturan penilaian, dan kebijakan resmi dari institusi Anda. Jangan biarkan AI menebaknya.
- Jangan masukkan data mahasiswa atau dokumen rahasia sebelum memastikan aturan institusi dan penyedia model mengizinkannya.
- Dosen meninjau dan menyetujui bahan sebelum diajarkan, dinilai, atau dibagikan.

## Untuk yang ingin tahu lebih jauh

Di dalam proyek, **command** adalah pintasan seperti `/create-diktat`; **Skill** adalah panduan tugas yang bisa dipakai ulang; **Agent** mengatur langkah untuk suatu jenis tugas. Anda dapat memakai proyek tanpa mengubah atau memahami berkas-berkas tersebut.

- [Semua tutorial](tutorials/README.md)
- [Peta folder Skill dan cara memanggilnya](tutorials/304-skill-map/README.md)
- [Memilih dan memanggil Skill LaTeX](tutorials/304-skill-map/README.md)
- [Peta berkas proyek](PROJECT-MAP.md)
- [Panduan mutu akademik](docs/academic-quality.md)
- [Panduan untuk kontributor](CONTRIBUTING.md)

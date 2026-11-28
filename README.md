# Open Lecturer AI

**Open Lecturer AI adalah toolkit open-source untuk membangun alur kerja AI yang dapat diperiksa untuk dosen.** Toolkit ini menyediakan Skill, Agent, slash command, tutorial, dan panduan validasi yang dapat digunakan kembali dan berjalan di dalam [OpenCode Desktop](https://opencode.ai/desktop). Ini adalah template proyek dan sumber belajar, bukan aplikasi chat mandiri yang terpisah.

Repositori ini dirancang untuk pekerjaan akademik: materi pengajaran, asesmen, bantuan riset, komputasi ilmiah, dan validasi. AI dapat menyusun draf dan menganalisis; dosen tetap bertanggung jawab memeriksa sumber, keputusan akademik, privasi mahasiswa, penilaian, dan publikasi.

## Menggunakan di OpenCode Desktop pada Windows

Baru mengenal OpenCode? Ikuti [tutorial Memulai](tutorials/100-getting-started/README.md) untuk instalasi, pengaturan akun, koneksi model, dan menjalankan pertama kali dengan model gratis.

1. Pasang [OpenCode Desktop untuk Windows](https://opencode.ai/desktop) dan hubungkan penyedia di aplikasi. Pilihan yang didukung mencakup model Claude melalui Anthropic, model OpenAI/GPT, sign-in paket ChatGPT bila saat ini didukung, model Gemini melalui Google, dan penyedia lain. Persyaratan akses bervariasi: misalnya, akses OpenAI API dan sign-in paket ChatGPT adalah opsi yang berbeda. Lihat [Memilih Penyedia Model](handbook/03-models-and-providers.md) untuk panduan memilih. Penyedia/model yang Anda pilih dapat memengaruhi biaya, ketersediaan, dan cara prompt ditangani; ikuti aturan data institusi Anda.
2. Clone atau unduh repositori ini, lalu buka `D:\open-lecturer-ai` (atau folder checkout pilihan Anda) sebagai proyek di OpenCode Desktop.
3. Mulai sesi di proyek. Coba `/create-diktat`, `/create-assignment`, atau `/create-ppt-structure` dan berikan konteks mata kuliah serta materi sumber yang dibutuhkan untuk tugas tersebut.
4. Tinjau keluaran yang diusulkan dan setiap perubahan sebelum digunakan atau dibagikan. Untuk solusi tugas, pisahkan materi pengajar dari ringkasan yang ditujukan untuk mahasiswa.

OpenCode Desktop mendukung Windows dan memuat konfigurasi proyek serta berkas instruksi dari proyek yang dibuka. Lihat panduan resmi [Desktop](https://opencode.ai/desktop) dan [konfigurasi](https://opencode.ai/docs/config/) untuk detail pengaturan terkini. Alur kerja terminal juga dimungkinkan, tetapi bersifat opsional; tutorial di bawah ini mengasumsikan Desktop.

## Pilih mode kerja

Gunakan tingkat detail yang sesuai dengan keakraban Anda terhadap alat AI dan desain alur kerja akademik. Anda dapat berpindah antar-mode ini sesuai perubahan kebutuhan.

| Mode | Cara bekerja | Paling cocok untuk |
| --- | --- | --- |
| **1. Gunakan command siap pakai** | Jalankan command seperti `/create-summary` dan jelaskan tugas dengan bahasa biasa. Tambahkan audiens, cakupan, berkas sumber, dan batasan. | Mendapatkan draf pertama yang berguna dengan pengaturan minimal. |
| **2. Pandu alur kerja** | Minta Skill tertentu seperti `@data-analysis`, periksa langkah-langkahnya, dan beri tahu asisten langkah atau pemeriksaan mana yang penting untuk mata kuliah Anda. | Dosen yang menginginkan kontrol lebih tanpa mengedit berkas proyek. |
| **3. Sesuaikan kemampuan yang dapat digunakan kembali** | Edit Skill, Agent, Command, atau alur kerja di `.opencode/` dan bandingkan keluarannya. | Pengguna yang nyaman menyesuaikan instruksi terstruktur. |
| **4. Bangun dan validasi alur kerja proyek** | Tambahkan kemampuan, contoh, dan tutorial baru; jalankan validator proyek dan tinjau perubahannya. | Kontributor dan dosen yang cukup percaya diri secara teknis untuk mengembangkan alur kerja yang dapat digunakan kembali. |

Mulailah dengan mode pertama. Beralih ke mode berikutnya saat Anda menginginkan kontrol lebih atas urutan, format keluaran, atau validasi. Lihat [Mulai di Sini](handbook/00-start-here.md), [Skill dan Agent](handbook/01-skills-and-agents.md), dan [Memilih Penyedia Model](handbook/03-models-and-providers.md).

## Yang dapat Anda bangun

- Catatan kuliah, diktat, dan handout
- Tugas, kuis, ujian, dan rubrik
- Rencana pembelajaran semester (RPS) dengan pemetaan CPL-CPMK
- Struktur naratif PowerPoint / slide
- Panduan laboratorium dan struktur laporan
- Tinjauan literatur dan ringkasan artikel
- Rencana analisis data yang reprodusibel
- Validasi ilmiah dan alur kerja peninjau
- PDF siap cetak dari LaTeX (artikel, laporan, slide, ujian)
- Skill, Agent, dan Command baru yang dihasilkan dari deskripsi tugas

## Jalur pembelajaran

`Tugas akademik -> Prompt -> Skill -> Agent -> Alur kerja -> Validasi -> Tinjauan dosen`

## Peta repositori

- `.opencode/skills/` kemampuan akademik yang dapat digunakan kembali
- `.opencode/agents/` agent pengajaran dan riset spesialis
- `.opencode/commands/` slash command yang praktis
- `tutorials/` pelajaran langkah demi langkah dengan contoh keluaran
- `workflows/` resep end-to-end untuk tugas dosen
- `examples/` contoh fisika-teknik yang realistis
- `handbook/` konsep dan panduan desain
- `docs/` panduan mutu akademik dan reproduktibilitas
- `tests/` validator proyek yang ringan

## Reproduktibilitas dan tinjauan

Keluaran AI dapat bervariasi menurut model, penyedia, materi sumber, dan prompt. Untuk pekerjaan yang harus reprodusibel, catat batas masukan, alur kerja atau Skill yang digunakan, pengenal model/penyedia bila tersedia, tanggal, asumsi, dan tinjauan dosen. Gunakan [panduan reproduktibilitas](docs/reproducible-workflows.md) sebagai template catatan yang ringkas. Jangan menyertakan data mahasiswa atau riset yang bersifat rahasia ke penyedia kecuali institusi Anda mengizinkannya.

## Berkontribusi

Kontribusi sangat diterima: Skill, Agent, tutorial, contoh, dataset, pemeriksaan validasi, dan terjemahan. Lihat [CONTRIBUTING.md](CONTRIBUTING.md). Ini adalah proyek awal dan dimaksudkan untuk dikembangkan secara terbuka.

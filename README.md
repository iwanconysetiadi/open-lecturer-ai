# Open Lecturer AI

**Human-led. AI-assisted. Open by design.**

*Automate the repetitive. Preserve the intellectual.*

> **GitHub Pages:** sumber landing page ada di [`index.html`](index.html); [ikuti panduan aktivasi](docs/publish-pages.md). · [Panduan mulai](docs/start-here.md) · [Unduh ZIP](https://github.com/iwanconysetiadi/open-lecturer-ai/archive/refs/heads/master.zip)

## North Star

Seorang dosen atau guru tanpa kemampuan coding harus bisa memperoleh hasil akademik yang berguna dalam beberapa menit, sambil memahami bahwa AI hanya membantu dan keputusan akademik tetap berada di tangan manusia. Karena itu, setiap fitur, agent, workflow, skill, atau abstraksi harus mendukung tujuan ini; jika tidak, jangan tambahkan.

Open Lecturer AI adalah tutorial dan starter kit agentic AI untuk dosen dan pendidik berbasis OpenCode. Proyek ini membantu pekerjaan akademik yang repetitif—merancang bahan ajar, menyusun rencana riset, menyiapkan proposal atau laporan, dan meninjau draft—agar pendidik punya lebih banyak waktu untuk berpikir, mengajar, meneliti, membaca, berdiskusi, berinovasi, dan membimbing mahasiswa.

AI tidak menggantikan penilaian akademik. Ia membantu membuat draft dan analisis yang dapat diperiksa, sementara manusia memutuskan.

## Mulai dengan percakapan biasa

Tulis kebutuhan dengan bahasa sehari-hari. Anda tidak perlu menghafal command, skill, atau workflow. Open Lecturer AI memilih alur sekecil mungkin: tugas kecil dijawab langsung; pekerjaan panjang bisa disimpan dan dilanjutkan.

```text
OpenCode Desktop → buka root repository → mulai percakapan → jawaban atau artifact yang dapat ditinjau
```

OpenCode Desktop adalah aplikasinya. Repository ini menyediakan kemampuan akademik di dalamnya; tidak perlu memasang aplikasi Open Lecturer AI terpisah.

## Prinsip

- **Human-led:** AI boleh membantu menyusun, menganalisis, menyarankan, dan mengkritik. Pendidik menyetujui, menafsirkan, menilai, menyimpulkan, dan memublikasikan.
- **Free-first:** OpenCode gratis/open-source menjadi fondasi. Provider dan model bersifat pilihan; model lokal dapat digunakan bila sesuai. Ketersediaan layanan gratis dapat berubah.
- **Provider-agnostic:** konfigurasi starter tidak mengunci provider maupun model.
- **Evidence-grounded:** referensi, DOI, data, dan hasil tidak boleh dikarang.
- **Token-efficient:** gunakan konteks minimum yang cukup, skill sesuai kebutuhan, dan simpan state penting dalam file.

## Quick start — OpenCode Desktop, tanpa terminal

Anda tidak perlu bisa coding, memasang Git, atau membuka terminal untuk mulai.

1. Pasang [OpenCode Desktop](https://opencode.ai/download) dan buka aplikasinya.
2. Unduh repository ini sebagai ZIP dari GitHub, lalu ekstrak.
3. Di OpenCode Desktop, pilih **Open folder** atau pilihan setara. Buka folder `open-lecturer-ai` yang berisi `README.md`, `AGENTS.md`, `opencode.jsonc`, dan `.opencode/`.
4. Mulai sesi baru. Pilih **Lecturer Lead** untuk bekerja atau **Plan** untuk berdiskusi.
5. Ketik permintaan biasa, misalnya: `Buat rancangan kuliah 100 menit tentang interferensi untuk mahasiswa S1.`

OpenCode memerlukan koneksi/model AI yang tersedia bagi Anda. Open Lecturer AI tidak mewajibkan provider berbayar atau model tertentu. Pilihan gratis/lokal dapat digunakan bila tersedia dan sesuai kebutuhan.

Panduan pemula: [`docs/start-here.md`](docs/start-here.md). Contoh bahan ajar: [`examples/teaching/interferensi/README.md`](examples/teaching/interferensi/README.md).

## Plan atau Lecturer Lead?

| Pilihan | Gunakan untuk |
| --- | --- |
| **Plan** | Diskusikan ide, bandingkan pilihan, kritik rencana, dan tentukan arah sebelum bekerja. |
| **Lecturer Lead** | Minta Open Lecturer AI membuat, menganalisis, atau merevisi pekerjaan akademik. Ini pilihan utama dan default project. |

Pengguna cukup memakai Plan atau Lecturer Lead.

## Shortcut (opsional)

Permintaan natural-language adalah cara utama. Anda dapat memakai command ini sebagai shortcut.

| Command | Kegunaan |
| --- | --- |
| `/teach` | Merancang sesi, bahan ajar, atau arsitektur slide dengan checkpoint dosen. |
| `/assess` | Membuat draft asesmen atau bank soal dengan blueprint, kunci, rubrik, dan review. |
| `/export` | Menyiapkan satu artifact terpilih ke Markdown, LaTeX, DOCX, atau PDF. |
| `/research` | Menyusun rencana riset dari framing hingga desain dan analisis, dengan checkpoint peneliti. |
| `/proposal` | Menyusun proposal bertahap dari call/problem hingga work plan dan review. |
| `/report` | Menyusun laporan dengan jejak evidence dan pemisahan hasil, temuan, interpretasi. |
| `/review` | Meninjau proposal, metodologi, manuscript, report, interpretasi data, atau bahan ajar. |
| `/analyze` | Menginspeksi, memvalidasi, lalu menganalisis data dengan checkpoint metode dan perubahan. |

Grafik, fitting, uncertainty, dan simulasi tetap dapat diminta dengan bahasa biasa; Lecturer Lead memilih kemampuan yang sesuai. Untuk pekerjaan besar, mulai dengan struktur dan setujui arahnya sebelum ekspansi.

Panduan analisis, komputasi ilmiah, grafik, curve fitting, uncertainty, dan reproducibility tersedia di [`docs/25-data-analysis.md`](docs/25-data-analysis.md) sampai [`docs/30-reproducible-analysis.md`). Coba [demo analisis kalibrasi sintetis](examples/data-analysis/calibration/README.md) dan [contoh grafik ilmiah](examples/scientific-graphs/README.md); keduanya bukan data atau hasil eksperimen.

Panduan fase research, proposal, report, scientific validation, dan reference management ada di [`docs/18-workflow-research.md`](docs/18-workflow-research.md) sampai [`docs/24-reference-management.md`](docs/24-reference-management.md). Sampaikan tugas dengan bahasa biasa; Lecturer Lead akan meminta informasi yang benar-benar diperlukan dan menyimpan keputusan/evidence di `PROJECT.md` untuk pekerjaan yang berlanjut.

Contoh permintaan research:

```text
Bantu saya mempersempit ide penelitian tentang penggunaan AI oleh mahasiswa.
```

Sistem akan membantu memperjelas konteks dan kebutuhan bukti. Anda tidak perlu tahu istilah metode atau skill internal.

## Contoh

```text
Buat rancangan kuliah 100 menit tentang interferensi untuk mahasiswa S1.
```

Contoh workflow dan artifact singkat tersedia di `examples/teaching/interferensi/`. File `PROJECT.md` menyimpan tujuan, asumsi, bukti, keputusan, dan tindakan berikutnya agar pekerjaan bisa dilanjutkan tanpa mengandalkan riwayat chat.

Contoh asesmen:

```text
Buat 5 soal konseptual tentang hukum Newton beserta rubrik singkat.
```

Lihat demo teaching dan paket asesmen mini di `examples/assessment/interferensi/`. Kunci jawaban disimpan terpisah dari file soal.

Untuk permintaan struktur presentasi, `/teach` menggunakan alur slide tersendiri. Lihat contoh ringkas di `examples/teaching/slides-interferensi/`. Permintaan bank soal dapat memakai `/assess`; contoh publiknya ada di `examples/assessment/question-bank-interferensi/`. Bahan yang akan diekspor tetap bersumber dari Markdown; lihat `examples/export/` dan tutorial ekspor.

## File hasil dan kelanjutan project

Jawaban pendek biasanya cukup di chat. Untuk hasil yang ingin disimpan atau dilanjutkan, minta dibuatkan file. Artifact pengguna disimpan di `workspace/<nama-project>/`; folder `workspace/` diabaikan Git agar draft lokal tidak ikut terunggah.

Untuk pekerjaan panjang, `PROJECT.md` menyimpan tujuan, audiens, keputusan yang disetujui, artifact saat ini, dan langkah berikutnya. Gunakan hanya bila pekerjaan perlu dilanjutkan; task kecil tidak membutuhkan project state.

Mulai dari [`docs/start-here.md`](docs/start-here.md), lalu buka panduan yang sesuai, misalnya [`docs/25-data-analysis.md`](docs/25-data-analysis.md) atau [`docs/18-workflow-research.md`](docs/18-workflow-research.md).

Jika OpenCode masih memakai perilaku lama, lihat [`docs/troubleshooting/configuration.md`](docs/troubleshooting/configuration.md). Maintainer dapat memakai [`docs/release-checklist.md`](docs/release-checklist.md).

## Kontribusi

Kontribusi kecil sangat berguna: perbaikan dokumentasi, skill, workflow, contoh, atau bug fix. Baca [`CONTRIBUTING.md`](CONTRIBUTING.md) dan [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

## Kendali dan batas

AI membantu menyusun dan menganalisis; dosen/peneliti tetap meninjau, merevisi, memutuskan nilai, metode, kesimpulan, dan publikasi. Referensi, data, dan hasil tidak boleh dikarang. Periksa privasi dan kebijakan institusi sebelum membagikan bahan akademik.

## Struktur repository

- `.opencode/agents/` — Lecturer Lead.
- `.opencode/commands/` — delapan shortcut akademik opsional.
- `.opencode/skills/` — capability yang dipilih sesuai kebutuhan.
- `docs/` — panduan pengguna dan maintainer.
- `policies/` — kendali manusia dan evidence.
- `templates/` — template project ringkas.
- `examples/` — contoh akademik, termasuk data sintetis.
- `workspace/` — draft dan artifact pengguna.

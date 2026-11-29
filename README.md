# Open Lecturer AI

**Human-led. AI-assisted. Open by design.**

*Automate the repetitive. Preserve the intellectual.*

## North Star

Seorang dosen atau guru tanpa kemampuan coding harus bisa memperoleh hasil akademik yang berguna dalam beberapa menit, sambil memahami bahwa AI hanya membantu dan keputusan akademik tetap berada di tangan manusia. Karena itu, setiap fitur, agent, workflow, skill, atau abstraksi harus mendukung tujuan ini; jika tidak, jangan tambahkan.

Open Lecturer AI adalah tutorial dan starter kit agentic AI untuk dosen dan pendidik berbasis OpenCode. Proyek ini membantu pekerjaan akademik yang repetitif—merancang bahan ajar, menyusun rencana riset, menyiapkan proposal atau laporan, dan meninjau draft—agar pendidik punya lebih banyak waktu untuk berpikir, mengajar, meneliti, membaca, berdiskusi, berinovasi, dan membimbing mahasiswa.

AI tidak menggantikan penilaian akademik. Ia membantu membuat draft dan analisis yang dapat diperiksa, sementara manusia memutuskan.

## Mengapa workflow, bukan hanya chat?

Chat dapat menghasilkan teks, tetapi pekerjaan akademik juga memerlukan tujuan yang jelas, bukti yang dapat dilacak, checkpoint, revisi, dan artifact yang dapat digunakan kembali. Starter ini menyimpan keputusan dan hasil dalam file agar workflow lebih mudah diulang dan diaudit.

```text
Prompt → command → skill → workflow → agent → human checkpoint → artifact
```

Tidak setiap tugas memerlukan semua tahap. Tugas sederhana cukup dijawab langsung atau memakai satu skill; tugas kompleks berjalan bertahap dengan persetujuan manusia.

## Prinsip

- **Human-led:** AI boleh membantu menyusun, menganalisis, menyarankan, dan mengkritik. Pendidik menyetujui, menafsirkan, menilai, menyimpulkan, dan memublikasikan.
- **Free-first:** OpenCode gratis/open-source menjadi fondasi. Provider dan model bersifat pilihan; model lokal dapat digunakan bila sesuai. Ketersediaan layanan gratis dapat berubah.
- **Provider-agnostic:** konfigurasi starter tidak mengunci provider maupun model.
- **Evidence-grounded:** referensi, DOI, data, dan hasil tidak boleh dikarang.
- **Token-efficient:** gunakan konteks minimum yang cukup, skill sesuai kebutuhan, dan simpan state penting dalam file.

## Quick start — tanpa coding

Anda tidak perlu tahu cara membuat program untuk mencoba starter ini. Kita akan memasang OpenCode, membuka folder proyek, lalu mengetik satu permintaan.

1. Pasang [OpenCode](https://opencode.ai) mengikuti panduannya. Tidak perlu OpenCode Go atau akun berbayar tertentu.
2. **Cara paling mudah:** di halaman repository GitHub, klik **Code → Download ZIP**, lalu ekstrak file ZIP. Buka folder `open-lecturer-ai` hasil ekstraksi.
3. Buka PowerShell di Windows: tekan tombol Windows, ketik `PowerShell`, lalu pilih aplikasinya. Di Mac/Linux, buka aplikasi Terminal.
4. Ketik `cd ` (termasuk spasi), seret folder `open-lecturer-ai` ke jendela terminal, lalu tekan Enter. `cd` berarti berpindah ke folder tersebut.
5. Di jendela yang sama ketik `opencode`, lalu tekan Enter. Pilih model/provider yang tersedia bagi Anda; biaya dan syaratnya bergantung pada pilihan itu.
6. Setelah layar percakapan OpenCode terbuka, ketik `/teach Topik: Interferensi Gelombang, Jenjang: S1, Durasi: 100 menit.`

**Untuk pengguna lanjut:** repository dapat diambil dengan `git clone <URL-repository>`. Panduan dengan langkah dan bantuan error umum ada di [`docs/01-mulai-di-sini.md`](docs/01-mulai-di-sini.md). Demo ada di [`examples/teaching/interferensi/README.md`](examples/teaching/interferensi/README.md).

## Command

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
| `/plot` | Merancang grafik ilmiah, caption, dan provenance data. |
| `/fit` | Merencanakan curve fitting beserta asumsi dan diagnostics. |
| `/uncertainty` | Menyusun atau menghitung ketidakpastian pengukuran dari input yang tersedia. |
| `/simulate` | Merancang atau menjalankan simulasi numerik dengan benchmark dan pemeriksaan. |

Gunakan command sebagai titik mulai; agent memilih skill yang relevan. Jangan mulai dari output besar seperti puluhan slide sebelum struktur disetujui.

Panduan analisis, komputasi ilmiah, grafik, curve fitting, uncertainty, dan reproducibility tersedia di [`docs/25-data-analysis.md`](docs/25-data-analysis.md) sampai [`docs/30-reproducible-analysis.md`). Coba [demo analisis kalibrasi sintetis](examples/data-analysis/calibration/README.md) dan [contoh grafik ilmiah](examples/scientific-graphs/README.md); keduanya bukan data atau hasil eksperimen.

Panduan fase research, proposal, report, scientific validation, dan reference management ada di [`docs/18-workflow-research.md`](docs/18-workflow-research.md) sampai [`docs/24-reference-management.md`](docs/24-reference-management.md). Command lanjutan meminta input seperlunya dan menyimpan keputusan/evidence di `PROJECT.md`; pengguna tidak perlu memahami skill internal.

Contoh awal penggunaan `/research`:

```text
/research
Topik: sensor serat optik untuk pemantauan kualitas air
Tujuan awal: bantu saya memilih pertanyaan yang bisa diteliti
Jenis riset: belum tahu
Data/sumber yang tersedia: belum ada
```

Sistem akan membantu memperjelas konteks dan kebutuhan bukti; Anda tidak perlu tahu istilah metode atau skill internal sebelum mulai.

## Contoh

```text
/teach Topik: Interferensi Gelombang, Jenjang: S1, Durasi: 100 menit.
```

Contoh workflow dan artifact singkat tersedia di `examples/teaching/interferensi/`. File `PROJECT.md` menyimpan tujuan, asumsi, bukti, keputusan, dan tindakan berikutnya agar pekerjaan bisa dilanjutkan tanpa mengandalkan riwayat chat.

Contoh `/assess`:

```text
/assess
Tujuan belajar: menjelaskan interferensi konstruktif dan destruktif
Tujuan asesmen: latihan formatif
Format: pilihan ganda, soal hitung, jawaban singkat
```

Lihat demo teaching dan paket asesmen mini di `examples/assessment/interferensi/`. Kunci jawaban disimpan terpisah dari file soal.

Untuk permintaan struktur presentasi, `/teach` menggunakan alur slide tersendiri. Lihat contoh ringkas di `examples/teaching/slides-interferensi/`. Permintaan bank soal dapat memakai `/assess`; contoh publiknya ada di `examples/assessment/question-bank-interferensi/`. Bahan yang akan diekspor tetap bersumber dari Markdown; lihat `examples/export/` dan tutorial ekspor.

## Struktur repository

- `.opencode/agents/` — satu agent utama, `lecturer-lead`.
- `.opencode/commands/` — dua belas command akademik untuk teaching, assessment, research, pelaporan, review, analisis data, dan komputasi ilmiah.
- `.opencode/skills/` — kemampuan teaching, research, proposal, report, review, analisis, dan komputasi ilmiah yang dipilih sesuai kebutuhan.
- `docs/` — tutorial berurutan dari free-first hingga membuat workflow.
- `policies/` — batas kendali manusia dan klasifikasi bukti.
- `templates/` — template state proyek.
- `examples/` — demo akademik ringkas.
- `workspace/` — tempat kerja pengguna, bukan sumber kebijakan.

## Jalur belajar

**Pakai dulu:** ikuti Quick Start dan coba `/teach`. **Pahami cara kerja:** baca tutorial command, skill, dan workflow. **Modifikasi jika perlu:** lanjut ke panduan membuat skill/workflow dan kontribusi. Anda tidak perlu mengerti struktur internal untuk mencoba.

Urutan dokumentasi dimulai dari `docs/00-prinsip-free-first.md` dan `docs/01-mulai-di-sini.md`; panduan memilih command ada di `docs/09-memilih-workflow.md`. Panduan teaching, asesmen, slide, bank soal, serta ekspor ada di `docs/10-workflow-teaching.md` sampai `docs/17-export-docx-pdf-latex.md`; panduan research dan report ada di `docs/18-workflow-research.md` sampai `docs/24-reference-management.md`. Bangun pemahaman dari command dan skill sebelum mempertimbangkan agent tambahan.

Untuk analisis data dan scientific computing, lanjutkan dari `docs/25-data-analysis.md`; setiap panduan baru membahas grafik, fitting, uncertainty, dan analisis yang dapat diulang.

## Kontribusi

Kontribusi kecil sangat berguna: perbaikan dokumentasi, skill, workflow, contoh, paket disiplin, atau bug fix. Baca [`CONTRIBUTING.md`](CONTRIBUTING.md) dan [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

## Catatan akademik

Starter ini membantu menyusun pekerjaan, bukan menjamin kebenaran ilmiah atau kepatuhan pada aturan institusi. Periksa sumber, data, metode, privasi, dan kebijakan akademik setempat. Manusia bertanggung jawab atas penilaian, kesimpulan, dan publikasi.

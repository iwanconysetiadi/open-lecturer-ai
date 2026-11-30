# Open Lecturer AI

**Human-led. AI-assisted. Open by design.**

*Automate the repetitive. Preserve the intellectual.*

> **GitHub Pages:** sumber landing page ada di [`index.html`](index.html); [ikuti panduan aktivasi](docs/publish-pages.md). · [Panduan mulai](docs/start-here.md) · [Unduh ZIP](https://github.com/iwanconysetiadi/open-lecturer-ai/archive/refs/heads/master.zip)

## Untuk apa Open Lecturer AI?

Open Lecturer AI adalah tutorial dan starter kit berbasis OpenCode yang membantu dosen dan guru menangani pekerjaan akademik rutin. Cukup ceritakan kebutuhan dengan bahasa sehari-hari; Anda tidak perlu bisa coding atau memahami skill dan workflow di baliknya. Untuk tugas yang jelas dan sederhana, draft awal bisa siap ditinjau dalam beberapa menit.

Gunakan untuk merancang bahan ajar dan asesmen, menyusun rencana riset, menyiapkan proposal atau laporan, serta meninjau draft. Dengan mengurangi pekerjaan berulang, pendidik punya lebih banyak waktu untuk mengajar, meneliti, berdiskusi, berinovasi, dan membimbing mahasiswa.

AI membantu menyusun draft dan analisis; pendidik tetap memeriksa bukti, merevisi hasil, dan mengambil semua keputusan akademik.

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
| `/export` | Menyiapkan source LaTeX dan PDF hasil compile; DOCX hanya bila diminta. |
| `/research` | Menyusun rencana riset dari framing hingga desain dan analisis, dengan checkpoint peneliti. |
| `/proposal` | Menyusun proposal bertahap dari call/problem hingga work plan dan review. |
| `/report` | Menyusun laporan dengan jejak evidence dan pemisahan hasil, temuan, interpretasi. |
| `/review` | Meninjau proposal, metodologi, manuscript, report, interpretasi data, atau bahan ajar. |
| `/analyze` | Menginspeksi, memvalidasi, lalu menganalisis data dengan checkpoint metode dan perubahan. |

## Katalog 65 skill

Skill adalah panduan kerja khusus yang dibaca sesuai kebutuhan; pengguna tidak perlu memilihnya satu per satu. Lecturer Lead memilih skill yang paling relevan untuk permintaan. Klik nama skill untuk membaca instruksi lengkapnya.

| Skill | Area | Kegunaan |
| --- | --- | --- |
| [academic-style](.opencode/skills/academic-style/SKILL.md) | Penulisan | Memperbaiki keterbacaan, terminologi, dan nada akademik tanpa mengubah makna atau tingkat kepastian. |
| [academic-writing](.opencode/skills/academic-writing/SKILL.md) | Penulisan | Mengarahkan penulisan atau revisi ke panduan yang sesuai sambil mempertahankan kekuatan klaim. |
| [analysis-diagnostics](.opencode/skills/analysis-diagnostics/SKILL.md) | Analisis data | Memeriksa residual, pengamatan berpengaruh, konvergensi, sensitivitas, ketidakpastian, dan risiko overfit. |
| [analysis-plan](.opencode/skills/analysis-plan/SKILL.md) | Analisis data | Menyusun rencana analisis sebelum melihat hasil dan memilih pendekatan sesuai jenis data serta pertanyaan. |
| [assessment-blueprint](.opencode/skills/assessment-blueprint/SKILL.md) | Pengajaran & asesmen | Memetakan tujuan belajar ke bentuk soal, cakupan, bobot, jumlah, dan tingkat kesulitan. |
| [assessment-review](.opencode/skills/assessment-review/SKILL.md) | Pengajaran & asesmen | Meninjau keselarasan, kejelasan, kesulitan, fairness, dan kelayakan asesmen. |
| [beamer-presentation](.opencode/skills/beamer-presentation/SKILL.md) | Dokumen & presentasi | Membuat source presentasi akademik Beamer dan PDF dari peta slide yang disetujui. |
| [budget-rationale](.opencode/skills/budget-rationale/SKILL.md) | Proposal & perencanaan | Memeriksa konsistensi kategori dan alasan anggaran dengan metode tanpa mengarang angka. |
| [chapter-continuity](.opencode/skills/chapter-continuity/SKILL.md) | Buku ajar | Memeriksa konsistensi istilah, prasyarat, dan alur antarbagian atau bab yang dipilih. |
| [chapter-outline](.opencode/skills/chapter-outline/SKILL.md) | Buku ajar | Menyusun kerangka bab yang siap dikembangkan bertahap dan sesuai pembaca. |
| [claim-evidence-alignment](.opencode/skills/claim-evidence-alignment/SKILL.md) | Bukti & review | Memeriksa apakah cakupan dan kepastian klaim sebanding dengan bukti pendukung. |
| [concept-sequencing](.opencode/skills/concept-sequencing/SKILL.md) | Pengajaran & asesmen | Mengurutkan konsep dari prasyarat menuju aplikasi dan memeriksa beban belajar/sesi. |
| [concise-scientific-writing](.opencode/skills/concise-scientific-writing/SKILL.md) | Penulisan | Memadatkan tulisan ilmiah tanpa menghapus logika, atribusi, batas, atau ketidakpastian. |
| [content-map](.opencode/skills/content-map/SKILL.md) | Pengajaran & asesmen | Membuat peta konsep yang menghubungkan prasyarat, konsep inti, dukungan, dan aplikasi. |
| [curve-fitting](.opencode/skills/curve-fitting/SKILL.md) | Analisis data | Membandingkan model kurva berdasarkan alasan pemilihan, parameter, residual, ketidakpastian, dan risiko ekstrapolasi. |
| [data-inspection](.opencode/skills/data-inspection/SKILL.md) | Analisis data | Memeriksa struktur dan pola data tanpa mengubah atau membersihkan data mentah. |
| [data-validation](.opencode/skills/data-validation/SKILL.md) | Analisis data | Memeriksa kesesuaian struktur dan nilai data dengan kebutuhan analisis, beserta status yang dapat ditelusuri. |
| [document-continuity](.opencode/skills/document-continuity/SKILL.md) | Dokumen & presentasi | Memeriksa konsistensi istilah, notasi, tujuan, metode, hasil, referensi, dan klaim lintas dokumen panjang. |
| [document-export](.opencode/skills/document-export/SKILL.md) | Dokumen & presentasi | Menyiapkan source LaTeX dan PDF akademik hasil compile, termasuk pemeriksaan visual bila tersedia. |
| [evidence-check](.opencode/skills/evidence-check/SKILL.md) | Bukti & review | Mengklasifikasikan klaim akademik dan menunjukkan bukti yang tersedia atau masih diperlukan. |
| [evidence-synthesis](.opencode/skills/evidence-synthesis/SKILL.md) | Bukti & review | Menautkan klaim laporan ke evidence yang tersedia dan menandai kekosongan tanpa mengarang. |
| [exercise-design](.opencode/skills/exercise-design/SKILL.md) | Pengajaran & asesmen | Membuat latihan secukupnya dengan variasi tujuan belajar dan tingkat tantangan. |
| [experimental-design](.opencode/skills/experimental-design/SKILL.md) | Riset & proposal | Merancang eksperimen dengan kontrol, replikasi, kalibrasi, ketidakpastian, keselamatan, dan pencatatan data. |
| [hypothesis-design](.opencode/skills/hypothesis-design/SKILL.md) | Riset & proposal | Merumuskan hipotesis atau prediksi yang dapat diuji dan membedakannya dari asumsi serta pertanyaan eksploratif. |
| [learning-objectives](.opencode/skills/learning-objectives/SKILL.md) | Pengajaran & asesmen | Menyusun tujuan belajar yang spesifik, terukur, serta sesuai jenjang dan waktu. |
| [lecture-notes-writing](.opencode/skills/lecture-notes-writing/SKILL.md) | Buku ajar | Menulis catatan kuliah yang ringkas dan praktis untuk dosen atau peserta kuliah. |
| [lesson-outline](.opencode/skills/lesson-outline/SKILL.md) | Pengajaran & asesmen | Mengubah tujuan belajar menjadi kerangka sesi dengan alokasi waktu yang masuk akal. |
| [limitation-analysis](.opencode/skills/limitation-analysis/SKILL.md) | Riset & proposal | Mengidentifikasi batas data, metode, sampel, pengukuran, dan generalisasi secara spesifik. |
| [literature-mapping](.opencode/skills/literature-mapping/SKILL.md) | Riset & proposal | Memetakan tema, metode, konteks, temuan, konflik, dan keterbatasan dari sumber yang benar-benar diakses. |
| [material-architecture](.opencode/skills/material-architecture/SKILL.md) | Pengajaran & asesmen | Merancang struktur bahan ajar menengah atau panjang sebelum penulisan dimulai. |
| [measurement-uncertainty](.opencode/skills/measurement-uncertainty/SKILL.md) | Analisis data | Menghitung dan membedakan ketidakpastian pengukuran serta propagasinya dengan asumsi eksplisit. |
| [methodology-audit](.opencode/skills/methodology-audit/SKILL.md) | Riset & proposal | Meninjau ancaman validitas, bias, asumsi statistik, reproduksibilitas, dan kelayakan desain. |
| [methodology-design](.opencode/skills/methodology-design/SKILL.md) | Riset & proposal | Membandingkan pilihan desain penelitian berdasarkan pertanyaan, data, validitas, etika, dan kelayakan. |
| [misconception-check](.opencode/skills/misconception-check/SKILL.md) | Pengajaran & asesmen | Mengantisipasi miskonsepsi untuk membantu dosen merancang intervensi pengajaran. |
| [module-writing](.opencode/skills/module-writing/SKILL.md) | Buku ajar | Mengembangkan modul mandiri dengan tujuan, penjelasan, aktivitas, latihan, dan refleksi. |
| [novelty-claim-review](.opencode/skills/novelty-claim-review/SKILL.md) | Riset & proposal | Menguji agar klaim kebaruan proposal tidak melampaui cakupan bukti literatur. |
| [numerical-modeling](.opencode/skills/numerical-modeling/SKILL.md) | Analisis data | Membantu komputasi numerik dengan metode, error, konvergensi, stabilitas, dan benchmark yang dinyatakan. |
| [pedagogical-review](.opencode/skills/pedagogical-review/SKILL.md) | Pengajaran & asesmen | Meninjau keselarasan tujuan, urutan materi, beban kognitif, dan kesesuaian audiens. |
| [proposal-architecture](.opencode/skills/proposal-architecture/SKILL.md) | Riset & proposal | Menyusun kerangka proposal generik sambil membedakannya dari format institusi atau pendanaan tertentu. |
| [proposal-review](.opencode/skills/proposal-review/SKILL.md) | Riset & proposal | Meninjau koherensi, signifikansi, kelayakan, metode, kebaruan, bukti, timeline, dan risiko proposal. |
| [question-bank](.opencode/skills/question-bank/SKILL.md) | Pengajaran & asesmen | Membuat dan memelihara bank soal terstruktur tanpa memerlukan database. |
| [question-design](.opencode/skills/question-design/SKILL.md) | Pengajaran & asesmen | Menyusun butir asesmen yang selaras dengan tujuan, jelas, dan dapat dijawab. |
| [recommendation-design](.opencode/skills/recommendation-design/SKILL.md) | Bukti & review | Menyusun rekomendasi laporan yang dapat ditindaklanjuti, proporsional, dan terkait evidence. |
| [reference-management](.opencode/skills/reference-management/SKILL.md) | Bukti & review | Mengaudit konsistensi sitasi, daftar pustaka, dan provenance tanpa membuat referensi. |
| [research-framing](.opencode/skills/research-framing/SKILL.md) | Riset & proposal | Mengubah minat riset menjadi masalah, fenomena, konteks, dan fokus yang dapat diteliti tanpa mengklaim novelty. |
| [research-gap-analysis](.opencode/skills/research-gap-analysis/SKILL.md) | Riset & proposal | Menguji kandidat gap berdasarkan peta literatur, bukti pendukung/tandingan, cakupan pencarian, dan relevansi. |
| [research-question-design](.opencode/skills/research-question-design/SKILL.md) | Riset & proposal | Merancang dan meninjau pertanyaan riset agar fokus, dapat dijawab, dan sesuai bukti yang mungkin diperoleh. |
| [result-interpretation](.opencode/skills/result-interpretation/SKILL.md) | Analisis data | Memisahkan observasi, hasil statistik/model, interpretasi, dan kesimpulan ilmiah. |
| [results-to-findings](.opencode/skills/results-to-findings/SKILL.md) | Bukti & review | Memisahkan hasil mentah, temuan, interpretasi, dan rekomendasi dalam laporan. |
| [revision](.opencode/skills/revision/SKILL.md) | Penulisan | Mengubah komentar reviewer atau daftar isu menjadi rencana dan revisi yang dapat dilacak. |
| [rubric-design](.opencode/skills/rubric-design/SKILL.md) | Pengajaran & asesmen | Membuat draft rubrik sederhana dengan kriteria dan deskriptor yang dapat diamati. |
| [scientific-argumentation](.opencode/skills/scientific-argumentation/SKILL.md) | Penulisan | Memperjelas argumen ilmiah dan hubungan antara alasan, evidence, warrant, dan batas klaim. |
| [scientific-plotting](.opencode/skills/scientific-plotting/SKILL.md) | Analisis data | Merancang grafik ilmiah berdasarkan pertanyaan, data, satuan, ketidakpastian, dan keterlacakan. |
| [scientific-python](.opencode/skills/scientific-python/SKILL.md) | Analisis data | Membuat script komputasi saintifik yang dapat dijalankan ulang tanpa mengubah data mentah. |
| [scientific-review](.opencode/skills/scientific-review/SKILL.md) | Bukti & review | Mengkritisi naskah atau membandingkan beberapa paper, melacak bukti, dan merumuskan gap terbatas pada korpus. |
| [scientific-validation](.opencode/skills/scientific-validation/SKILL.md) | Bukti & review | Mengaudit konsistensi klaim, persamaan, satuan, kondisi batas, evidence, dan kesimpulan tanpa sertifikasi mutlak. |
| [section-structure](.opencode/skills/section-structure/SKILL.md) | Penulisan | Merancang urutan dan fungsi bagian tulisan akademik sesuai genre serta tujuan. |
| [slide-architecture](.opencode/skills/slide-architecture/SKILL.md) | Dokumen & presentasi | Merancang alur dan peta slide presentasi akademik sebelum deck dibuat. |
| [solution-check](.opencode/skills/solution-check/SKILL.md) | Pengajaran & asesmen | Memeriksa kunci/pembahasan, satuan, ambiguitas, dan kemungkinan jawaban alternatif. |
| [statistical-analysis](.opencode/skills/statistical-analysis/SKILL.md) | Analisis data | Memilih analisis statistik berdasarkan pertanyaan, desain, tipe variabel, dan asumsi. |
| [textbook-chapter-writing](.opencode/skills/textbook-chapter-writing/SKILL.md) | Buku ajar | Menulis draft bab buku atau diktat dengan alur konsep, rigor, dan konsistensi. |
| [textbook-scientific-writing](.opencode/skills/textbook-scientific-writing/SKILL.md) | Buku ajar | Menulis atau menyunting penjelasan ilmiah buku ajar secara akurat, bertahap, dan mudah dipelajari. |
| [timeline-design](.opencode/skills/timeline-design/SKILL.md) | Proposal & perencanaan | Menyusun timeline berdasarkan ketergantungan kegiatan, durasi, milestone, dan buffer. |
| [worked-example](.opencode/skills/worked-example/SKILL.md) | Pengajaran & asesmen | Menyusun contoh terpandu yang menjelaskan alasan dan langkah, bukan hanya jawaban akhir. |
| [work-package-design](.opencode/skills/work-package-design/SKILL.md) | Proposal & perencanaan | Mengubah objective proposal menjadi paket kerja dengan dependencies, output, milestone, dan risiko. |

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

Untuk permintaan struktur presentasi, `/teach` menggunakan alur slide tersendiri. Lihat contoh ringkas di `examples/teaching/slides-interferensi/`. Permintaan bank soal dapat memakai `/assess`; contoh publiknya ada di `examples/assessment/question-bank-interferensi/`. Untuk dokumen akademik siap cetak, `/export` menyiapkan source LaTeX dan mengompilasi PDF dari `.tex`; lihat `examples/export/` dan tutorial ekspor.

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

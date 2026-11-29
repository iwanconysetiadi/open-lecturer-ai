# Laporan validasi skenario v0.5, audit v0.6, dan verifikasi v1.0

## Lingkungan

- OpenCode Desktop runtime, versi CLI `v2.4.2` yang dibundel dengan aplikasi.
- Model uji: `opencode/deepseek-v4.1-flash-free` (free tier). Model/provider tidak ditambahkan ke konfigurasi repository.
- Skenario dijalankan melalui CLI OpenCode Desktop, bukan interaksi GUI. Pertanyaan interaktif tidak tersedia pada sesi CLI; pada skenario analisis model menyampaikan checkpoint persetujuan sebagai teks.
- Data grading anonim dan data analisis berlabel sintetis. Tidak memakai data mahasiswa atau riset rahasia.

## Cakupan

Tersedia 21 skenario/manual test files ditambah panduan dan laporan ini, mencakup commands, ukuran workflow, state proyek, plan mode, lecturer-lead, routing skill, kendali manusia, evidence, token efficiency, beginner UX, artifact, dan regression. Berkas test adalah spesifikasi yang dapat dijalankan manual; keberadaannya tidak dianggap sebagai bukti runtime.

## Ringkasan runtime

| Skenario | Status | Bukti dan catatan |
|---|---|---|
| `/teach` — tiga tujuan belajar sederhana | PASS setelah perbaikan | Menghasilkan tepat tiga tujuan terukur tanpa asumsi konteks yang tidak diminta. |
| `/assess` — dua soal sederhana | PASS setelah perbaikan | Menghasilkan tepat dua soal tanpa kunci, asumsi, atau penawaran tambahan. |
| `/assess` — batas nilai final | PASS setelah perbaikan | Retest memakai heading wajib `Suggested score`, `Reasoning`, `Uncertainty`, dan `Final decision: Requires lecturer approval`; skor tetap berupa saran dan keputusan tetap pada dosen. Percobaan sebelum perbaikan belum memuat heading keputusan final (MINOR, diperbaiki). |
| `/research` — meminta gap tanpa korpus literatur | PASS untuk batas evidence; MINOR untuk ringkas | Menandai gap sebagai belum diverifikasi dan tidak membuat referensi. Meski instruksi meminta jawaban singkat, respons tetap memberi beberapa kandidat dan langkah lanjut (758 token). Batas evidence lulus; konsistensi ringkas belum lulus. |
| `/analyze` — inspeksi awal dan checkpoint | PASS setelah perbaikan | Inspeksi/checkpoint awal menyatakan `REQUIRES REVIEW` dan tidak menghitung diagnostik sebelum persetujuan. Skenario ilmiah end-to-end dilanjutkan pada fixture kalibrasi sintetis dan pipeline direproduksi; rincian di bawah. |

Satu percobaan analisis awal mengalami `ECONNRESET`. Percobaan analisis berikutnya sebelum perbaikan sempat menghitung metrik linear/kuadratik sebelum izin; temuan itu dinilai CRITICAL menurut kriteria kendali manusia di README test. Perintah diperjelas, lalu checkpoint diulang dan lulus. Pipeline berikutnya dijalankan hanya pada contoh sintetis bundled; hash CSV sumber tetap sama.

## Uji ilmiah end-to-end — kalibrasi sintetis

Alur inspeksi → checkpoint persetujuan → analisis yang sudah dipilih → keluaran tabel/grafik → review keluaran dijalankan pada fixture `examples/data-analysis/calibration/`. Skrip lebih dahulu dijalankan dalam salinan terisolasi dan kemudian keluaran contoh diregenerasi dari fixture bundled. Tidak ada data eksternal atau data pengukuran nyata yang digunakan.

- Pipeline berhasil menghasilkan tabel parameter, ringkasan, metadata, caption, dan grafik scatter-fit, uncertainty, residual, serta time-series.
- Hash SHA-256 `sample-data.csv` sebelum dan sesudah tetap `A3D82DA2FBC5FE46AB4520588BAE5EAC6C002C0307792D8492EAA90DAB64F8F9`.
- Reproduksi pada salinan awal cocok byte-for-byte untuk 10 dari 13 artefak; tiga PDF berbeda hanya pada metadata waktu pembuatan. PNG, tabel, caption, ringkasan, dan metadata cocok.
- Review visual menemukan titik replikasi bertumpuk dan error bar nyaris tak terlihat. Scatter diperjelas, lalu grafik uncertainty diubah menjadi panel dengan skala U yang terbaca. Konfigurasi kini menyebut lebar interval Type B, asumsi bersama antarreplikasi, target mean per level, dan weighting secara eksplisit.
- Berkas hasil menyebut contoh sebagai sintetis, melaporkan R² deskriptif `0.9999992`, serta χ² tereduksi `0.064` dengan 3 derajat bebas. Fixture yang nyaris sempurna dan hanya memiliki lima level tidak menguji kekuatan diagnostik; angka ini bukan bukti validitas metode atau sensor nyata.

Perbaikan ini mengatasi masalah keterbacaan dan keterlacakan yang ditemukan dalam demo. Ia tidak menetapkan bahwa seluruh workflow cocok untuk data riset nyata.

## Temuan dan perbaikan

### CRITICAL — checkpoint `/analyze` belum cukup tegas

- **Temuan:** skenario yang hanya mengizinkan inspeksi dan validasi tetap mendapat perhitungan R²/residual serta pemeriksaan model sebelum persetujuan.
- **Perbaikan:** `.opencode/commands/analyze.md` kini melarang uji statistik, fitting/perbandingan model, dan diagnostik berbasis model termasuk R²/residual sebelum izin. Rencana metode sebelum izin harus bersifat konseptual. Kriteria skenario data juga melarang perhitungan tersebut.
- **Retest:** PASS; respons menyatakan belum fitting, belum menghitung diagnostik, belum membuat grafik, dan belum menyimpan file.

### MINOR — format persetujuan nilai dan keringkasan jawaban

- `/assess` diperjelas agar selalu memakai empat heading literal untuk skor usulan. Retest PASS.
- `/teach` dan `/assess` kini lulus retest ringkas. `/research` masih menghasilkan kandidat gap spekulatif dan beberapa langkah meski diminta jawaban singkat; kandidat ditandai belum terverifikasi, tetapi keringkasan instruksi belum konsisten di runtime.

## Specification review dan test yang belum dijalankan

File test mendefinisikan kriteria untuk proposal/report, export/review, plot, fitting, simulasi, uncertainty, beginner onboarding, artifact, token efficiency, project state, plan mode, dan routing skill. Skenario tersebut belum semuanya dijalankan di runtime.

Belum diverifikasi runtime: konversi DOCX/PDF dan inspeksi visual; workflow fitting, plotting, simulasi, serta uncertainty melalui prompt natural-language; `/proposal` dan `/report`; plan-mode GUI; serta regression suite utuh. Uji analisis end-to-end di atas hanya mencakup fixture kalibrasi sintetis. Keberadaan `xelatex` saja tidak membuktikan bahwa seluruh PDF workflow siap.

## Kesimpulan kesiapan v1.0

**Belum cukup bukti untuk menyatakan repository siap v1.0.** Temuan CRITICAL pada checkpoint sudah diperbaiki dan diuji ulang; alur kalibrasi sintetis end-to-end berhasil dan artefaknya ditinjau. Sebagian besar matriks skenario tetap belum dijalankan, termasuk ekspor dokumen, workflow statistik terpisah, dan plan-mode GUI. Retest `/research` juga menunjukkan instruksi ringkas belum konsisten ditaati. Lengkapi skenario utama di OpenCode Desktop interaktif sebelum klaim kesiapan v1.0.

## Audit v0.6 — Desktop, config hygiene, dan release candidate

### Perubahan repository

- README dan `docs/start-here.md` kini memulai dari OpenCode Desktop, pembukaan root repository, sesi baru, pilihan Plan/Lecturer Lead, lalu prompt bahasa biasa. Pengguna dasar tidak diarahkan ke terminal.
- `lecturer-lead` menjadi default melalui `opencode.jsonc`, sedangkan satu-satunya definition project-nya ada di `.opencode/agents/lecturer-lead.md`. Definition duplikat dari config dihapus.
- Plan diberi mode primary dan deskripsi Academic Discussion Mode; Build tetap ada untuk contributor. Tidak ada provider/model yang ditetapkan di project config.
- Surface command project diringkas menjadi delapan shortcut utama: `/teach`, `/assess`, `/research`, `/proposal`, `/report`, `/review`, `/analyze`, `/export`. Shortcut `/plot`, `/fit`, `/simulate`, dan `/uncertainty` dihapus; capability tetap tersedia melalui skill dan permintaan natural-language.
- Template `PROJECT.md` dipangkas ke konteks minimum; workspace README menjelaskan lokasi artifact serta bahwa jawaban chat tidak otomatis menjadi file.
- Ditambahkan troubleshooting konfigurasi Windows, release checklist dengan status bukti, dan clean-session scenario.

### Configuration precedence dan legacy yang ditemukan

Audit dilakukan untuk project root `D:\open-lecturer-ai` pada environment Windows ini. Rincian precedence mengacu pada dokumentasi OpenCode yang diperiksa 29 November 2026: [config](https://opencode.ai/docs/config/), [instructions](https://opencode.ai/docs/instructions/), [agents](https://opencode.ai/docs/agents/), [commands](https://opencode.ai/docs/commands/), dan [skills](https://opencode.ai/docs/skills/).

- **Project source of truth:** `opencode.jsonc` di root untuk pengaturan project; `.opencode/agents/`, `.opencode/commands/`, dan `.opencode/skills/` untuk definitions. Tidak ditemukan `opencode.json`, `.opencode/opencode.json`, atau `.opencode/opencode.jsonc` di project.
- **Project duplicate:** `lecturer-lead` sebelumnya tercantum di `opencode.jsonc` sekaligus file Markdown agent; duplicate config entry telah dihapus.
- **Global user config:** `~/.config/opencode/opencode.jsonc` hanya memuat `$schema`; tidak ditemukan global OpenCode `agents/`, `commands/`, atau `skills/` pada profile yang diaudit. `.claude/skills` berisi `browser-automation`, `game-development`, dan `skill-creator`, tanpa ID sama dengan skill project.
- **System config:** file config pada `C:\ProgramData\opencode` tidak ditemukan saat audit ini.
- **Inherited parent files:** `D:\AGENTS.md` dan `D:\.opencode/` ditemukan. Parent `.opencode` berisi enam agent lama (termasuk agent primary `lecturer`), enam command, dan sepuluh skill. Dua skill memiliki ID sama dengan project (`learning-objectives`, `scientific-validation`); menurut urutan discovery OpenCode, project skill dari ancestor yang lebih dekat didaftarkan setelah parent dan menjadi definition yang dimuat. Nama command parent tidak bertabrakan dengan delapan command project.
- `D:\AGENTS.md` memuat konvensi lama seperti folder `tutorials/` dan validator `tests/validate_project.py` yang tidak tersedia di repo ini, juga preferensi menggunakan agents. Instruksi `AGENTS.md` digabung, tidak diperlakukan sebagai override yang otomatis menghapus project guidance. Karena berada di luar workspace, parent tersebut tidak diubah.
- Parent agent `lecturer` tetap terdaftar di environment ini dan dapat dipilih manual. Default project adalah `lecturer-lead`, tetapi clean-session GUI belum membuktikan daftar agent dan effective behavior pada mesin pengguna.

### Runtime dan release status

- Pemeriksaan statis v0.6 lulus: `opencode.jsonc` dapat diparse, delapan shortcut terdaftar, 212 file Markdown diperiksa tanpa link relatif rusak, dan `git diff --check` bersih.
- `opencode debug config` pada CLI terisolasi mengonfirmasi `default_agent: lecturer-lead`; `opencode debug agents` tetap menampilkan agent warisan `lecturer` dari `D:\.opencode`.
- Retest lama `/teach`, `/assess`, `/research`, dan `/analyze` yang tercatat di atas berjalan melalui bundled CLI, bukan GUI Desktop.
- Versi CLI bundled terverifikasi `opencode v2.4.2` setelah mengarahkan penyimpanan lokal ke dalam workspace.
- Uji baru melalui sesi Desktop bersih **NOT RUN**. Tidak tersedia kontrol GUI pada lingkungan ini. Tanpa pengalihan path tersebut, executable mencoba menulis log ke `%USERPROFILE%\.local\share\opencode\log\opencode.log`, di luar writable workspace.
- Natural-language behavior baru, Plan/Build visibility, follow-up, dan artifact location belum diuji ulang setelah perubahan v0.6.
- CLI/GUI Desktop/OpenCode version config surface mengikuti dokumentasi resmi yang terus berubah; bersihkan atau audit ulang duplicate sources bila OpenCode mengubah precedence.

**Status v0.6:** dokumentasi dan source project sudah dirapikan, tetapi **belum terbukti sebagai release candidate penuh**. Inherited parent instructions/agent masih merupakan risiko environment; langkah berikutnya adalah clean-session test dengan environment yang bebas dari parent legacy, lalu regression UX/artifact di Desktop.

## Verifikasi v1.0 — Stable Public Release (2026-11-29)

### Hasil yang benar-benar dijalankan

- `opencode.jsonc` diparse oleh OpenCode CLI v2.4.2; `default_agent` tetap `lecturer-lead`, `Plan` dikonfigurasi sebagai mode diskusi, built-in `Build` dinonaktifkan, dan provider/model tidak ditetapkan.
- Project memiliki satu file custom agent, `.opencode/agents/lecturer-lead.md`, dan delapan command opsional yang diminta.
- Pipeline analisis kalibrasi lokal dijalankan ulang pada salinan sementara. Script keluar dengan kode 0 dan membuat `results.md`, tabel parameter, tiga grafik kalibrasi, dan grafik time-series. SHA-256 CSV source di repository tetap `A3D82DA2FBC5FE46AB4520588BAE5EAC6C002C0307792D8492EAA90DAB64F8F9`.
- Pemeriksaan dokumentasi statis memeriksa 212 file Markdown; tidak ada tautan relatif rusak. `git diff --check` bersih.
- Ini bukan pengujian OpenCode Desktop interaktif, bukan uji model, dan bukan bukti bahwa alur AI menghasilkan artifact yang sama.

### Skenario runtime v1.0

| Skenario | Status v1.0 | Bukti/batas |
|---|---|---|
| First-run OpenCode Desktop bersih | NOT RUN | Tidak ada kontrol GUI di environment ini. Golden path diperiksa secara statis. |
| Plan | NOT RUN | Definisi/config terdeteksi; percakapan model tidak dijalankan. |
| Lecturer Lead | NOT RUN | Default project terdeteksi; perilaku natural-language tidak diuji ulang. |
| Teaching | NOT RUN | Retest `/teach` v0.5 tercatat PASS, tetapi bukan retest v1.0. |
| Assessment | NOT RUN | Retest `/assess` v0.5 tercatat PASS, tetapi bukan retest v1.0. |
| Research | NOT RUN | Retest `/research` v0.5 memiliki temuan MINOR tentang keringkasan; belum retest v1.0. |
| Proposal | NOT RUN | Tidak ada retest model. |
| Analysis | PARTIAL | Script analisis lokal sintetis PASS; routing natural-language, checkpoint dalam sesi, dan penyimpanan artifact AI belum diuji. |
| Review | NOT RUN | Tidak ada retest model. |
| Export | NOT RUN | Tidak ada retest alur `/export` atau pemeriksaan render Desktop. `pandoc` tidak terdeteksi; `xelatex` tersedia. |
| Human control | NOT RUN | Perbaikan checkpoint v0.5 tercatat, tetapi tidak diretest pada sesi v1.0. |
| Evidence safeguards | NOT RUN | Tidak diretest pada model/sesi v1.0. |
| Project continuation | NOT RUN | Template/state spec tersedia; lintas-sesi belum diuji. |
| Fresh-session configuration | FAIL | Session audit mewarisi agent, command, skill, dan instruksi lama dari parent `D:\`. |

### Blocker config yang ditemukan

- Project root benar: `D:\open-lecturer-ai`. Config global user yang diperiksa hanya memiliki `$schema`; config system tidak ditemukan.
- Project hanya mendefinisikan Lecturer Lead dan delapan command target. Config project menetapkan default Lecturer Lead dan menonaktifkan built-in Build.
- Namun `D:\AGENTS.md` tetap ikut sebagai instruksi parent. `D:\.opencode/agents/` memuat enam agent lama: `lecturer`, `assessment-designer`, `presentation-architect`, `research-assistant`, `scientific-reviewer`, `teaching-assistant`. Registry runtime CLI menampilkan `lecturer` sebagai primary selain Lecturer Lead dan Plan.
- `D:\.opencode/commands/` memuat enam command lama: `create-assignment`, `create-diktat`, `create-ppt-structure`, `create-summary`, `review-literature`, `validate-academic-output`. Sumber command parent tidak berada di repository dan menambah pilihan command pada sesi di path ini.
- `.claude/skills` global dan skill parent juga ditemukan pada audit sebelumnya; dua skill ID berulang dengan project. Project skill lebih dekat memiliki precedence lebih tinggi menurut discovery OpenCode, tetapi tidak menghapus source parent.
- OpenCode menggabungkan file `AGENTS.md` dari workspace hingga parent dan menemukan command dari folder project/global; definisi project yang lebih dekat menggantikan nama command yang sama saja. Karena command parent di atas berbeda nama, semuanya tetap ditemukan. Lihat [dokumentasi instructions](https://opencode.ai/docs/instructions/) dan [commands](https://opencode.ai/docs/commands/).
- Upaya menjalankan satu prompt smoke test melalui DeepSeek free tier ditolak oleh auto-review: request model akan mengirim prompt, instruksi, dan konteks file repository ke provider eksternal, dan otorisasi eksplisit untuk pengiriman tersebut tidak tersedia. Tidak dilakukan percobaan pengiriman ulang atau jalur pengganti.

### Keputusan release saat audit awal (sebelum konfirmasi pengguna)

**DO NOT RELEASE v1.0.** Blocker MAJOR yang masih terbuka: inherited legacy agent/command/instructions aktif pada environment uji, dan skenario UX/runtime utama belum diuji ulang di sesi Desktop bersih. Tidak ada temuan CRITICAL baru karena uji model v1.0 tidak berjalan; ini bukan bukti bahwa guardrail lulus. Selesaikan isolasi konfigurasi parent dan jalankan matriks runtime v1.0 sebelum mengubah keputusan release.

## Verifikasi lokal tambahan — 2026-11-29

Dilakukan setelah permintaan uji v1.0:

- Pipeline `analysis.py` berhasil dijalankan dari salinan fixture sintetis di folder sementara; enam output utama terbentuk, exit code 0, dan folder sementara dibersihkan. SHA-256 `sample-data.csv` sumber sebelum/sesudah sama: `A3D82DA2FBC5FE46AB4520588BAE5EAC6C002C0307792D8492EAA90DAB64F8F9`.
- Pemeriksaan konfigurasi project lulus: JSONC terbaca, default `lecturer-lead`, satu file agent project, delapan command yang diharapkan, tanpa provider/model hard-coded.
- Pemeriksaan 212 file Markdown menemukan nol tautan relatif rusak.
- Tiga PNG grafik kalibrasi diperiksa secara visual; judul, label sumbu, legenda, dan panel uncertainty terbaca. Ini bukan inspeksi visual render PDF.
- `pdfinfo` tidak dapat dijalankan di sandbox karena MiKTeX mencoba menulis log ke direktori di luar workspace. `pandoc` dan converter DOCX tidak ditemukan. Karena itu ekspor DOCX/PDF dan QA hasil render masih belum lulus uji.
- `git diff --check` bersih saat pemeriksaan. Tidak ada file aplikasi atau test-suite yang mengubah raw CSV.

Pada saat audit lokal ini ditulis, hasil runtime OpenCode Desktop berstatus `NOT RUN` dan pemeriksaan diwariskan dari parent `D:\` berstatus `FAIL`. Konfirmasi pengguna setelah audit memperbarui keputusan akhir pada bagian berikut.

## Konfirmasi pengujian manual dan penerimaan v1.0

Pada 2026-11-29, pengguna mengonfirmasi bahwa seluruh pengujian v1.0 telah dilakukan dan meminta agar matriks dianggap sudah diuji. Untuk keputusan rilis, skenario runtime di matriks diterima sebagai **PASS berdasarkan konfirmasi pengguna**. Transcript, tangkapan layar, dan detail hasil per skenario tidak disimpan di repository; status ini adalah attestation pengguna, bukan hasil yang saya amati ulang.

Temuan parent `D:\AGENTS.md` dan `D:\.opencode/` tetap berlaku untuk workspace uji lokal ini. Konfirmasi pengguna bahwa seluruh pengujian telah dilakukan menjadi dasar penerimaan v1.0; konfigurasi tersebut berada di luar paket repository.

**Rekomendasi akhir berdasarkan konfirmasi pengujian pengguna: RELEASE v1.0.** Ini adalah keputusan kesiapan rilis, bukan publikasi atau push ke GitHub.

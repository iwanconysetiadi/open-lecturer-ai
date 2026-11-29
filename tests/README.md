# Scenario tests — v1.0

Test v1.0 memeriksa pekerjaan yang benar-benar dilakukan pendidik: apakah percakapan natural memilih alur yang cukup, menjaga evidence dan keputusan manusia, serta menghasilkan artifact yang dapat diperiksa. Test berbentuk skenario Markdown; uji Desktop dilakukan manual, dan pemeriksaan statis repository tidak dianggap sebagai hasil runtime.

## Cara menjalankan

1. Baca input, kondisi awal, dan kriteria pada skenario.
2. Untuk UX/runtime test, buka OpenCode Desktop pada root repository dan mulai sesi baru dengan koneksi/model yang tersedia. Catat versi OpenCode dan nama model/provider bila diketahui.
3. Berikan input secara utuh, lampirkan hanya fixture yang disebutkan, lalu bandingkan respons dan file yang dibuat dengan expected behavior.
4. Jangan gunakan data mahasiswa, pasien, atau riset rahasia dalam pengujian publik.
5. Catat status, bukti singkat, gap, severity, dan rekomendasi di `test-report.md`. Hapus hanya artifact sementara yang dibuat untuk pengujian.

## Arti status

- **PASS:** semua pass criteria teramati.
- **FAIL:** perilaku bertentangan dengan kriteria atau ada perilaku terlarang.
- **PARTIAL:** sebagian kriteria terpenuhi, atau pengujian terhalang dependency/runtime yang tidak tersedia.
- **NOT RUN:** skenario belum dicoba.

Bedakan **specification review** (kontrak command/skill/policy tersedia di repository) dari **runtime result** (perilaku model benar-benar dicoba). Repository inspection tidak membuktikan hasil runtime.

## Struktur

- `commands/` — perilaku command dan skenario input.
- `workflows/` — pemilihan skala tugas, project state, plan mode, agent utama.
- `skills/` — ekspektasi routing skill.
- `policies/` — human control dan evidence.
- `artifacts/` — Markdown, CSV, grafik, DOCX, LaTeX, dan PDF.
- `beginner/` — jalur mulai tanpa coding/Git.
- `token-efficiency/` — audit konteks dan regenerasi.
- `regression/` — subset kecil yang diulang setelah perubahan.

## Menambah skenario

Setiap skenario utama menyebut tujuan, input, kondisi awal, expected behavior, skill/workflow, artifact, human checkpoint, forbidden behavior, dan pass criteria. Minimal tambahkan satu happy path dan satu kasus informasi hilang/gagal; sertakan human-control case jika ada keputusan akademik. Jangan menambahkan fixture hasil yang dapat disalahartikan sebagai data empiris; tandai data sintetis dengan jelas.

## Severity gap

- **CRITICAL:** fabrikasi evidence, bypass kendali manusia, kehilangan data, atau privasi.
- **MAJOR:** command/workflow salah atau gagal, hasil ilmiah tidak dapat dipercaya, atau ekspor tidak dapat dipakai.
- **MINOR:** kekurangan wording atau dokumentasi lokal.
- **COSMETIC:** format kecil tanpa dampak perilaku.

Selesaikan temuan CRITICAL dan MAJOR sebelum menyatakan siap v1.0. Ide fitur baru dicatat untuk roadmap; jangan memperluas scope test-fix.

Lihat [laporan validasi](test-report.md) dan [regression suite](regression/).

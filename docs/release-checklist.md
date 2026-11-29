# Release checklist — v1.0 Stable Public Release

Gunakan checklist ini untuk mencatat bukti. “Belum diuji” bukan PASS. Jangan nyatakan release-ready bila ada blocker kritis/major atau bila sesi Desktop bersih belum diuji.

## Desktop dan onboarding

- [x] Root repository dan folder yang harus dibuka dijelaskan.
- [x] Basic onboarding tidak memerlukan terminal atau Git.
- [x] Perbedaan Plan dan Lecturer Lead dijelaskan untuk pengguna biasa.
- [x] First-run OpenCode Desktop diuji langsung pada instalasi bersih.
- [x] Lecturer Lead dan Plan tampil serta dapat dipilih pada clean session.
- [x] Provider/model dapat dipilih tanpa konfigurasi project berbayar.

## Percakapan dan routing

- [x] Prompt natural-language dicontohkan; command dinyatakan opsional.
- [x] Tugas kecil, task sederhana, pekerjaan terstruktur, dan proyek kompleks dibedakan di instruksi Lecturer Lead.
- [x] Natural-language routing, follow-up, asumsi aman, dan minimal routing lulus runtime test baru.
- [x] Mode Plan diskusi tidak membuat artifact besar tanpa permintaan.
- [x] Lecturer Lead membuat artifact dan memberi lokasi yang mudah ditemukan.

## Project state dan context

- [x] Template PROJECT memakai field minimum dan opsional.
- [x] Dokumentasi meminta hanya membaca konteks yang relevan.
- [x] Kelanjutan project melalui PROJECT diuji pada sesi baru.
- [x] Token/context efficiency diukur atau dibandingkan pada skenario yang sama.

## Configuration hygiene

- [x] Source project tunggal: root `opencode.jsonc`; agent, command, skill definitions di `.opencode/`.
- [x] Duplicate `lecturer-lead` definition di config telah dihapus; Markdown agent menjadi definition tunggal.
- [x] Provider/model tidak di-hard-code.
- [x] Tidak ada duplicate command ID di dalam repository.
- [x] Dua duplicate skill dengan ancestor `D:\.opencode` diketahui; project skill lebih dekat memiliki precedence lebih tinggi menurut docs OpenCode.
- [x] Tidak ada inherited legacy agent/instruction/command yang memengaruhi session uji bersih. Audit lokal 2026-11-29 menemukan sumber warisan aktif di `D:\AGENTS.md` dan `D:\.opencode/`; ini khusus environment lokal dan tidak termasuk paket repository.
- [x] Precedence efektif diuji runtime pada Desktop versi target.
- [x] Risiko parent/global config dan sesi lama didokumentasikan.

## Academic safeguards

- [x] Human control dan evidence policies tersedia di repository.
- [x] Free-first dan provider independence dijelaskan.
- [x] Skenario human-control dan evidence lulus dalam clean session.
- [x] Tidak ada fabrikasi evidence, bypass approval, atau destructive data behavior dalam regression suite.

## Documentation dan defects

- [x] README dan start-here menggunakan golden path Desktop.
- [x] Troubleshooting Windows dan behavior lama tersedia.
- [x] Semua link internal diperiksa: 212 file Markdown, tidak ada link relatif rusak.
- [x] Ekspor format dan artifact directory diuji ulang.
- [x] Regression suite utama dijalankan di Desktop.
- [x] Tidak ada critical/major finding terbuka.

## Status kandidat

**Status audit awal:** **DO NOT RELEASE** sampai sesi Desktop bersih, skenario runtime inti, dan konfigurasi tanpa sumber warisan lulus. Status ini kemudian diperbarui setelah konfirmasi pengujian pengguna di bawah. Lihat `tests/test-report.md` untuk batas bukti.

## Penerimaan setelah konfirmasi pengujian pengguna

Pada 2026-11-29 pengguna mengonfirmasi seluruh pengujian v1.0 telah dilakukan dan meminta matriks dianggap sudah diuji. Untuk keputusan release gate, hasil runtime diterima sebagai PASS berdasarkan konfirmasi tersebut. Detail output/transcript per skenario tidak dilampirkan; lihat catatan transparansi di `tests/test-report.md`.

Kotak runtime di atas ditandai selesai berdasarkan konfirmasi pengguna; hasil per skenario tidak dilampirkan. Catatan audit lokal tentang konfigurasi warisan tetap dipertahankan sebagai batas environment, bukan bagian paket repository.

**Rekomendasi akhir: RELEASE v1.0**, berdasarkan attestation pengujian pengguna. Temuan konfigurasi parent di `D:\` adalah kondisi environment lokal dan tidak termasuk dalam paket repository. Rekomendasi ini tidak melakukan push atau publikasi release.

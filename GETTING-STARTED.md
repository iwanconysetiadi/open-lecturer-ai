# Memulai

Repositori ini paling mudah dipelajari secara bertahap. Kerjakan sesuai urutan; setiap fase menunjuk ke berkas atau tutorial yang tepat untuk digunakan.

## Fase 1 - Instalasi
Pasang OpenCode Desktop untuk Windows, macOS, atau Linux.
- Panduan: [Memulai dengan OpenCode](tutorials/100-getting-started/README.md) (Langkah 1)
- Opsional untuk Fase 7: pasang distribusi TeX seperti TeX Live, MiKTeX, atau MacTeX.

## Fase 2 - Akun dan koneksi model
Model gratis berfungsi tanpa akun. Buat akun OpenCode Console hanya jika Anda menginginkan model berbayar atau ruang kerja tim.
- Panduan: [Memulai](tutorials/100-getting-started/README.md) (Langkah 2-3)
- Di aplikasi: jalankan `/connect`, lalu `/models`.

## Fase 3 - Menjalankan pertama kali
Buka repositori ini sebagai proyek, pastikan `AGENTS.md` termuat, dan selesaikan prompt pertama.
- Panduan: [Memulai](tutorials/100-getting-started/README.md) (Langkah 4-5)
- Contoh: [Sesi pertama](tutorials/100-getting-started/example-output.md)

## Fase 4 - Memahami repositori
Pelajari blok penyusunnya: Skill, Agent, Command, alur kerja, dan validasi.
- [README](README.md)
- [Peta proyek](PROJECT-MAP.md)
- [Mulai di sini](handbook/00-start-here.md)
- [Skill dan agent](handbook/01-skills-and-agents.md)
- [Human in the loop](handbook/02-human-in-the-loop.md)
- [Memilih penyedia model](handbook/03-models-and-providers.md)

## Fase 5 - Alur kerja pengajaran
Bangun materi pengajaran dengan capaian dan asesmen yang selaras.
- [Buat diktat](tutorials/101-create-diktat/README.md)
- [Ringkas materi](tutorials/102-summarize-material/README.md)
- [Buat tugas](tutorials/103-create-assignment/README.md)
- [Buat struktur PPT](tutorials/104-create-ppt-structure/README.md)
- [Buat RPS](tutorials/105-create-rps/README.md)
- [Buat kuis atau ujian](tutorials/106-create-quiz/README.md)
- [Buat panduan laboratorium](tutorials/107-create-lab-report/README.md)

## Fase 6 - Alur kerja riset
Tinjau literatur, rencanakan analisis yang reprodusibel, dan validasi keluaran.
- [Tinjau literatur](tutorials/201-review-literature/README.md)
- [Analisis data](tutorials/202-analyze-data/README.md)
- [Validasi keluaran akademik](tutorials/203-validate-academic-output/README.md)

## Fase 7 - Produksi PDF dengan LaTeX
Ubah konten menjadi PDF siap cetak yang reprodusibel.
- [Ekspor PDF dengan LaTeX](tutorials/301-export-latex-pdf/README.md)
- [Contoh artikel LaTeX](examples/latex/article/README.md)
- Command: `/create-latex-pdf`

## Fase 8 - Mutu dan reproduktibilitas
Pertahankan tinjauan dosen dan provenans dalam proses.
- [Aturan mutu akademik](docs/academic-quality.md)
- [Alur kerja yang reprodusibel](docs/reproducible-workflows.md)
- Command: `/validate-academic-output`

## Fase 9 - Sesuaikan dan berkontribusi
Sesuaikan Skill, tambahkan Command, dan validasi proyek.
- [Berkontribusi](CONTRIBUTING.md)
- [Instruksi agent](AGENTS.md)
- [Minta OpenCode menghasilkan Skill](tutorials/302-generate-skill/README.md)
- Command: `/create-skill`
- Jalankan `python tests/validate_project.py`
- Tambahkan Skill di bawah `.opencode/skills/<id>/SKILL.md`

## Daftar periksa kemajuan
- [ ] Fase 1: OpenCode Desktop terpasang.
- [ ] Fase 2: Penyedia terhubung dan model dipilih.
- [ ] Fase 3: Sesi pertama selesai.
- [ ] Fase 4: Skill, Agent, dan Command dipahami.
- [ ] Fase 5: Satu alur kerja pengajaran selesai.
- [ ] Fase 6: Satu alur kerja riset selesai.
- [ ] Fase 7: Satu PDF di-build dari LaTeX.
- [ ] Fase 8: Satu keluaran divalidasi dan ditinjau.
- [ ] Fase 9: Satu kustomisasi divalidasi dengan validator proyek.

## Fase opsional: tenggat waktu dan penilaian
Jika Anda memerlukan pengelolaan tenggat waktu, tambahkan kalender dan kebijakan tanggal jatuh tempo ke alur kerja tugas sebelum Fase 5. Ini adalah ekstensi yang disarankan, bukan fitur bawaan.

# Open Lecturer AI - Instruksi Proyek

## Misi
Bangun alur kerja AI yang terbuka, dapat diperiksa, dan reprodusibel untuk dosen. Optimalkan untuk pekerjaan akademik nyata: materi pengajaran, asesmen, bantuan riset, komputasi ilmiah, dan validasi.

## Aturan inti
- Jangan pernah mengarang sumber, sitasi, pengukuran, atau data mahasiswa.
- Jangan pernah mengarang capaian kurikulum institusi, kebijakan penilaian, atau klaim akreditasi.
- Pisahkan pernyataan yang berbasis sumber dari saran yang dihasilkan.
- Untuk pekerjaan ilmiah atau kuantitatif, nyatakan asumsi dan satuan.
- Utamakan Skill yang dapat digunakan kembali untuk tugas berulang dan Agent untuk orkestrasi.
- Pertahankan tinjauan dosen dalam proses sebelum materi dipublikasikan atau dinilai.
- Saat menghasilkan materi pengajaran, selaraskan capaian, konten, aktivitas, dan asesmen.
- Saat menghasilkan dukungan riset, pertahankan provenans dan tandai ketidakpastian.
- Jangan menganggap keluaran AI sebagai otoritatif hanya karena terdengar lancar.

## Konvensi repositori
- Letakkan kemampuan yang dapat digunakan kembali di `.opencode/skills/<id>/SKILL.md`.
- Letakkan agent spesialis di `.opencode/agents/`.
- Letakkan pintasan tugas di `.opencode/commands/`.
- Letakkan konten pembelajaran langkah demi langkah di `tutorials/`.
- Letakkan contoh yang sudah jadi di bawah `examples/`.
- Jalankan `python tests/validate_project.py` setelah mengubah Skill, Agent, Command, atau tutorial.

## Standar keluaran
Untuk hasil yang ditujukan bagi dosen, sertakan bila relevan:
1. tujuan dan audiens,
2. asumsi,
3. keluaran terstruktur,
4. daftar periksa validasi,
5. butir yang memerlukan pertimbangan profesional dosen.

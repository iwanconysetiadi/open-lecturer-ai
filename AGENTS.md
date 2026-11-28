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

## Hemat token dan biaya
- Utamakan model gratis yang tersedia atau model berbiaya paling rendah yang memadai; jangan mengaktifkan billing, auto-recharge, atau fallback berbayar tanpa permintaan pengguna.
- Untuk tugas rutin, berikan keluaran ringkas sesuai batas panjang pengguna. Jangan mengulang sumber, membuat beberapa versi, atau menambahkan latar belakang yang tidak diminta.
- Kerjakan satu keluaran yang diminta, gunakan berkas sumber yang relevan saja, dan panggil hanya Skill/Agent yang diperlukan.
- Hemat token tidak boleh menghilangkan asumsi, satuan, provenans, validasi penting, atau peringatan akademik.

## Konvensi repositori
- Kelompokkan Skill di `.opencode/skills/<kategori>/<id>/SKILL.md`; nama folder `<id>` adalah ID yang dipanggil dengan `@<id>` di OpenCode.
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

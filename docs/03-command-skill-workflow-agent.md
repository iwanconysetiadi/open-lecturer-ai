# 03 — Command, skill, workflow, agent

Bayangkan pekerjaan menyiapkan kuliah sebagai layanan di kantor:

| Bagian | Analogi | Contoh di starter |
| --- | --- | --- |
| Command | Permintaan kerja yang Anda berikan | `/teach Interferensi, S1, 100 menit` |
| Skill | Keahlian khusus untuk satu pekerjaan | `learning-objectives` membantu merumuskan tujuan |
| Workflow | Urutan langkah agar hasil lengkap dan terkontrol | tujuan → urutan konsep → outline → review |
| Agent | Peran yang memahami permintaan dan mengarahkan langkah | `lecturer-lead` memilih skill/workflow yang relevan |
| Human checkpoint | Persetujuan penanggung jawab | dosen menyetujui tujuan sebelum materi diperluas |
| Artifact | Dokumen hasil yang dapat diperiksa | `outline.md`, proposal, atau laporan |

Command tidak selalu berarti workflow rumit. Untuk tugas sederhana, jawab langsung. Skill digunakan saat keahlian sempit dapat dipakai ulang. Workflow membantu pekerjaan menengah/kompleks. Agent hanya berguna bila perlu mengarahkan beberapa langkah; starter cukup dengan satu agent.

Contoh: command `/teach` mengarahkan `lecturer-lead` menggunakan skill tujuan belajar, lalu menyusun outline. Dosen memeriksa dan menyetujui tujuan sebelum meminta artifact yang lebih besar. Semua komponen berupa file terbuka yang dapat dipelajari dan diubah.

Untuk membuat asesmen, `/assess` menghubungkan tujuan belajar ke blueprint, soal, solusi, dan rubrik yang relevan; permintaan bank soal memakai blueprint dan metadata sederhana. Dosen memeriksa paket sebelum digunakan; nilai akhir tetap keputusan dosen.

`/teach` juga dapat diarahkan ke arsitektur slide. Untuk dokumen akademik siap cetak, `/export` memakai source LaTeX dan mengompilasi PDF dari `.tex`; DOCX hanya dibuat jika diminta. Markdown sumber tetap dipertahankan bila tersedia, dan PDF diperiksa secara visual bila dapat dirender.

Untuk riset, proposal, laporan, dan review, command tetap memakai satu `lecturer-lead` yang memilih skill secara modular. Workflow panjang dimulai dari scope, menampilkan checkpoint manusia sebelum keputusan penting, dan menyimpan state/evidence di artifact.

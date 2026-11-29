# 02 — Chat biasa dan workflow agentic

Studi kasus: **“Buat materi kuliah interferensi.”**

| Chat biasa | Workflow di Open Lecturer AI |
| --- | --- |
| Meminta materi sekaligus dan menerima satu jawaban. | Mulai dari `/teach`, lalu tetapkan tujuan, urutan konsep, dan outline. |
| Asumsi jenjang, waktu, atau pengetahuan awal bisa tersembunyi. | Informasi yang kurang ditandai agar dosen mengisi atau mengoreksi. |
| Revisi dan keputusan mudah hilang dalam riwayat chat. | `PROJECT.md` dan artifact menyimpan state yang dapat diperiksa. |
| Sulit mengulang proses dengan struktur yang sama. | Command dan skill memberi urutan yang dapat diulang dan dimodifikasi. |

Workflow tidak menjamin jawaban benar. Ia membuat langkah, bukti, dan keputusan terlihat sehingga pendidik lebih mudah memeriksa serta mengarahkan hasil.

Contoh alur: topik dan batasan → tujuan belajar → konsep inti → outline 100 menit → contoh/aktivitas → review → persetujuan dosen → pengembangan materi. Checkpoint mencegah sistem mengembangkan materi panjang berdasarkan tujuan yang belum disepakati.

Hasil yang berguna bukan panjangnya percakapan, tetapi artifact seperti `learning-objectives.md` atau `lesson-outline.md` yang bisa diedit dan digunakan kembali.

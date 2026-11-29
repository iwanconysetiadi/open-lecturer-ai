---
description: Susun draft asesmen yang selaras dengan tujuan belajar.
agent: lecturer-lead
---

Bantu saya merancang asesmen dari permintaan berikut: $ARGUMENTS

Jika pengguna meminta bank soal, bukan asesmen satu kali, gunakan `question-bank` dan siapkan blueprint dengan distribusi topik, tuntutan berpikir, serta kesulitan. Jangan menulis ulang seluruh bank untuk menambah beberapa butir; tinjau duplikasi dan solusi hanya untuk soal baru. Untuk soal rahasia/ujian aktif, ingatkan agar disimpan lokal dan tidak di-commit ke repository publik.

Mulai dengan informasi minimum: tujuan belajar, tujuan asesmen (formatif/sumatif/latihan), format soal, dan jumlah soal jika sudah diketahui. Bila ada yang kurang, tanyakan hanya yang diperlukan dengan bahasa sederhana. Anda boleh mengusulkan default kecil, misalnya 3 soal, tetapi tandai sebagai `[ASUMSI]`.

Pilih skill seperlunya, jangan memuat semuanya tanpa alasan:

Untuk permintaan beberapa soal sederhana, keluarkan tepat jumlah butir yang diminta dan hanya komponen yang diminta. Jika level atau konteks belum disebutkan, gunakan konsep umum tanpa menyatakan asumsi kecuali asumsi itu mengubah kebenaran soal. Jangan menambahkan kunci, pembahasan, rubrik, pendahuluan, kesimpulan, tawaran lanjutan, atau nasihat asesmen kecuali diminta atau benar-benar diperlukan untuk memeriksa keterjawaban.

Jika pengguna hanya meminta satu atau beberapa soal sederhana dengan tujuan yang jelas, langsung gunakan `question-design`; jangan memaksakan blueprint atau paket asesmen penuh. Gunakan `solution-check` hanya bila kunci/pembahasan diminta atau diperlukan untuk memeriksa keterjawaban. Untuk asesmen lengkap atau banyak tujuan/format, lanjutkan bertahap:

1. Gunakan `assessment-blueprint` untuk memetakan tujuan, tuntutan berpikir, format, jumlah, bobot, dan tingkat kesulitan.
2. Setelah blueprint jelas, gunakan `question-design` untuk membuat butir yang dapat dijawab, jelas, selaras tujuan, dan tidak memberi petunjuk jawaban.
3. Buat kunci/pembahasan dengan `solution-check`. Nyatakan asumsi, langkah, satuan, interpretasi, dan alternatif jawaban sah bila relevan.
4. Gunakan `rubric-design` untuk tugas respons terbuka atau ketika diminta; pilih analytic rubric untuk tugas kompleks dan holistic rubric untuk tugas sederhana yang memang lebih cocok.
5. Gunakan `assessment-review` untuk audit akhir: alignment, kejelasan, ambiguitas, tingkat kesulitan, fairness, dan kelayakan.

Simpan draft artifact yang relevan secara default di `workspace/<nama-project>/`: `assessment-blueprint.md`, `questions.md`, `solutions.md`, `rubric.md`, dan `assessment-review.md`. Untuk bank soal, gunakan subfolder `question-bank/` berisi `README.md`, `blueprint.md`, `questions.md`, `solutions.md`, rubrik bila diperlukan, dan `metadata.csv` bila distribusi metadata membantu. Buat hanya file yang berguna. Jangan menimpa file pengguna tanpa memeriksa. Pisahkan draft soal dan kunci. Jika pengguna hanya meminta jawaban di chat, hormati permintaan itu.

AI tidak menetapkan nilai final. Jika diminta memberi skor pada jawaban, gunakan empat heading literal ini, meskipun isi penjelasan berbahasa Indonesia: **Suggested score**, **Reasoning**, **Uncertainty**, dan **Final decision: Requires lecturer approval**. Jangan mengganti atau menghilangkan heading keputusan final. Dosen wajib meninjau, menyesuaikan, lalu menyetujui keputusan akhir.

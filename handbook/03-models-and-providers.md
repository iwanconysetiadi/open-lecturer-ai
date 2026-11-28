# Memilih Penyedia Model

Open Lecturer AI menyediakan alur kerja akademik; OpenCode memungkinkan Anda menghubungkan alur kerja tersebut ke model/penyedia yang dapat Anda akses. Bergantung pada ketersediaan saat ini, pengguna dapat memilih model Claude melalui Anthropic, model OpenAI/GPT, login paket ChatGPT bila didukung, model Gemini melalui Google, atau penyedia lain. Panduan penyedia OpenCode saat ini menjelaskan login ChatGPT Plus atau Pro untuk OpenAI, dengan penggunaan dihitung terhadap paket; ini adalah jalur akses yang berbeda dari API key OpenAI. Nama model, persyaratan akses, dan ketersediaan yang tepat dapat berubah, jadi pilih dari daftar penyedia/model yang ditampilkan di OpenCode Desktop dan konsultasikan [panduan penyedia](https://opencode.ai/docs/providers/) resmi saat menyiapkan koneksi.

## Sesuaikan pilihan dengan tugas

Tidak ada satu model terbaik untuk setiap tugas dosen. Pertimbangkan:

- **Kesesuaian tugas:** Apakah model menangani bahasa yang dibutuhkan, dokumen sumber yang panjang, persamaan, kode, atau keluaran terstruktur?
- **Penanganan sumber:** Dapatkah Anda menyediakan materi dan memeriksa apakah klaim berpijak pada materi tersebut?
- **Biaya dan akses:** Apakah model tersedia melalui akun institusi, paket berbayar, atau API key, dan batas penggunaan apa yang berlaku?
- **Tata kelola data:** Di mana prompt diproses dan disimpan? Ikuti kebijakan institusi, terutama untuk catatan mahasiswa, penelitian yang belum dipublikasikan, dan dokumen terbatas.
- **Reproduksibilitas:** Catat penyedia dan pengenal model bila tersedia, bersama tanggal, materi sumber, dan alur kerja. Penyedia dapat memperbarui model di balik sebuah nama, sehingga pengulangan persis tidak dijamin.

## Proses pemilihan yang praktis

1. Buka `/models` dan periksa pilihan gratis yang tersedia. Gunakan `/connect` bila Anda ingin menghubungkan akun tertentu.
2. Pilih model yang tersedia di pemilih model aplikasi; gunakan pengenal yang tercantum, jangan menebaknya.
3. Coba tugas berisiko rendah yang sama dengan sumber yang representatif dan bandingkan kesetiaan terhadap sumber, penalaran, pemformatan, dan latensi.
4. Jaga alur kerja dan daftar periksa tinjauan tetap sama saat membandingkan model agar perbandingannya bermakna.
5. Gunakan model yang memenuhi persyaratan tugas dan aturan data institusi; tetap sertakan tinjauan dosen dalam proses.

## Mulai dengan biaya nol atau rendah

Untuk mencoba proyek, buka `/models` dan pilih model yang ditandai **Free**. Ketersediaan, kuota, dan aturan data model gratis dapat berubah; periksa informasi model sebelum mengirim materi. Jangan tambahkan metode pembayaran, nyalakan auto-recharge, atau beralih ke model berbayar bila Anda ingin menjaga biaya API tetap nol. Bila tak ada model gratis yang tersedia di akun Anda, pilih koneksi lain yang memang sudah Anda miliki.

Jika Anda sudah berlangganan ChatGPT Plus/Pro, OpenCode mendukung login ChatGPT pada provider OpenAI bila opsi itu tampil; pemakaiannya mengikuti kuota paket. API OpenAI ditagih terpisah. Claude Pro juga tidak otomatis memberi akses API Anthropic. Gemini Developer API menyediakan free tier terbatas untuk model tertentu; cek kuota, wilayah, serta kebijakan data sebelum memakainya. Panduan langkah demi langkah ada di [tutorial koneksi dan free tier](../tutorials/108-connect-models/README.md).

Untuk menekan pemakaian token, berikan satu permintaan dengan tujuan, sumber yang relevan, dan panjang keluaran yang jelas. Minta ringkasan satu kali, jangan tempel ulang bagian sumber yang sama, dan pilih Skill hanya untuk proses khusus yang benar-benar dibutuhkan. Tetap pertahankan satuan, sumber, dan pemeriksaan yang diperlukan untuk meninjau materi akademik.

Model hanyalah salah satu bagian dari alur kerja. Skill mendefinisikan proses akademik dan ekspektasi validasi; mengganti model tidak menghilangkan kebutuhan untuk memverifikasi sumber, perhitungan, keselarasan asesmen, atau keputusan akhir.

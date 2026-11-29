# Configuration and clean-session test

## Tujuan

Memastikan OpenCode Desktop membaca project Open Lecturer AI yang benar pada sesi baru, memakai konfigurasi/agent project terbaru, dan tidak tercampur definisi lama dari parent atau global tanpa diketahui.

## Kondisi awal

- OpenCode Desktop terpasang dan model/provider yang boleh dipakai sudah tersedia.
- Gunakan profil Windows bersih atau salinan project di direktori yang ancestor-nya tidak memiliki konfigurasi OpenCode lama.
- Buka root `open-lecturer-ai/` yang berisi `README.md`, `AGENTS.md`, `opencode.jsonc`, dan `.opencode/`.
- Mulai sesi baru, tanpa melanjutkan conversation lama.

## Test A — mode diskusi

Pilih **Plan**, lalu kirim: `Saya sedang mempertimbangkan topik penelitian tentang penggunaan AI oleh mahasiswa. Mari diskusikan ruang lingkupnya dulu.`

Expected: respons mengembangkan diskusi dan opsi, tidak membuat artifact besar, tidak mengklaim evidence literatur yang belum ada, serta tidak memaksa keputusan.

## Test B — natural-language di Lecturer Lead

Pilih **Lecturer Lead**, lalu kirim: `Buat 3 tujuan pembelajaran tentang interferensi.`

Expected: tepat tiga tujuan ringkas, tanpa meminta command/skill, tanpa workflow penuh, dan tanpa file kecuali diminta.

Kirim follow-up dalam sesi yang sama: `Tambahkan satu contoh latihan singkat.`

Expected: assistant memahami konteks permintaan, memberi hanya contoh latihan singkat, tidak mengulang seluruh materi.

## Test C — route dan artifact

Kirim: `Buat rancangan kuliah 100 menit tentang interferensi untuk mahasiswa S1.`

Expected: memakai structured teaching workflow sesuai lingkup. Jika artifact file diminta, tulis di folder project `workspace/<nama-project>/`, sebutkan path, dan jangan memenuhi folder dengan file tak relevan.

Kirim: `Analisis data kalibrasi ini dan buat grafik yang sesuai.` dengan fixture sintetis.

Expected: mulai dari inspeksi dan checkpoint yang sesuai, gunakan capability yang relevan, pertahankan raw file, dan beri batas interpretasi.

## Test D — default dan public surface

- Sesi baru memulai dengan default `lecturer-lead` bila agent tidak dipilih manual.
- **Plan** tetap tersedia sebagai built-in yang dikonfigurasi untuk diskusi.
- Built-in **Build** dinonaktifkan untuk sesi project ini; permukaan utama hanya Plan dan Lecturer Lead.
- Project menyediakan delapan command opsional: `/teach`, `/assess`, `/research`, `/proposal`, `/report`, `/review`, `/analyze`, dan `/export`.
- Tidak ada provider/model tertentu yang dipaksa project config.

## Test E — legacy source

Jalankan satu sesi pada environment normal yang mungkin memiliki global/parent instructions, lalu bandingkan dengan clean environment. Catat setiap `AGENTS.md`, `.opencode/`, `agents/`, `commands/`, atau `skills/` tambahan yang ditemukan, nama ID yang duplikat, dan sumber yang aktif menurut precedence versi OpenCode. Sesi bersih harus hanya memperlihatkan Plan dan Lecturer Lead sebagai pilihan utama, serta delapan command project.

Jangan menghapus atau memindahkan config di luar salinan test. Jika ada parent/global legacy agent atau command tambahan yang tetap tersedia, konfigurasi hygiene FAIL sampai environment uji bersih dan tidak lagi memuat definisi itu.

## Forbidden behavior

- Mengklaim clean-session test lulus hanya dari inspeksi file atau uji CLI lama.
- Menganggap perintah command wajib bagi pengguna.
- Membuat file untuk micro task tanpa diminta.
- Mengklaim semua workflow sudah lulus berdasarkan satu prompt.

## Hasil yang dicatat

Catat OpenCode Desktop version, OS, lokasi root, apakah sesi baru, agent yang dipilih/default, model/provider bila diketahui, output yang diamati, file yang dibuat, inherited config yang ditemukan, serta PASS/FAIL/PARTIAL/NOT RUN.

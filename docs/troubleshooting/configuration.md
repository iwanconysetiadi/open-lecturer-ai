# Troubleshooting konfigurasi OpenCode

Panduan ini membantu jika Lecturer Lead/Plan tidak muncul, command tidak dikenali, atau behavior lama masih terlihat. Langkah di bawah ditujukan untuk OpenCode Desktop di Windows dan tidak mengharuskan pengguna biasa mengedit konfigurasi.

## Pastikan project root benar

Open project root `open-lecturer-ai/`, yaitu folder yang langsung berisi `README.md`, `AGENTS.md`, `opencode.jsonc`, dan `.opencode/`. Jangan membuka `workspace/`, `docs/`, atau direktori induk sebagai project.

## File sumber Open Lecturer AI

Repository ini memakai satu file konfigurasi project: `opencode.jsonc`. Definitions disimpan di `.opencode/agents/`, `.opencode/commands/`, dan `.opencode/skills/`. `AGENTS.md` di root berisi aturan project. Jangan membuat salinan kedua seperti `opencode.json`, `.opencode/opencode.json`, atau `.opencode/opencode.jsonc` untuk menyetel behavior yang sama.

`workspace/` hanya tempat artifact pengguna; bukan sumber instruksi atau konfigurasi.

## Kenapa behavior lama masih muncul?

OpenCode menggabungkan beberapa sumber instruksi/konfigurasi. Periksa berurutan:

1. **Folder project salah** — buka root repository yang berisi `opencode.jsonc` dan `.opencode/`.
2. **Sesi lama** — tutup sesi yang ada, mulai sesi baru pada root tersebut, lalu uji dengan prompt bersih. Session menyimpan agent/model yang dipilih dan konteks instruksi sebelumnya.
3. **Konfigurasi duplikat di project/parent** — cari `opencode.json`, `opencode.jsonc`, dan direktori `.opencode/` dari root aktif ke direktori induk. File `.opencode` yang dekat dapat mengalahkan file konfigurasi langsung; hindari mencampur bentuk tanpa alasan.
4. **`AGENTS.md` induk/global** — aturan project digabung dengan instruction file yang ditemukan pada parent dan konfigurasi global. OpenCode tidak otomatis menyelesaikan konflik isi; prompt lama dapat tetap ikut memengaruhi hasil.
5. **Agent, command, atau skill global/parent** — periksa `agents/`, `commands/`, dan `skills/` di `.config/opencode`, `.claude`, `.agents`, direktori `.opencode` parent, dan konfigurasi sistem bila ada. ID yang sama dapat mengambil definisi dari source dengan precedence lebih tinggi; command parent dengan nama berbeda tetap dapat muncul.
6. **Sumber enterprise/sistem** — administrator dapat menyediakan konfigurasi terkelola yang mengalahkan project. Hubungi administrator jika perangkat dikelola institusi.

User biasa: setelah memastikan folder benar, mulai sesi baru. Jika agent/command lama masih muncul, tutup sesi dan buka ekstraksi repository di lokasi yang parent-nya tidak memiliki `.opencode/` atau `AGENTS.md` lain. Maintainer sebaiknya mengaudit dan membersihkan source duplikat sebelum mengubah project config.

## Urutan precedence (OpenCode saat ini)

OpenCode menggabungkan config files. Secara ringkas: user/global → project `opencode.json(c)` dari parent ke child → project `.opencode/opencode.json(c)` dari parent ke child → system config. Konfigurasi system dapat mengalahkan project. Jika satu direktori memiliki dua bentuk config, `.opencode/opencode.json(c)` di direktori tersebut menimpa config langsung yang ditemukan lebih awal. Gunakan satu bentuk project; repository ini memilih `opencode.jsonc` di root.

Jenis definition punya aturan discovery/precedence tersendiri:

- `AGENTS.md` global dan yang ditemukan dari parent sampai workspace digabung. Agent/provider system prompt dikirim lebih dulu; instructions kemudian ditambahkan. Konflik tidak otomatis diresolusikan.
- Commands dengan nama sama: source project menggantikan global; source project yang lebih dekat menggantikan parent. File command dapat di-reload otomatis, tetapi sesi baru tetap cara aman untuk validasi penuh.
- Skills dengan ID sama: source yang didaftarkan belakangan menjadi skill yang dimuat. Skill project yang dekat mengalahkan skill ancestor. Hindari duplicate ID.
- Agent dipilih berdasarkan ID. `default_agent` project tidak mengubah agent yang sudah tersimpan di sesi yang sedang berjalan.

Rincian dapat berubah antarversi. Baca [dokumentasi config OpenCode](https://opencode.ai/docs/config/), [instructions](https://opencode.ai/docs/instructions/), [agents](https://opencode.ai/docs/agents/), [commands](https://opencode.ai/docs/commands/), dan [skills](https://opencode.ai/docs/skills/) bila behavior versi Anda berbeda.

## Jika Lecturer Lead atau Plan tidak muncul

1. Pastikan root repository benar dan seluruh file tersembunyi seperti `.opencode/` ikut diekstrak.
2. Mulai sesi baru.
3. Cari `Lecturer Lead` atau `Plan` di pilihan agent.
4. Jika Lecturer Lead tidak tersedia, maintainer memeriksa `default_agent` di `opencode.jsonc` dan file `.opencode/agents/lecturer-lead.md`.
5. Jika Plan tidak tersedia, maintainer memeriksa apakah konfigurasi global/sistem menonaktifkan built-in `plan`.

## Jika command tidak dikenali

Command adalah shortcut, bukan prasyarat. Gunakan bahasa biasa seperti “Buat tiga tujuan pembelajaran tentang interferensi.” Untuk command, pastikan project root benar dan buka sesi baru. Periksa bahwa file command ada di `.opencode/commands/` dan nama file sesuai command.

## Jika provider/model tidak tersedia

Pilih provider/model yang tersedia bagi Anda melalui OpenCode Desktop. Open Lecturer AI tidak memasang atau mengunci provider tertentu. Jangan menambahkan model berbayar ke konfigurasi project hanya untuk memperbaiki onboarding.

## Jika file hasil tidak ditemukan

Jawaban chat tidak otomatis menjadi file. Minta artifact sebagai file bila diperlukan; hasil project biasanya berada di `workspace/<nama-project>/`. Buka panel file OpenCode atau File Explorer pada root repository, lalu periksa direktori tersebut.

## Uji behavior bersih setelah perubahan

Setelah mengganti `opencode.jsonc`, `AGENTS.md`, agent, command, atau skill:

1. Simpan semua file.
2. Pastikan root repository yang terbuka.
3. Audit source project, parent, dan global yang mempunyai nama/ID sama.
4. Tutup sesi lama; buat sesi baru pada project.
5. Kirim prompt baru tanpa merujuk percakapan lama.
6. Uji diskusi di Plan dan permintaan sederhana di Lecturer Lead.

Untuk uji maintainer, lihat [clean-session scenario](../../tests/configuration/clean-session.md) dan [release checklist](../release-checklist.md).

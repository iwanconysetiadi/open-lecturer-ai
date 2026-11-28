# Contoh Keluaran: Sesi Pertama

Ini adalah keadaan yang diharapkan setelah setiap langkah, bukan tangkapan layar.

## Setelah instalasi
OpenCode Desktop diluncurkan dan menampilkan daftar sesi yang kosong.

## Setelah menghubungkan penyedia
`/models` menampilkan setidaknya satu entri yang dapat dipilih. Dengan model gratis diaktifkan, daftar mencakup entri di bawah penyedia `opencode`, misalnya:

```text
opencode/deepseek-v4.1-flash-free
opencode/big-pickle
opencode/tidepool-alpha-free
```

Nama dan ketersediaan model berubah seiring waktu. Pilih entri yang ditampilkan di daftar `/models` Anda sendiri, bukan mengetik nama dari contoh ini.

## Setelah membuka proyek
Header sesi menampilkan proyek `open-lecturer-ai`. Proyek memuat `AGENTS.md`, `opencode.jsonc`, Skill, Agent, dan Command.

## Prompt pertama
```text
Summarize the purpose of this repository in five bullet points.
```

Perilaku yang diharapkan: ringkasan singkat yang menyebut Skill, Agent, slash command, tutorial, dan validasi yang dapat digunakan kembali untuk alur kerja dosen, tanpa mengarang fitur.

## Command akademik pertama
```text
/create-summary
Source: the wave-interference course brief in examples/physics/wave-interference
Audience: second-year Engineering Physics
Length: one-page revision handout
```

Keluaran yang diharapkan: handout ringkas dengan konsep kunci, definisi, persamaan dan asumsi, bagian materi yang dihilangkan, poin utama, dan pertanyaan tinjauan. Dosen tetap memeriksa hasil terhadap sumber.

## Catatan tinjauan
- Catat penyedia dan pengenal model yang digunakan.
- Perhatikan bahwa model gratis dapat mengubah perilaku antar sesi.
- Jangan tempel data mahasiswa atau riset yang bersifat rahasia ke model gratis.

---
name: skill-authoring
description: Tulis, tinjau, atau hasilkan Skill OpenCode baru dengan frontmatter, tata letak folder, alur kerja, template keluaran, daftar periksa mutu, dan validasi proyek yang benar. Gunakan ketika dosen atau kontributor meminta pembuatan Skill baru atau perluasan toolkit.
---

# Penulisan Skill

Rancang Skill yang dapat digunakan ulang dan dapat diperiksa (inspectable), yang dapat diaudit, diadaptasi, dan dipercaya oleh dosen.

## Kerangka Keilmuan
- Skill adalah kemampuan yang dapat digunakan ulang, bukan prompt sekali pakai; ia harus mengodekan proses akademik yang dapat diulang.
- Jaga satu kemampuan yang koheren per Skill; komposisikan Skill ke dalam Agent dan Command alih-alih membangun monolit.
- Jadikan proses dapat diperiksa: masukan, alur kerja, kontrak keluaran, standar mutu, dan mode kegagalan.
- Pertahankan aturan akademik repositori: tanpa sumber karangan, asumsi eksplisit, tinjauan dosen.
- Skill baru dinyatakan lengkap hanya ketika validator proyek lolos.

## Masukan
- Tugas akademik yang hendak dibuat dapat diulang oleh Skill.
- Pengguna sasaran, kondisi pemicu, dan keluaran yang diharapkan.
- Skill, Agent, dan Command terkait yang harus dikomposisikan dengannya.
- Konvensi repositori dari `AGENTS.md`.

## Alur Kerja
1. Pastikan tugas dapat diulang dan lebih tepat dibuat sebagai Skill daripada Command atau Agent.
2. Pilih `id` dalam format kebab-case dan letakkan di kategori yang sesuai, misalnya `.opencode/skills/teaching/<id>/SKILL.md` atau `.opencode/skills/research/<id>/SKILL.md`. Nama folder terakhir adalah ID pemanggilan `@<id>`.
3. Tulis frontmatter YAML dengan `name` sama dengan nama folder terakhir dan `description` yang spesifik dan menyatakan kapan menggunakannya.
4. Tentukan masukan, alur kerja, template keluaran, daftar periksa mutu, pola yang harus dihindari, dan serah terima.
5. Jaga alur kerja tetap terurut dan dapat diamati; hindari kata kerja kabur.
6. Rujuk kemampuan terkait berdasarkan nama; jangan menduplikasi instruksinya.
7. Tambahkan tutorial dan contoh keluaran bila Skill diperuntukkan bagi pengguna.
8. Jalankan `python tests/validate_project.py` dan perbaiki galat metadata, referensi, dan tautan.
9. Catat perubahan dan minta tinjauan dosen.

## Template Keluaran
```text
.opencode/skills/<category>/<id>/SKILL.md
---
name: <id>
description: <when to use this Skill>
---

# <Title>

## Inputs
## Workflow
## Output template
## Quality checklist
## Anti-patterns
## Handoff
```

## Standar Mutu Ahli
- [ ] Nama folder dan field `name` cocok.
- [ ] Description menyatakan pemicu dan cakupan.
- [ ] Alur kerja terurut, dapat diamati, dan dapat diulang.
- [ ] Kontrak keluaran eksplisit.
- [ ] Daftar periksa mutu dan mode kegagalan tersedia.
- [ ] Skill terkait dirujuk, bukan diduplikasi.
- [ ] Validator proyek lolos.
- [ ] Tutorial dan contoh tersedia bila diperuntukkan bagi pengguna.

## Pertimbangan Profesional dan Trade-off
- Skill versus Command: gunakan Skill untuk kemampuan yang dapat digunakan ulang, Command untuk titik masuk pintasan.
- Skill versus Agent: gunakan Agent bila diperlukan logika perutean, pengurutan, atau tinjauan.
- Granularitas: Skill kecil yang koheren lebih mudah dikomposisikan daripada monolit besar.
- Kekhususan: terlalu umum menjadi kebisingan; terlalu sempit menjadi prompt sekali pakai.

## Mode Kegagalan
- Membuat Skill untuk tugas yang tidak dapat diulang.
- Folder dan `name` tidak cocok, atau `description` hilang.
- Menduplikasi Skill yang sudah ada alih-alih mengomposisikannya.
- Alur kerja kabur tanpa kontrak keluaran.
- Melewati validator atau tutorial.

## Protokol Tinjauan
- Periksa frontmatter, folder, dan referensi.
- Jalankan validator proyek.
- Uji coba (dry-run) Skill pada tugas realistis dan periksa keluarannya.
- Pastikan aturan tinjauan dosen dan provenans dipertahankan.

## Serah Terima
Tambahkan Skill baru ke Agent atau Command yang relevan, perbarui indeks tutorial, dan jalankan validator sebelum membuka pull request.

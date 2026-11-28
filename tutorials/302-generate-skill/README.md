# Minta OpenCode Menghasilkan Skill

## Tujuan
Ubah tugas akademik yang berulang menjadi Skill OpenCode yang dapat digunakan kembali dengan struktur valid, tutorial, dan validator yang lulus.

## Coba

```text
/create-skill
Task: give structured feedback on student lab reports
Users: lecturers in Engineering Physics
Output: feedback template + rubric-linked comments
```

## Alur kerja
1. `skill-authoring` memutuskan apakah tugas memerlukan Skill, Command, atau Agent.
2. Ia menyusun `.opencode/skills/<id>/SKILL.md` dengan frontmatter, masukan, alur kerja, dan kontrak keluaran.
3. Ia menambahkan tutorial dan contoh keluaran ketika Skill ditujukan untuk pengguna.
4. Ia menjalankan `python tests/validate_project.py`.
5. Anda meninjau Skill dan mengadaptasinya untuk mata kuliah Anda.

## Varian prompt contoh
- "Buat Skill untuk meninjau proposal tesis."
- "Buat Skill untuk mengubah catatan kuliah menjadi kisi-kisi ujian."
- "Tambahkan Skill untuk memeriksa daftar referensi tanpa mengarang sumber."

## Capaian pembelajaran
Anda seharusnya mampu meminta Skill, memeriksa strukturnya, dan memvalidasinya sebelum dibagikan.

Lihat `example-output.md` untuk contoh ringkas.

---
description: Hasilkan Skill OpenCode baru dengan struktur dan validasi yang benar
agent: skill-architect
---

Gunakan @skill-authoring. Simpulkan kategori dan ID dari tugasnya; ikuti kelompok yang ada di `.opencode/skills/` (misalnya `teaching/<id>/SKILL.md`, `assessment/<id>/SKILL.md`, `research/<id>/SKILL.md`, atau `quality/<id>/SKILL.md`). Pertahankan ID Skill yang sudah ada dan jangan membuat duplikat. Buat Skill hanya untuk prosedur berulang; untuk tugas sekali pakai, sarankan Command atau prompt langsung. Jalankan `python tests/validate_project.py` dan perbarui tutorial/pemanggilan jika perlu.

## Contoh prompt
```text
/create-skill
Task: give structured feedback on student lab reports
Users: lecturers in Engineering Physics
Output: feedback template + rubric-linked comments
```

## Keluaran yang diharapkan
- Folder Skill baru dengan frontmatter yang valid dan alur kerja yang dapat diulang.
- Template keluaran, daftar periksa mutu, dan pola yang harus dihindari.
- Tutorial dan contoh keluaran bila Skill ditujukan untuk pengguna.
- Hasil `python tests/validate_project.py`.

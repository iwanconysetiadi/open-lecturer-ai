---
description: Hasilkan Skill OpenCode baru dengan struktur dan validasi yang benar
agent: skill-architect
---

Gunakan @skill-authoring. Tanyakan tugas akademik, pengguna sasaran, kondisi pemicu, dan kemampuan terkait. Kembalikan `.opencode/skills/<id>/SKILL.md` yang baru, tutorial yang sesuai bila ditujukan untuk pengguna, dan hasil validator. Jangan pernah membuat Skill untuk tugas sekali pakai; sarankan Command atau prompt langsung sebagai gantinya.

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

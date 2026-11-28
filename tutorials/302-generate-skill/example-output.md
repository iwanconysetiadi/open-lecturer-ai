# Contoh Keluaran: Skill yang Dihasilkan

## Permintaan
```text
/create-skill
Task: give structured feedback on student lab reports
Users: lecturers in Engineering Physics
Output: feedback template + rubric-linked comments
```

## Usulan berkas
```text
.opencode/skills/lab-report-feedback/SKILL.md
```

## Frontmatter
```text
---
name: lab-report-feedback
description: Give structured, rubric-linked feedback on student laboratory reports. Use when a lecturer asks for lab report comments, formative feedback, or grading notes.
---
```

## Struktur
- Masukan: laporan, rubrik, capaian, tingkat mata kuliah.
- Alur kerja: periksa tujuan, metode, data, ketidakpastian, diskusi, lalu petakan ke rubrik.
- Template keluaran: kekuatan, masalah berbasis bukti, pemetaan rubrik, langkah berikutnya.
- Daftar periksa mutu dan pola yang harus dihindari.
- Serah terima ke `assessment-rubric` dan `scientific-validation`.

## Validasi
```text
python tests/validate_project.py
PASS: metadata, local references, tutorial pairs, and Markdown links are valid.
```

## Catatan tinjauan
- Skill memisahkan observasi dari penilaian.
- Dosen tetap menyetujui umpan balik sebelum rilis.
- Tutorial dan contoh ditambahkan karena Skill ditujukan untuk pengguna.

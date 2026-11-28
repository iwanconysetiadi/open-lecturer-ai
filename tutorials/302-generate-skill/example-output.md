# Contoh Keluaran: Skill yang Diusulkan

## Permintaan
```text
/create-skill
Tugas berulang: memberi umpan balik terstruktur pada laporan praktikum mahasiswa
Pengguna: dosen Fisika Teknik
Keluaran: templat umpan balik yang merujuk rubrik
```

## Usulan berkas
```text
.opencode/skills/laboratory/lab-report-feedback/SKILL.md
```

## Isi yang diharapkan
- Masukan: laporan, rubrik, capaian, dan tingkat mata kuliah yang diberikan dosen.
- Langkah: telaah tujuan, metode, data, ketidakpastian, dan pembahasan; kaitkan komentar ke rubrik.
- Bentuk keluaran: kekuatan, temuan berbasis bukti, kaitan ke rubrik, dan langkah berikutnya.
- Batas: jangan mengarang data; dosen meninjau umpan balik sebelum dibagikan.

## Pemeriksaan setelah membuat Skill
```text
python tests/validate_project.py
```

Validator seharusnya menyatakan lulus. Skill dan tutorial baru tetap perlu ditinjau dosen sebelum dibagikan.

# 07 — Buat skill pertama

Skill adalah panduan keahlian yang dapat dipakai ulang untuk satu tugas sempit. Mulai dari kebutuhan yang sering berulang; jangan membuat skill hanya untuk memberi nama baru pada satu prompt.

## Langkah

1. Tentukan tugas, pengguna, input yang diperlukan, dan bentuk hasilnya.
2. Buat folder di `.opencode/skills/`, misalnya `.opencode/skills/rubric-design/`.
3. Buat file `SKILL.md` dengan instruksi dan contoh yang ringkas.
4. Coba pada satu tugas nyata, lalu perbaiki jika ada langkah kabur atau berlebihan.
5. Minta pendidik meninjau rubrik; kriteria dan bobot bukan keputusan AI.

Contoh awal:

```markdown
---
name: rubric-design
description: Membantu menyusun draft rubrik yang selaras dengan tujuan asesmen.
---

Minta tujuan asesmen, jenis tugas, level peserta, dan kriteria dari pendidik.
Usulkan kriteria yang dapat diamati dan deskriptor performa yang jelas.
Tandai bobot sebagai usulan dan berhenti untuk persetujuan pendidik.
Jangan menetapkan nilai mahasiswa.
```

Periksa panduan format skill OpenCode terkini jika format aplikasi berubah. Simpan keputusan penting di file proyek, bukan di dalam skill generik.

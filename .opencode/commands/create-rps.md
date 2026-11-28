---
description: Susun Rencana Pembelajaran Semester (RPS) dengan keselarasan CPL-CPMK
agent: curriculum-designer
---

Gunakan @rps-cpmk, @learning-objectives, dan @assessment-rubric. Tanyakan identitas mata kuliah, SKS, dan CPL institusi; jika tidak ada, gunakan placeholder (penanda tempat) yang diberi label jelas alih-alih mengarang kebijakan. Kembalikan rencana mingguan, bobot asesmen, dan daftar periksa tinjauan dosen.

## Contoh prompt
```text
/create-rps
Course: Waves and Optics (3 credits, semester 4)
CPL: paste the institutional CPL text here
Assessment: midterm 30%, final 40%, assignments 20%, project 10%
```

## Keluaran yang diharapkan
- Identitas mata kuliah dan matriks CPL-CPMK yang mempertahankan teks CPL yang diberikan.
- Rencana mingguan dengan sub-CPMK, indikator, metode, waktu, dan asesmen.
- Bobot asesmen yang berjumlah 100% dan pemeriksaan konsistensi.

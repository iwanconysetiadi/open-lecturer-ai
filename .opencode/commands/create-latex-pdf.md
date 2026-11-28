---
description: Bangun proyek LaTeX yang reproduktibel dan kompilasi PDF akademik yang profesional
agent: typesetting-engineer
---

Gunakan @latex-pdf dan @scientific-validation. Tanyakan jenis dokumen, template, bahasa, engine, daftar pustaka, dan batas halaman. Kembalikan struktur proyek, main.tex, perintah build yang tepat, dan daftar periksa QA. Jangan pernah mengarang entri daftar pustaka; gunakan placeholder (penanda tempat) yang diberi label jelas.

## Contoh prompt
```text
/create-latex-pdf
Document: one-column article for a course handout
Language: English
Engine: pdflatex
Content: the wave-interference section
Page limit: 4
```

## Keluaran yang diharapkan
- Struktur proyek dengan main.tex, bagian, gambar, dan daftar pustaka.
- Preamble yang sesuai engine dan markup semantik.
- Perintah build dan laporan QA yang mencakup referensi, font, dan jumlah halaman.

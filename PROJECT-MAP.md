# Peta Proyek

## Jika Anda dosen yang baru mencoba

1. Baca [README](README.md) untuk cara mulai.
2. Buka [Tutorial Memulai](tutorials/100-getting-started/README.md) jika perlu bantuan membuka proyek atau memilih model.
3. Pilih satu tugas dari [indeks tutorial](tutorials/README.md).

Anda tidak perlu membuka folder teknis di bawah ini untuk memakai command yang tersedia.

## Isi proyek

- `.opencode/commands/` — pintasan tugas, misalnya `/create-diktat`.
- `.opencode/skills/` — panduan yang dipakai ulang untuk jenis tugas tertentu.
- `.opencode/agents/` — pengatur langkah untuk tugas khusus.
- `tutorials/` — petunjuk sederhana dan contoh keluaran.
- `examples/` — bahan dan contoh latihan.
- `workflows/` — resep yang menggabungkan beberapa langkah.
- `handbook/` dan `docs/` — penjelasan konsep, mutu akademik, dan penggunaan lanjutan.
- `tests/` — pemeriksaan berkas proyek untuk kontributor.

## Pintasan yang tersedia

- Mengajar: `/create-diktat`, `/create-summary`, `/create-assignment`, `/create-ppt-structure`, `/create-rps`, `/create-quiz`, `/create-lab-report`.
- Meneliti dan memeriksa: `/review-literature`, `@data-analysis`, `/validate-academic-output`.
- Menyiapkan dokumen: `/create-latex-pdf`.
- Menambah panduan tugas: `/create-skill`.

## Kategori Skill

Skill dikelompokkan menurut pekerjaan utama. ID untuk pemanggilan `@` adalah nama folder Skill paling bawah; nama kategori hanya untuk merapikan berkas.

```text
.opencode/skills/
teaching/              # learning-objectives, lecture-notes, material-summary, rps-cpmk
presentation/          # ppt-structure
assessment/            # assignment-design, quiz-exam, rubric-design
laboratory/            # lab-report
research/              # literature-review, paper-summary
scientific-computing/  # data-analysis
quality/               # ai-slop-review, scientific-validation
typesetting/           # latex-pdf dan tujuh Skill kerja LaTeX
meta/                  # skill-authoring
```

Lihat [peta folder Skill dan daftar ID](tutorials/304-skill-map/README.md). Panduan menambahkan Skill ada di [tutorial Membuat Skill](tutorials/302-generate-skill/README.md).

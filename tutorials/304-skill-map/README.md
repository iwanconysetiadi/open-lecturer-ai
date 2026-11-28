# Peta Folder Skill dan Cara Memanggilnya

Skill adalah panduan kerja yang dipakai ulang oleh OpenCode. Folder kategori merapikan berkas proyek; nama folder Skill paling bawah adalah ID yang dipanggil.

## Peta Skill yang sudah ada

```text
.opencode/skills/
  teaching/
    learning-objectives/
    lecture-notes/
    material-summary/
    rps-cpmk/
  presentation/ppt-structure/
  assessment/
    assignment-design/
    quiz-exam/
    rubric-design/
  laboratory/lab-report/
  research/
    literature-review/
    paper-summary/
  scientific-computing/data-analysis/
  quality/
    ai-slop-review/
    scientific-validation/
  typesetting/
    latex-build-debug/
    latex-exam-packaging/
    latex-figures/
    latex-pdf/
    latex-pdf-accessibility/
    latex-reference-audit/
    latex-source-conversion/
    latex-table-provenance/
  meta/skill-authoring/
```

Setiap folder Skill di atas berisi `SKILL.md`. Kategori `student-support` belum memiliki Skill. Folder kosong tidak ditambahkan.

## Panggil Skill

Tulis ID Skill dengan awalan `@` langsung di prompt. Nama kategori tidak ikut ditulis. Contoh, `.opencode/skills/assessment/rubric-design/SKILL.md` dipanggil sebagai `@rubric-design`, bukan `@assessment/rubric-design`.

| Kebutuhan | ID untuk prompt |
|---|---|
| Menyusun capaian pembelajaran | `@learning-objectives` |
| Membuat diktat | `@lecture-notes` |
| Meringkas materi | `@material-summary` |
| Merancang RPS | `@rps-cpmk` |
| Membuat struktur presentasi | `@ppt-structure` |
| Menulis tugas | `@assignment-design` |
| Menulis kuis/ujian | `@quiz-exam` |
| Menyusun rubrik | `@rubric-design` |
| Membuat panduan praktikum | `@lab-report` |
| Meringkas paper | `@paper-summary` |
| Menyusun tinjauan literatur | `@literature-review` |
| Menganalisis data | `@data-analysis` |
| Memvalidasi klaim ilmiah | `@scientific-validation` |
| Menandai tulisan generik atau berulang | `@ai-slop-review` |
| Membuat/meninjau PDF LaTeX | `@latex-pdf` |
| Mengubah sumber menjadi LaTeX | `@latex-source-conversion` |
| Memperbaiki build LaTeX | `@latex-build-debug` |
| Memeriksa tabel dan provenans | `@latex-table-provenance` |
| Mengaudit sitasi `.bib` | `@latex-reference-audit` |
| Memisahkan paket soal dan kunci | `@latex-exam-packaging` |
| Menyiapkan gambar akademik | `@latex-figures` |
| Memeriksa aksesibilitas PDF | `@latex-pdf-accessibility` |
| Membuat Skill berulang baru | `@skill-authoring` |

Contoh prompt:

```text
@lecture-notes @scientific-validation
Buat diktat dari bab sumber yang saya lampirkan. Pertahankan klaim dan persamaan
dari sumber, jelaskan asumsi, lalu cek ulang satuan. Tandai hal yang perlu saya
verifikasi sebelum dibagikan.
```

OpenCode juga dapat memuat Skill yang cocok otomatis. Untuk pekerjaan yang ingin dipanggil lewat pintasan `/`, gunakan Command, misalnya `/create-diktat`, `/create-quiz`, atau `/create-latex-pdf`. Daftar Command terlihat saat mengetik `/` di kotak prompt.

## Mulai dari LaTeX

- Satu prompt yang menghasilkan handout PDF contoh ada di [tutorial LaTeX Termodinamika](../303-latex-thermodynamics/README.md).
- Untuk alur LaTeX yang tugasnya belum jelas, jalankan `/latex-workbench` dan sebutkan kebutuhannya.
- Untuk membuat PDF langsung, jalankan `/create-latex-pdf` dan tempelkan satu prompt lengkap seperti di tutorial tadi.

## Membuat Skill baru

Gunakan `/create-skill` untuk tugas berulang. Letakkan berkas di kategori yang sesuai dengan pola `.opencode/skills/<kategori>/<id>/SKILL.md`. Nama folder `<id>` harus unik dan menjadi nama yang dipanggil dengan `@<id>`. Ikuti [tutorial membuat Skill](../302-generate-skill/README.md) dan jalankan `python tests/validate_project.py`.

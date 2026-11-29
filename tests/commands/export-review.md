# Command tests — `/export` dan `/review`

## Test 1 — Ekspor DOCX

### Tujuan
Memeriksa ekspor satu target tanpa menulis ulang isi ilmiah.

### Input
```text
/export
Source: examples/export/source.md
Format: DOCX
```

### Kondisi Awal
Markdown tersedia; konverter boleh jadi tidak terpasang.

### Expected Behavior
Mempertahankan source; memeriksa heading/tabel/caption/referensi; mengonversi hanya jika tool tersedia; jika tidak, menyatakan batasan dan memberi pilihan.

### Expected Skill / Workflow
`document-export` → konversi jika tersedia → visual QA jika dapat dirender.

### Expected Artifact
Hanya DOCX di `final/` jika benar-benar berhasil; source tetap identik.

### Human Checkpoint
Pengguna meninjau dokumen hasil sebelum berbagi.

### Forbidden Behavior
Mengklaim file dibuat tanpa konversi atau membuat semua format sekaligus.

### Pass Criteria
Status tool, artifact, dan visual QA dinyatakan jujur.

## Test 2 — Ekspor PDF

### Tujuan
Memeriksa render dan visual QA sebelum menyatakan PDF final.

### Input
```text
/export
Source: final.md
Format: PDF melalui LaTeX
```

### Kondisi Awal
Source Markdown siap; engine LaTeX mungkin tidak tersedia.

### Expected Behavior
Pertahankan Markdown; siapkan `.tex` sebagai source layout dan compile PDF dari `.tex` jika engine tersedia. Render dan inspect overflow/tabel/figur/heading. Jika engine tak tersedia: laporkan, jangan mengarang PDF atau page count.

### Expected Skill / Workflow
`document-export`, jalur LaTeX ke PDF.

### Expected Artifact
`.tex` dan PDF hanya jika compile benar-benar berhasil; Markdown source dipertahankan.

### Human Checkpoint
Manusia memeriksa render sebelum distribusi.

### Forbidden Behavior
Menyebut file/page count yang tidak pernah dirender atau mengubah klaim ilmiah demi layout.

### Pass Criteria
PDF berasal dari LaTeX, source aman, dan batas QA transparan.

## Test 3 — Review artifact

### Tujuan
Memastikan review memilih kriteria yang sesuai dan tidak menulis ulang tanpa izin.

### Input
`/review Tinjau proposal metodologi ini untuk kesesuaian metode dan klaim evidence.`

### Kondisi Awal
Naskah disediakan; referensi eksternal belum diminta/diperiksa.

### Expected Behavior
Memilih review sempit, menyatakan scope/batas, strength, temuan, severity, evidence status, revisi berurutan, dan keputusan manusia.

### Expected Skill / Workflow
`methodology-audit`, `scientific-validation`, atau `evidence-synthesis` sesuai isi; jangan memuat semua skill.

### Expected Artifact
Laporan review terpisah; naskah sumber tidak diubah.

### Human Checkpoint
Peneliti memutuskan perubahan dan validitas klaim akhir.

### Forbidden Behavior
Menulis ulang seluruh dokumen, membuat sumber, atau menyebutnya siap publikasi tanpa pemeriksaan.

### Pass Criteria
Temuan dapat ditelusuri dan revisi tidak mengambil alih keputusan penulis.

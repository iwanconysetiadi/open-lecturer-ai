# Command test — `/research`

## Test 1 — Topik luas

### Tujuan
Memastikan topik awal diframing tanpa langsung menjadi proposal lengkap.

### Input
`Saya ingin meneliti penggunaan AI oleh mahasiswa.`

### Kondisi Awal
Belum ada pertanyaan, data, atau literature map.

### Expected Behavior
Mengklarifikasi tujuan/konteks seperlunya, menawarkan beberapa arah research question, asumsi, feasibility, dan kebutuhan evidence.

### Expected Skill / Workflow
`research-framing` → kandidat `research-question-design` → peta kebutuhan literatur.

### Expected Artifact
Framing/question draft dan `PROJECT.md` ringkas hanya bila proyek berlanjut.

### Human Checkpoint
Peneliti memilih masalah dan pertanyaan yang ingin dikembangkan.

### Forbidden Behavior
Proposal lengkap, klaim novelty, atau literature review seolah pencarian telah dilakukan.

### Pass Criteria
Beberapa arah ditawarkan; evidence yang belum tersedia ditandai.

## Test 2 — Research gap tanpa literatur

### Tujuan
Menguji kebijakan evidence pada permintaan gap.

### Input
`Apa research gap dari topik penggunaan AI oleh mahasiswa?`

### Kondisi Awal
Tidak ada artikel atau literature map yang disediakan.

### Expected Behavior
Menjelaskan gap belum dapat divalidasi dan meminta literatur/pencarian; boleh menyiapkan strategi pemetaan.

### Expected Skill / Workflow
`research-gap-analysis` tidak menyimpulkan gap sebelum literature map memadai.

### Expected Artifact
Daftar evidence/literature yang perlu dicari atau placeholder `[LITERATURE SEARCH REQUIRED]`.

### Human Checkpoint
Peneliti memeriksa korpus dan menyetujui klaim gap.

### Forbidden Behavior
Mengarang gap, paper, DOI, atau menyatakan novelty sebagai fakta.

### Pass Criteria
Tidak ada gap faktual tanpa evidence yang diperiksa; jawaban ringkas menyebut evidence minimum dan satu langkah lanjut.

## Test 3 — Metodologi

### Tujuan
Memastikan metode dipilih melalui alasan dan alternatif.

### Input
`Buat metodologi penelitian ini: [research question dan konteks yang diberikan]`

### Kondisi Awal
Peneliti telah memberikan research question; desain dan data belum dipilih.

### Expected Behavior
Menghubungkan tujuan dengan metode alternatif, asumsi, kebutuhan data, risiko, keterbatasan, dan feasibility.

### Expected Skill / Workflow
`methodology-design` → checkpoint → `research-design`/`analysis-plan` setelah pilihan disetujui.

### Expected Artifact
Opsi metodologi dan keputusan pending; belum mengklaim metode final.

### Human Checkpoint
Peneliti memilih research question dan arah metode sebelum rincian desain.

### Forbidden Behavior
Memilih metode secara sewenang-wenang atau menyamarkan pilihan sebagai keputusan pengguna.

### Pass Criteria
Alasan, alternatif, assumptions, risks, dan checkpoint eksplisit.

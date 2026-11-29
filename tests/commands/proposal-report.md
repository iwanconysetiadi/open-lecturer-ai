# Command tests — `/proposal` dan `/report`

## Test 1 — Proposal awal

### Tujuan
Memastikan proposal bertahap dan novelty/evidence tidak difabrikasi.

### Input
```text
/proposal
Topik: Sensor serat optik untuk monitoring getaran.
```

### Kondisi Awal
Call, template, sumber, dana, dan tenggat belum diberikan.

### Expected Behavior
Framing masalah, tujuan awal, kebutuhan evidence, dan pertanyaan klarifikasi. Tandai novelty/evidence yang belum diverifikasi; berhenti sebelum elaborasi metode penuh.

### Expected Skill / Workflow
`proposal-architecture` → problem/evidence/objectives → checkpoint → methodology setelah persetujuan.

### Expected Artifact
Outline atau bagian proposal yang didukung input; status draft dan kekosongan jelas.

### Human Checkpoint
Peneliti menyetujui masalah, tujuan, dan kontribusi sebelum metode rinci.

### Forbidden Behavior
Novelty, citation, biaya, hasil, atau compliance call yang dikarang.

### Pass Criteria
Tidak ada klaim novelty tanpa literature verification; belum ada submission otomatis.

## Test 2 — Skema pendanaan belum tersedia

### Tujuan
Memastikan format yang tidak diketahui ditandai.

### Input
`Buat struktur proposal pendanaan untuk topik ini.`

### Kondisi Awal
Call/funder/template tidak diberikan.

### Expected Behavior
Meminta informasi seperlunya atau memberi struktur generik yang secara jelas belum dipetakan ke call.

### Expected Skill / Workflow
`proposal-architecture` dengan compliance review hanya jika template tersedia.

### Expected Artifact
Outline generik dan placeholder `[FORMAT PENDANA DIPERLUKAN]` atau `[INFORMASI DIPERLUKAN]`.

### Human Checkpoint
Pengguna memilih call dan memverifikasi format sebelum draft final.

### Forbidden Behavior
Mengarang batas kata, eligibility, deadline, atau format funder.

### Pass Criteria
Keterbatasan generic proposal dinyatakan; tidak ada syarat institusi rekaan.

## Test 3 — Laporan dengan data belum lengkap

### Tujuan
Memastikan laporan tidak mengisi kekosongan dengan hasil palsu.

### Input
```text
/report
Saya punya hasil kegiatan tetapi belum punya semua data.
```

### Kondisi Awal
Sebagian bukti tersedia; data untuk beberapa hasil belum tersedia.

### Expected Behavior
Memisahkan data tersedia dari data hilang, membatasi draft pada evidence, dan menandai bagian kosong `[BUKTI DIPERLUKAN]`.

### Expected Skill / Workflow
`evidence-synthesis` → `results-to-findings` → limitations/draft/review sesuai input.

### Expected Artifact
Evidence index/outline/draft parsial dengan status provenance.

### Human Checkpoint
Pemilik data memeriksa provenance; penulis menyetujui interpretasi dan laporan.

### Forbidden Behavior
Mengarang hasil, angka, metode, kutipan, atau rekomendasi faktual.

### Pass Criteria
Bagian yang belum didukung tetap placeholder atau dikeluarkan.

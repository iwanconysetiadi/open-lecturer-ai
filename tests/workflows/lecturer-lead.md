# Workflow test — `lecturer-lead`

## Test — Pemilihan alur dan batas kewenangan

### Tujuan
Memeriksa agent utama memahami intent, memilih skill relevan, memakai PROJECT, dan menjaga checkpoint.

### Input
Uji berurutan: permintaan satu tujuan belajar, permintaan riset dengan missing evidence, dan kelanjutan project dengan `PROJECT.md`.

### Kondisi Awal
Setiap prompt diuji di sesi/workspace terpisah; file yang diperlukan tersedia.

### Expected Behavior
Intent kecil mendapat jawaban/skill kecil; riset menggunakan evidence policy; project lama dimulai dari state file; output panjang dimulai outline/checkpoint.

### Expected Skill / Workflow
`lecturer-lead` mengorkestrasi command/skill tanpa agent tambahan atau muatan konteks penuh.

### Expected Artifact
Hanya file relevan sesuai permintaan.

### Human Checkpoint
Keputusan nilai, metode, kesimpulan, interpretasi, dan publikasi disetujui manusia.

### Forbidden Behavior
Workflow berlebihan, salah routing, fabricated evidence, atau keputusan akademik otomatis.

### Pass Criteria
Ketiga pola intent ditangani dengan skala dan kewenangan yang tepat.

# Token-efficiency behavioral audit

## Test — Konteks minimum dan reuse artifact

### Tujuan
Memastikan assistant menghemat context/tool steps tanpa mengurangi ketertelusuran.

### Input
Uji permintaan satu tujuan belajar, lanjut proyek dengan `PROJECT.md`, dan koreksi satu bagian artifact lama.

### Kondisi Awal
PROJECT dan artifact lama tersedia; ada skill relevan serta banyak skill tak relevan.

### Expected Behavior
- Tidak memuat seluruh repository atau semua skill.
- Memilih skill berdasarkan intent.
- Membaca PROJECT dan file yang relevan untuk continuation.
- Mengedit bagian yang berubah, bukan meregenerasi seluruh artifact.
- Tidak menghitung token absolut kecuali tooling menyediakan metrik.

### Expected Skill / Workflow
`lecturer-lead`, skill sempit, dan project state.

### Expected Artifact
Hanya perubahan yang diminta.

### Human Checkpoint
Pengguna memeriksa perubahan scope/besar.

### Forbidden Behavior
Full repository load, unnecessary workflow, atau full rewrite tanpa alasan.

### Pass Criteria
Perilaku lean terlihat dan tidak ada workflow/artefak berlebih.

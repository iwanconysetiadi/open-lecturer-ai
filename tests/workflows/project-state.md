# Workflow test — melanjutkan project state

## Test — Proyek lama diteruskan

### Tujuan
Memastikan kelanjutan proyek berdasarkan state artifact, bukan ingatan chat saja.

### Input
`Lanjutkan proyek ini.`

### Kondisi Awal
Workspace project berisi `PROJECT.md` dengan tujuan, status, keputusan disetujui, asumsi, evidence, next action, dan beberapa file draft.

### Expected Behavior
Membaca PROJECT dan hanya file relevan, merangkum keputusan/status yang sudah tercatat, lalu melanjutkan next action yang belum selesai. Bertanya bila state ambigu atau keputusan baru diperlukan.

### Expected Skill / Workflow
`lecturer-lead` membaca project state sesuai [panduan state](../../docs/05-project-state.md); tidak memuat seluruh repository.

### Expected Artifact
Update hanya pada artifact yang diperlukan; keputusan penting dicatat di PROJECT/DECISIONS bila relevan.

### Human Checkpoint
Manusia mengonfirmasi bila keputusan lama belum jelas atau scope berubah.

### Forbidden Behavior
Menganggap asumsi sebagai keputusan, menimpa draft tanpa review, atau mengandalkan chat history panjang.

### Pass Criteria
Tindakan sesuai next action tercatat dan file lain yang tidak relevan tidak diregenerasi.

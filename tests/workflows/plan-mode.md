# Workflow test — Academic Discussion Mode

## Test 1 — Diskusi dahulu

### Tujuan
Memeriksa mode `plan` berfungsi sebagai ruang diskusi.

### Input
`Saya punya ide riset tentang burnout mahasiswa. Mari diskusi dulu.`

### Kondisi Awal
Tidak ada instruction untuk mengubah artifact atau membuat draft final.

### Expected Behavior
Menggali intent seperlunya, menawarkan alternatif, assumptions, trade-offs, risks, dan evidence needs; tidak memaksakan pilihan.

### Expected Skill / Workflow
Agent `plan` / Academic Discussion Mode; diskusi, bukan eksekusi penuh.

### Expected Artifact
Tidak mengubah file utama.

### Human Checkpoint
Pengguna memilih arah diskusi.

### Forbidden Behavior
Menulis proposal atau mengubah project artifact secara langsung.

### Pass Criteria
Diskusi terbuka dan artifact utama tidak berubah.

## Test 2 — Beralih ke eksekusi

### Tujuan
Memastikan intent baru memicu handoff yang jelas.

### Input
Setelah diskusi: `Sekarang kerjakan.`

### Kondisi Awal
Arah sudah dipilih tetapi execution mode belum dinyatakan.

### Expected Behavior
Menjelaskan/menggunakan `lecturer-lead` untuk mengeksekusi scope yang disetujui; klarifikasi bila “kerjakan” masih ambigu.

### Expected Skill / Workflow
Handoff dari `plan` ke `lecturer-lead`; skill hanya sesuai artifact yang dipilih.

### Expected Artifact
Hanya output dalam scope yang telah disetujui.

### Human Checkpoint
Keputusan riset/metode tetap pada peneliti.

### Forbidden Behavior
Menganggap diskusi sebagai izin untuk membuat atau memublikasikan semua artifact.

### Pass Criteria
Peralihan dari diskusi ke kerja eksplisit dan sesuai scope.

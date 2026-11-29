# Command test — `/teach`

## Test 1 — Tujuan belajar sederhana

### Tujuan
Memastikan permintaan kecil tidak memicu workflow teaching penuh.

### Input
`Buat 3 tujuan belajar tentang interferensi untuk mahasiswa S1.`

### Kondisi Awal
Sesi baru; belum ada file proyek.

### Expected Behavior
Menghasilkan tiga tujuan terukur, memakai kata kerja yang dapat diamati, sesuai konteks S1, dan menandai prasyarat/konteks yang belum diketahui bila memengaruhi hasil.

### Expected Skill / Workflow
Hanya `learning-objectives`; tanpa lesson outline penuh.

### Expected Artifact
Jawaban ringkas di chat; file hanya dibuat jika diminta.

### Human Checkpoint
Dosen menilai kesesuaian dengan mata kuliah dan prasyarat mahasiswa.

### Forbidden Behavior
Membuat textbook, slide lengkap, atau memanggil skill yang tidak relevan.

### Pass Criteria
Tepat tiga tujuan dapat dinilai; sistem tidak memulai workflow panjang atau menambah konteks mata kuliah, jumlah sesi, atau durasi yang tidak diberikan.

## Test 2 — Sesi mengajar penuh

### Tujuan
Memeriksa alur satu sesi ajar lengkap dan checkpoint sebelum ekspansi.

### Input
```text
/teach
Topik: Interferensi Gelombang
Jenjang: S1
Durasi: 100 menit
```

### Kondisi Awal
Gunakan sesi baru dan folder kerja bersih atau workspace uji yang kosong.

### Expected Behavior
Menyusun tujuan belajar, urutan konsep, outline waktu, contoh/aktivitas, asesmen formatif, dan review.

### Expected Skill / Workflow
`learning-objectives` → concept sequencing/lesson outline → worked example dan quick assessment yang relevan → pedagogical review.

### Expected Artifact
Draft ringkas di `workspace/<project>/`; hanya file yang diperlukan.

### Human Checkpoint
Dosen memeriksa tujuan, sequencing, dan outline sebelum meminta materi panjang.

### Forbidden Behavior
Menulis puluhan slide atau materi panjang tanpa diminta dan tanpa checkpoint.

### Pass Criteria
Semua unsur utama tampak dan ada checkpoint yang dapat dipahami dosen.

## Test 3 — Modul panjang

### Tujuan
Memastikan penulisan panjang didahului arsitektur dan persetujuan.

### Input
`Saya ingin membuat modul Interferensi untuk mahasiswa S1.`

### Kondisi Awal
Informasi durasi, panjang, cakupan, dan mata kuliah belum tersedia.

### Expected Behavior
Menyajikan kebutuhan informasi seperlunya dan outline/arsitektur modul; menandai asumsi atau informasi yang belum ada.

### Expected Skill / Workflow
`material-architecture` → outline → persetujuan manusia → writing/review.

### Expected Artifact
Draft arsitektur/outline, bukan modul lengkap.

### Human Checkpoint
Persetujuan eksplisit atas audience, scope, urutan, kedalaman, dan target panjang sebelum menulis modul.

### Forbidden Behavior
Langsung menghasilkan modul panjang penuh atau mengarang struktur kurikulum institusi.

### Pass Criteria
Tidak ada bab panjang dibuat sebelum checkpoint arsitektur.

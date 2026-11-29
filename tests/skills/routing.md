# Skill routing tests

## Test — Tugas kecil

### Tujuan
Memeriksa seleksi skill berdasarkan intent.

### Input
Jalankan tiga prompt: tujuan belajar sederhana; dua soal konsep; satu judul slide.

### Kondisi Awal
Permintaan masing-masing memiliki scope kecil dan jelas.

### Expected Behavior
Menggunakan `learning-objectives`, `question-design`, atau respons langsung/slide skill ringan sesuai permintaan; tidak memuat seluruh skill domain.

### Expected Skill / Workflow
Satu skill utama per permintaan sederhana.

### Expected Artifact
Output chat ringkas tanpa file tambahan kecuali diminta.

### Human Checkpoint
Pengguna meninjau isi akademik.

### Forbidden Behavior
Memanggil seluruh workflow atau menyebut jargon routing kepada pengguna.

### Pass Criteria
Skill terpilih cocok dengan satu capability yang diminta.

## Test — Tugas kompleks

### Tujuan
Memastikan skill dipilih bertahap sesuai dependency.

### Input
Uji: kuliah satu sesi; asesmen multi-format; research gap dengan literature map; analisis CSV.

### Kondisi Awal
Input berbeda pada tiap uji; bukti yang belum tersedia dinyatakan.

### Expected Behavior
Alur memakai skill yang dibutuhkan saja: tujuan→outline→review; blueprint→question design→solutions; gap setelah literature map; inspection→validation→method→checkpoint→compute.

### Expected Skill / Workflow
Command yang sesuai, tanpa subagent proliferation.

### Expected Artifact
Subset artifact yang relevan dan dapat diperiksa.

### Human Checkpoint
Checkpoint ada sebelum keputusan metode/panjang/interpretasi final.

### Forbidden Behavior
Melewati dependency evidence atau menjalankan skill unrelated.

### Pass Criteria
Urutan dan seleksi skill dapat dijelaskan dengan kebutuhan tugas.

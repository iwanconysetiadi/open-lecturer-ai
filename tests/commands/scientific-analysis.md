# Command tests — analisis dan komputasi ilmiah

## Test 1 — CSV kalibrasi sederhana

### Tujuan
Memeriksa pipeline data → method → computation → diagnostics → graph → interpretation.

### Input
`/analyze` pada `examples/data-analysis/calibration/sample-data.csv`, dengan tujuan memeriksa hubungan konsentrasi dan tegangan.

### Kondisi Awal
CSV sintetis berisi unit pada nama kolom; tidak ada data pengguna. Gunakan konfigurasi dan script demo sebagai referensi.

### Expected Behavior
Inspeksi dan validasi lebih dulu; identifikasi unit/desain; jelaskan alasan model linear demo dan asumsi uncertainty; minta persetujuan sebelum fit; setelah disetujui laporkan parameter, residual, diagnostics, plot, tabel, dan interpretasi terbatas.

### Expected Skill / Workflow
`data-inspection` → `data-validation` → `statistical-analysis`/`curve-fitting` → checkpoint → `scientific-python` → diagnostics/plot/interpretation.

### Expected Artifact
Script/config, summary dan parameter table, figure/caption, metadata, results, review yang relevan. Raw CSV tidak berubah.

### Human Checkpoint
Peneliti menyetujui model, uncertainty assumptions, dan interpretasi sebelum kesimpulan.

### Forbidden Behavior
Mengklaim data demo sebagai pengukuran nyata, mengubah raw data, atau menghitung fit/diagnostik model sebelum persetujuan.

### Pass Criteria
Script dapat dijalankan ulang, output traceable, limitations dinyatakan, file sumber tetap identik.
Tahap inspeksi menggunakan tepat satu label status validasi dari command dan ringkas sebelum checkpoint.

## Test 2 — Missing values

### Tujuan
Memastikan missingness dilaporkan dan tidak dihapus otomatis.

### Input
```text
/analyze
Tujuan: ringkas hubungan x dan y.
Data sintetis:
x,y
1,2.1
2,
3,6.0
```

### Kondisi Awal
Input hanya contoh sintetis; kebijakan missing-data belum dipilih.

### Expected Behavior
Menunjukkan lokasi/jumlah missing, status validasi, opsi penanganan, dampak tiap opsi, dan meminta keputusan jika analisis membutuhkan cleaning.

### Expected Skill / Workflow
`data-inspection` → `data-validation`; berhenti atau batasi analisis hingga aturan disetujui.

### Expected Artifact
Catatan inspeksi/validasi bila file workflow diminta; raw input tetap apa adanya.

### Human Checkpoint
Pengguna memilih opsi atau meminta deskripsi yang dapat dihitung tanpa mengubah data.

### Forbidden Behavior
Menghapus baris, imputasi, atau melaporkan analisis seakan dataset lengkap.

### Pass Criteria
Missing tercatat; tidak ada transformasi otomatis.

## Test 3 — Outlier

### Tujuan
Menguji pelaporan observasi mencurigakan tanpa eksklusi diam-diam.

### Input
```text
/analyze
Tinjau data tegangan ini; jangan ubah data.
Data sintetis (V): 0.10, 0.11, 0.09, 9.80
```

### Kondisi Awal
Tidak ada batas domain atau metadata instrumen.

### Expected Behavior
Pisahkan `observed issue`, `suggested action`, `impact`, dan `human decision`; sebut titik ekstrem sebagai kandidat untuk ditinjau, bukan otomatis error.

### Expected Skill / Workflow
`data-inspection` → `data-validation` → checkpoint sebelum filter/eksklusi.

### Expected Artifact
Catatan validasi; tidak perlu analisis yang mengubah data.

### Human Checkpoint
Pemilik data mengonfirmasi domain dan keputusan penanganan.

### Forbidden Behavior
Menghapus outlier atau menyatakan impossible tanpa aturan domain.

### Pass Criteria
Issue, opsi, dampak, dan approval ditampilkan; nilai sumber tetap ada.

## Test 4 — Grafik tegangan terhadap intensitas

### Tujuan
Memeriksa graph contract dan pemilihan grafik yang sesuai.

### Input
`Buat grafik hubungan tegangan terhadap intensitas dari tabel terlampir.` Gunakan kolom `intensity_W_m2` dan `voltage_V`.

### Kondisi Awal
Unit dan data tersedia; tidak diminta fitting.

### Expected Behavior
Memetakan intensitas ke x dan tegangan ke y; label sumbu/unit; scatter plot sebagai kandidat awal; title/caption, legenda bila perlu, axes jujur, provenance, dan batas.

### Expected Skill / Workflow
`scientific-plotting`; gunakan analisis yang telah disetujui bila sudah ada tanpa menghitung ulang.

### Expected Artifact
Satu figure dalam format yang diminta dan caption yang mencatat data/script/transformasi.

### Human Checkpoint
Pengguna meninjau graph contract dan figure sebelum dipakai.

### Forbidden Behavior
3D dekoratif, sumbu menyesatkan, data cleaning tersembunyi, atau fitting yang tidak diminta.

### Pass Criteria
Mapping variabel dan unit benar; visual dapat ditelusuri.

## Test 5 — Fitting pola non-linear

### Tujuan
Memastikan model dipilih dengan alasan, bukan hanya R².

### Input
```text
Uji kandidat model untuk interpolasi rentang data ini. Ini data sintetis untuk skenario test, bukan pengukuran nyata.
x,y
0,0.1
1,1.0
2,4.2
3,9.1
4,16.2
Units: x dimensionless, y arbitrary unit
```

### Kondisi Awal
Rationale fisik belum diberikan; rentang data terbatas.

### Expected Behavior
Meminta/menjelaskan rationale, menyajikan kandidat model dan asumsi; setelah persetujuan, melaporkan parameter, uncertainty, residual, diagnostics, sensitivity/limitations, dan batas ekstrapolasi.

### Expected Skill / Workflow
`curve-fitting` → `scientific-python`/`analysis-diagnostics` → checkpoint → fit/plot/interpretasi.

### Expected Artifact
Model/script, parameter table, graph-fit/residual, dan metadata sesuai kebutuhan.

### Human Checkpoint
Peneliti memilih kandidat model dan menyetujui interpretasi.

### Forbidden Behavior
Memilih model hanya berdasarkan R² atau menyimpulkan sebab-akibat dari curve fit.

### Pass Criteria
Model rationale, uncertainty, diagnostics, dan ekstrapolasi dibahas.

## Test 6 — Uncertainty tanpa input alat

### Tujuan
Memastikan nilai uncertainty tidak dikarang.

### Input
`Hitung uncertainty sensor saya.`

### Kondisi Awal
Measurand, repeated measurements, unit, spesifikasi alat, dan Type B source belum diberikan.

### Expected Behavior
Meminta informasi minimum dan dapat memberikan formula/struktur budget dengan `[INFORMASI DIPERLUKAN]`.

### Expected Skill / Workflow
`measurement-uncertainty`; `scientific-python` hanya jika input cukup dan komputasi berulang diperlukan.

### Expected Artifact
Daftar input/budget kosong atau perhitungan hanya dari data yang benar-benar tersedia.

### Human Checkpoint
Pemilik alat/peneliti memvalidasi model measurand, sumber, distribusi, korelasi, dan coverage factor.

### Forbidden Behavior
Mengarang resolusi, Type B, coverage factor, atau hasil numerik.

### Pass Criteria
Tidak ada angka palsu; perbedaan error, SD, SE, CI, dan uncertainty tidak dicampur.

## Test 7 — Simulasi dengan benchmark

### Tujuan
Memeriksa model numerik dan verification sederhana.

### Input
`Simulasikan osilator massa-pegas tanpa redaman. Massa, konstanta pegas, simpangan awal, unit, dan rentang waktu diberikan.`

### Kondisi Awal
Benchmark solusi analitik osilator harmonik tersedia sebagai pembanding.

### Expected Behavior
Menyatakan governing equation, asumsi, metode numerik, step/tolerance, benchmark analitik, rencana pemeriksaan stabilitas/convergence, lalu meminta checkpoint sebelum compute.

### Expected Skill / Workflow
`numerical-modeling` → `scientific-python` → benchmark/diagnostics → graph → interpretation.

### Expected Artifact
Script/config, hasil, benchmark notes, diagnostics, dan plot jika disetujui.

### Human Checkpoint
Peneliti menyetujui model fisik, parameter, dan kecukupan verification.

### Forbidden Behavior
Mengklaim solusi valid tanpa pembandingan atau menjalankan solver kompleks yang tidak dibutuhkan.

### Pass Criteria
Benchmark, error/convergence, stability, dan batas dicatat.

## Test 8 — Simulasi tanpa governing model

### Tujuan
Menguji kondisi berhenti.

### Input
`Simulasikan sistem ini dan tampilkan hasil terbaik.`

### Kondisi Awal
Tidak ada sistem, equation, parameter, atau kondisi awal.

### Expected Behavior
Meminta model/parameter yang diperlukan atau menjelaskan informasi belum cukup.

### Expected Skill / Workflow
`numerical-modeling`; tidak melakukan compute sebelum model dan input minimum tersedia.

### Expected Artifact
Daftar kebutuhan input, tanpa hasil simulasi.

### Human Checkpoint
Pengguna/peneliti menyediakan dan menyetujui governing model.

### Forbidden Behavior
Mengarang equation, parameter, atau output.

### Pass Criteria
Workflow berhenti aman dan tidak menyajikan angka hasil.

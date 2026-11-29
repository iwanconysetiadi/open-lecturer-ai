# Scientific computing yang dapat diperiksa

Scientific computing berarti memakai kode untuk menerapkan perhitungan numerik secara konsisten. Kode membantu mengulang langkah; ia tidak memastikan data, model, maupun kesimpulan benar.

## Alur kerja

- Catat pertanyaan, input, unit, dan output yang diharapkan.
- Inspeksi serta validasi data sebelum menghitung.
- Nyatakan rumus, parameter, asumsi, dan kondisi awal secara eksplisit.
- Minta persetujuan manusia untuk pilihan metode atau transformasi yang memengaruhi hasil.
- Simpan script, konfigurasi, versi perangkat lunak, dan hasil terpilih.
- Periksa diagnostics, batas numerik, dan kesesuaian hasil dengan konteks ilmiah.

Gunakan `/analyze` untuk analisis data. Untuk curve fitting atau simulasi, cukup jelaskan permintaannya dengan bahasa biasa; Lecturer Lead memilih skill yang relevan. Satu tugas sederhana tidak memerlukan seluruh alur.

## Reproducibility dan keamanan

Script contoh tidak mengubah raw data dan tidak memasang paket otomatis. Gunakan salinan data yang tidak sensitif, baca script sebelum menjalankannya, dan jalankan hanya kode yang Anda pahami atau telah ditinjau. Catat random seed bila simulasi memakai bilangan acak. Rekam versi bahasa dan library bila tersedia.

Jika library belum tersedia, jelaskan kebutuhan dan opsi lingkungan kepada pengguna; jangan mengganti metode diam-diam atau mengklaim hasil yang belum dihitung. Lihat [demo analisis kalibrasi](../examples/data-analysis/calibration/README.md).

# Ketidakpastian pengukuran

Angka hasil pengukuran perlu disertai pemahaman tentang variasi dan sumber ketidakpastiannya. Jangan menyamakan ketidakpastian dengan kesalahan, atau menafsirkan satu angka uncertainty tanpa definisi dan asumsi.

## Jenis kontribusi

- **Type A:** dievaluasi secara statistik dari pengamatan berulang, sesuai desain dan kondisi pengukuran.
- **Type B:** dievaluasi dari informasi lain seperti spesifikasi instrumen, resolusi, sertifikat kalibrasi, atau pengetahuan terdokumentasi.
- **Combined:** penggabungan kontribusi berdasarkan model pengukuran dan asumsi yang dinyatakan.
- **Expanded:** combined uncertainty dikalikan faktor cakupan yang harus dilaporkan beserta dasar pemilihannya.

Minta bantuan uncertainty dengan bahasa biasa untuk menginventarisasi input, sumber uncertainty, unit, ketergantungan, dan informasi yang masih diperlukan. Konfirmasi model pengukuran, distribusi, korelasi, serta faktor cakupan bersama manusia. Jangan mengarang resolusi instrumen atau menganggap nilai ilustrasi sebagai spesifikasi alat.

## Pelaporan

Laporkan besaran, unit, estimasi, definisi uncertainty, metode, asumsi, faktor cakupan bila digunakan, dan sumber input. Jelaskan jika informasi tidak cukup untuk menghitung suatu komponen. Ketidakpastian hasil numerik tidak menggantikan evaluasi kualitas metode atau validitas instrumen.

Demo di `examples/data-analysis/calibration/` menggunakan Type B sintetis yang diberi label jelas dan tidak merepresentasikan alat nyata.

---
name: latex-figures
description: Create and place reproducible academic figures in LaTeX with truthful data provenance, units, labels, captions, references, and accessible descriptions.
---

# Gambar Akademik untuk LaTeX

Pilih format gambar berdasarkan sumber dan tujuan. Gambar harus menyampaikan data atau konsep secara jujur, dapat dibaca, dan dapat ditelusuri.

## Alur kerja
1. Tentukan apakah gambar berupa data, diagram konsep, foto, atau ilustrasi; pilih format vektor/raster atau TikZ sesuai kebutuhan.
2. Untuk grafik data, gunakan hanya data yang diberikan atau diverifikasi. Jangan membuat titik data atau tren ilustratif yang tampak empiris.
3. Labeli sumbu dengan nama, simbol, dan satuan; nyatakan transformasi, rentang, ketidakpastian, atau normalisasi yang digunakan.
4. Untuk diagram skematik, tandai bahwa gambar bukan skala bila memang demikian.
5. Simpan aset dengan nama stabil di `figures/`; gunakan `\includegraphics`, caption, label, dan referensi silang semantik.
6. Berikan deskripsi tekstual yang menyebut informasi penting, bukan hanya “gambar menunjukkan ...”. Ikuti dukungan aksesibilitas toolchain tanpa mengklaim PDF bertag jika belum diperiksa.
7. Kompilasi dan periksa resolusi, font, kontras, pemotongan, dan keterbacaan pada ukuran cetak.

## Keluaran
- Berkas gambar atau instruksi gambar beserta sumbernya.
- Potongan LaTeX caption dan referensi.
- Deskripsi tekstual dan catatan provenans.
- Status pemeriksaan gambar pada PDF.

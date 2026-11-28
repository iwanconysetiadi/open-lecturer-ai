---
name: latex-table-provenance
description: Format, preserve, and audit academic tables in LaTeX, including units, rounding, source edition, uncertainty, and unverified cells. Use for scientific or steam tables.
---

# Tabel LaTeX dan Provenans Data

Tata tabel agar mudah dibaca tanpa mengubah atau melengkapi data yang tidak tersedia.

## Alur kerja
1. Catat asal setiap tabel dan data: sumber yang diberikan, halaman/tabel, edisi, tanggal akses bila relevan.
2. Cocokkan nilai yang ditranskripsi satu per satu dengan sumber. Jika sumber tidak tersedia, tandai data sebagai belum diverifikasi; jangan menebak.
3. Pastikan setiap kolom memiliki nama, simbol, dan satuan. Jelaskan satuan yang berlaku untuk seluruh tabel.
4. Pertahankan digit signifikan dan ketelitian sumber. Jangan menciptakan presisi tambahan.
5. Pilih `booktabs` untuk tabel akademik biasa; gunakan `longtable` untuk tabel multi-halaman hanya jika sesuai kebutuhan.
6. Berikan caption dan label semantik; rujuk sebagai `\ref`, bukan dengan nomor yang diketik manual.
7. Periksa lebar halaman, header berulang, pemenggalan baris, dan keterbacaan pada PDF.
8. Laporkan sel ambigu, hilang, atau berbeda dari sumber sebagai temuan, bukan memperbaikinya diam-diam.

## Keluaran
- Tabel LaTeX dan paket yang diperlukan.
- Catatan sumber/provenans per tabel.
- Daftar nilai yang sudah dan belum dicocokkan.
- Pemeriksaan satuan, pembulatan, dan tampilan PDF.

Nilai tabel uap, konstanta material, atau data mahasiswa tidak boleh dibuat untuk mengisi kekosongan.

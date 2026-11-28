---
name: latex-source-conversion
description: Convert Markdown or supplied teaching material into semantic LaTeX while preserving meaning, equations, units, tables, citations, provenance markers, and answer-key boundaries. Use for faithful source-to-LaTeX conversion.
---

# Konversi Materi Sumber ke LaTeX

Ubah materi yang diberikan menjadi sumber LaTeX yang bisa dibangun dan ditinjau. Jangan meringkas atau memperbaiki substansi secara diam-diam.

## Masukan
- Berkas sumber atau teks yang ditempelkan.
- Jenis dokumen, audiens, bahasa, template kampus, dan engine jika diketahui.
- Berkas gambar, daftar pustaka, data tabel, serta bagian yang harus dirahasiakan.

## Alur kerja
1. Baca seluruh sumber dan catat judul, urutan, persamaan, satuan, tabel, sitasi, label provenans, latihan, dan kunci jawaban.
2. Pertahankan semua klaim, angka, tingkat kepastian, dan batasan sumber. Jangan menambahkan fakta, sumber, atau angka.
3. Gunakan struktur LaTeX semantik (`\section`, `\label`, `\ref`, daftar, tabel) dan bukan spasi manual.
4. Pindahkan persamaan ke lingkungan `amsmath`; pertahankan definisi simbol, tanda desimal, asumsi, dan satuan.
5. Untuk tabel lebar, pilih pemenggalan atau tata letak yang tetap terbaca; jangan mengubah isi sel. Tandai nilai yang perlu verifikasi.
6. Pertahankan penanda sumber dan catatan ketidakpastian hingga dosen menyetujui penghapusannya.
7. Pisahkan kunci dosen dari berkas mahasiswa dan catat pemisahan tersebut.
8. Buat proyek minimal yang cocok dengan engine dan template. Jangan menambahkan paket tanpa kebutuhan.
9. Bila toolchain tersedia, kompilasi dan inspeksi log. Bila tidak, berikan perintah build yang tepat dan nyatakan PDF belum dibangun.

## Serah terima
Berikan struktur berkas, daftar transformasi yang dilakukan, bagian sumber yang belum dapat dipetakan dengan yakin, perintah build, dan daftar cek dosen. Jangan menyebut hasil “setia” sebelum isi sumber dan hasil dibandingkan.

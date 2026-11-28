# Membuat PDF LaTeX dari Diktat Termodinamika

## Tujuan
Mengubah satu bab diktat termodinamika menjadi PDF yang rapi sambil menjaga persamaan, tabel, satuan, dan tanda sumber.

## Siapkan

- Pasang distribusi LaTeX (misalnya TeX Live atau MiKTeX) dan `latexmk`.
- Buka proyek ini di OpenCode Desktop.
- Mulai dengan satu file bab Markdown agar perubahan lebih mudah diperiksa.
- Siapkan edisi dan tabel sumber resmi jika bab memakai data tabel uap.

## Coba

Kirim prompt ini dan lampirkan berkas bab:

```text
/create-latex-pdf
Dokumen: satu bab diktat Termodinamika untuk mahasiswa S1 Teknik Fisika
Bahasa: Indonesia
Engine: xelatex
Sumber: file Markdown yang saya lampirkan
Pertahankan persamaan, simbol, satuan, tabel, label provenans, dan penanda verifikasi.
Jangan mengarang sitasi atau angka tabel. Laporkan bagian yang berisiko berubah saat konversi.
Pisahkan kunci jawaban dosen dari materi mahasiswa bila keduanya ada di sumber.
```

## Buat PDF

OpenCode seharusnya menghasilkan berkas `main.tex` dan berkas pendukung. Di terminal, buka folder yang berisi `main.tex`, lalu jalankan:

```text
latexmk -xelatex main.tex
```

Opsi `-xelatex` meminta `latexmk` memakai XeLaTeX. Lihat [panduan `latexmk`](https://tug.ctan.org/support/latexmk/latexmk.pdf) jika perlu. Jika perintah gagal, salin pesan galat pertama ke OpenCode dan minta bantuan memperbaiki proyek LaTeX; jangan mengubah angka atau isi ilmiah hanya untuk menghilangkan galat.

## Periksa hasil

- Persamaan, simbol Yunani, subskrip, dan satuan tampil benar.
- Tabel tidak terpotong dan satuan setiap kolom terlihat.
- Penanda seperti `[Bersumber*]` atau `[Tabel‡]` tetap ada sampai sumbernya diverifikasi.
- Kunci jawaban tidak tercampur ke versi untuk mahasiswa.
- Nomor bab dan rujukan antar-bab konsisten.
- Tidak ada sitasi baru yang dibuat oleh AI.

Contoh tabel pada diktat termodinamika harus dicocokkan dengan edisi referensi yang benar sebelum dipakai mengajar atau menilai. PDF yang berhasil dibangun belum berarti isi ilmiahnya sudah tervalidasi.

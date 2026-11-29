# Contoh jalur ekspor

`source.md` adalah contoh source teks dan `main.tex` menunjukkan gaya LaTeX untuk materi ajar A4. Keduanya disimpan terpisah agar source awal tetap tersedia dan layout LaTeX dapat diedit.

## Gaya dokumen

Contoh menggunakan kelas `article` A4 11 pt, Bahasa Indonesia, Latin Modern, margin 2,5 cm (atas dan bawah 2,6 cm), halaman judul, abstrak/ringkasan, tabel metadata, daftar isi, header/footer, dan section bernomor. Preamble juga menyiapkan persamaan, tabel, gambar, daftar, dan diagram TikZ yang dapat dipakai bila dibutuhkan.

Ganti placeholder metadata dan ringkasan hanya dengan informasi yang diberikan atau diverifikasi. Bagian yang tidak relevan boleh dihapus. Contoh ini hanya memuat materi ilustratif, bukan isi dari naskah tertentu.

Format memakai `inputenc`, `fontenc`, dan `lmodern`; periksa paket yang tersedia dan gunakan `pdflatex` bila kompatibel. Folder contoh ini tidak menyertakan PDF hasil compile, jadi compile dan visual QA belum dilakukan. DOCX hanya target opsional bila diminta.

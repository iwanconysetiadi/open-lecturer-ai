# Contoh jalur ekspor

`source.md` adalah contoh source teks dan `main.tex` menunjukkan source LaTeX untuk layout buku ModernBasicBook. Keduanya disimpan terpisah agar source awal tetap tersedia dan layout LaTeX dapat diedit.

## Menyiapkan template

Unduh atau clone folder [ModernBasicBook](https://github.com/mkeet/BookTemplates/tree/main/ModernBasicBook) dari upstream, lalu letakkan `main.tex` dan materi Anda di folder kerja yang sama dengan `modernsimple.cls`, `uarial.sty`, dan file pendukung template. Contoh ini memakai struktur `frontmatter`, `mainmatter`, chapter, dan `backmatter` dari kelas buku tersebut.

ModernBasicBook dilisensikan dengan CC BY-NC-SA 3.0. Pertahankan atribusi dan ketentuan lisensi untuk file template yang digunakan atau dimodifikasi; naskah yang Anda tulis tetap milik Anda. Lihat [README dan lisensi upstream](https://github.com/mkeet/BookTemplates/tree/main/ModernBasicBook).

Gunakan engine yang kompatibel dengan versi template serta paket yang tersedia (template upstream memakai susunan LaTeX klasik). Periksa instruksi compile upstream dan ketersediaan engine; jangan berasumsi bahwa XeLaTeX atau LuaLaTeX otomatis cocok. Folder contoh ini tidak menyertakan file kelas upstream maupun PDF hasil compile, jadi compile dan visual QA belum dilakukan. DOCX hanya target opsional bila diminta.

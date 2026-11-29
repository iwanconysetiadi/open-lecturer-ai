# 17 — Menyiapkan ekspor dokumen

Simpan naskah utama sebagai Markdown (`.md`): ringan, mudah dibaca dan diedit, serta dapat dikonversi. LaTeX, DOCX, dan PDF adalah format keluaran, bukan satu-satunya source.

## Pilih format

- **Markdown:** source yang mudah diubah.
- **LaTeX:** cocok untuk diktat/buku panjang dan persamaan teknis.
- **DOCX:** cocok untuk proposal, laporan, atau template institusi yang akan diedit lagi.
- **PDF:** format distribusi/baca; bukan source untuk revisi berikutnya.

Di percakapan OpenCode, sebutkan file dan satu format:

```text
/export
Source: workspace/optika/handout.md
Format: DOCX
```

`/export` memeriksa struktur dan menyiapkan format yang diminta. DOCX/PDF/LaTeX dapat memerlukan aplikasi konversi yang sudah terpasang. Starter tidak memasang dependency. Jika aplikasi yang diperlukan tidak tersedia, OpenCode akan menjelaskan pilihan yang bisa dilakukan; ia tidak boleh mengaku file berhasil dibuat.

Setelah konversi, buka/lihat hasil dan periksa layout: overflow, persamaan, tabel, caption/figur, heading, halaman kosong, nomor halaman, bibliography, dan keterbacaan. Konversi sukses belum tentu tampil baik. Untuk PDF/DOCX, visual QA diperlukan; actual page count hanya diketahui dari file yang dirender. Periksa artifact final sebelum membagikan atau memublikasikan.

Contoh source Markdown kecil ada di `examples/export/README.md`. LaTeX dapat memakai `main.tex`, section terpisah, `figures/`, atau `.bib` hanya bila panjang/kebutuhan dokumen memerlukannya.

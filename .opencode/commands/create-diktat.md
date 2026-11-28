---
description: Susun catatan kuliah atau naskah diktat lengkap sesuai audiens dan tujuan pembelajaran
agent: teaching-assistant
---

Buat materi pengajaran berdasarkan topik dan konteks mata kuliah yang tersedia. Gunakan @learning-objectives dan @lecture-notes. Untuk klaim teknis dan kuantitatif, gunakan @scientific-validation.

Tentukan bentuk dari permintaan:
- Jika diminta ringkasan/catatan kuliah, hasilkan catatan yang terstruktur dan cukup untuk kebutuhan itu.
- Jika diminta diktat lengkap, seperti buku, PDF siap produksi, atau materi siap disebarkan, hasilkan naskah lengkap dan PDF final melalui @latex-pdf, bukan outline atau pratinjau.

Gunakan asumsi umum yang masuk akal jika rincian non-kritis tidak ada; sebutkan asumsi secara ringkas pada naskah hanya jika membantu pembaca. Jangan mengarang sumber, data, identitas penulis/institusi, capaian resmi, atau aturan penilaian. Referensi harus nyata dan dapat diperiksa.

Untuk versi mahasiswa, serahkan materi yang utuh tanpa label pratinjau/draf, placeholder, catatan editorial/dosen, checklist internal, atau kunci jawaban pengajar. Jika kunci jawaban diperlukan, buat sebagai berkas pengajar terpisah.

## Contoh prompt

```text
/create-diktat
Topik: Sifat zat murni, tabel uap, dan model gas ideal
Audiens: Mahasiswa tahun kedua Teknik
Keluaran: Diktat PDF lengkap yang siap dibagikan
Sumber: NISTIR 5078 dan formulasi IAPWS
```

## Pemeriksaan sebelum serah terima

- Tujuan, urutan konsep, isi, contoh, dan latihan saling selaras.
- Simbol, asumsi, dan satuan konsisten; perhitungan dan rujukan telah diperiksa.
- Jika diminta PDF: bangun ulang, periksa log, teks, font, navigasi, tabel, diagram, serta tata letak tiap halaman.
- Serahkan berkas final, sumber yang dapat dibangun ulang, dan perintah build.

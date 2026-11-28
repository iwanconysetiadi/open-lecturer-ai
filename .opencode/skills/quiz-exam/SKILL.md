---
name: quiz-exam
description: Rancang kuis, ujian tengah semester, ujian akhir, bank soal, dan kisi-kisi yang selaras dengan capaian pembelajaran dan level kognitif. Gunakan untuk soal, kisi-kisi, dan butir asesmen beserta kunci jawaban dan penskoran.
---

# Desain Kuis dan Ujian

Rancang asesmen yang mengambil sampel capaian yang dituju pada level kognitif yang dituju.

## Masukan
- Capaian dan level kognitif yang akan diases.
- Bobot topik, durasi, jenis butir, dan alat bantu yang diizinkan.
- Kebijakan penskoran dan apakah butir berupa pilihan (selected response) atau jawaban uraian (constructed response).

## Alur Kerja
1. Daftar capaian dan level kognitif sasaran.
2. Susun kisi-kisi: topik menurut level kognitif menurut bobot butir.
3. Pilih jenis dan jumlah butir yang sesuai durasi.
4. Tulis butir dengan pokok soal yang jelas, data lengkap, dan satu jawaban yang dapat dipertanggungjawabkan.
5. Sediakan kunci jawaban, aturan penskoran, dan panduan skor parsial.
6. Tinjau dari sisi ambiguitas, bias, kebocoran jawaban, dan kelayakan penyelesaian.
7. Pisahkan butir untuk mahasiswa dari catatan dosen.

## Template Keluaran
```text
Blueprint
| Topic | Cognitive level | Items | Weight |
| --- | --- | --- | --- |

Items
1. Stem ...
   Answer: ...
   Scoring: ...

Review checklist:
```

## Daftar Periksa Mutu
- [ ] Bobot kisi-kisi sesuai dengan rencana mata kuliah.
- [ ] Setiap butir terpetakan ke capaian dan level kognitif.
- [ ] Data dan asumsi yang diperlukan untuk menyelesaikan butir sudah lengkap.
- [ ] Kunci jawaban benar dan tidak ambigu.
- [ ] Durasi realistis untuk jumlah butir.

## Pola yang Harus Dihindari
- Pertanyaan jebakan yang menguji kemampuan membaca, bukan capaian.
- Butir dengan lebih dari satu jawaban yang dapat dipertanggungjawabkan.
- Kebocoran jawaban antar butir.
- Level kognitif lebih rendah daripada capaian yang dinyatakan.

## Serah Terima
Teruskan ke `assessment-rubric` untuk konsistensi penskoran dan ke `scientific-validation` untuk kebenaran teknis.

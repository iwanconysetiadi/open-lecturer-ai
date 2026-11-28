---
name: quiz-exam
description: Rancang kuis, ujian tengah semester, ujian akhir, bank soal, dan kisi-kisi yang selaras dengan capaian pembelajaran dan level kognitif. Gunakan untuk soal, kisi-kisi, dan butir asesmen beserta kunci jawaban dan penskoran.
---

# Desain Kuis dan Ujian

Rancang asesmen yang mengambil sampel capaian yang dituju pada level kognitif yang dituju, dengan bukti yang cukup untuk keputusan yang adil.

## Kerangka Keilmuan
- Gunakan kisi-kisi (test blueprint): konten menurut level kognitif menurut bobot butir, diturunkan dari capaian.
- Ikuti standar penulisan butir: pokok soal jelas, satu jawaban terbaik, pengecoh masuk akal, dan tidak ada petunjuk gramatikal.
- Pilih format sesuai konstruk: pilihan ganda untuk cakupan luas dan efisiensi, uraian untuk penalaran, sintesis, dan komunikasi teknis.
- Kendalikan keadilan: bahasa aksesibel, konteks tidak bias, dan tidak bergantung pada pengetahuan di luar capaian.
- Pastikan keandalan: cukup butir per konstruk dan hindari butir yang saling bergantung kecuali memang disengaja.
- Rencanakan penskoran: kunci jawaban, aturan skor parsial, dan rubrik untuk butir uraian.
- Jaga keamanan butir dan cegah kebocoran jawaban antarbutir.

## Masukan
- Capaian dan level kognitif yang akan diases.
- Bobot topik, durasi, jenis butir, dan alat bantu yang diizinkan.
- Kebijakan penskoran dan apakah butir berupa pilihan (selected response) atau jawaban uraian (constructed response).
- Data uji coba butir sebelumnya, bila tersedia.

## Alur Kerja
1. Daftar capaian dan level kognitif sasaran.
2. Susun kisi-kisi: topik menurut level kognitif menurut bobot butir.
3. Pilih jenis dan jumlah butir yang sesuai durasi dan konstruk.
4. Tulis butir dengan pokok soal yang jelas, data lengkap, dan satu jawaban yang dapat dipertanggungjawabkan.
5. Buat pengecoh yang masuk akal dan mencerminkan miskonsepsi umum.
6. Sediakan kunci jawaban, aturan penskoran, dan panduan skor parsial.
7. Tinjau dari sisi ambiguitas, bias, kebocoran jawaban, dan kelayakan penyelesaian.
8. Uji waktu dan, bila memungkinkan, uji coba butir untuk melihat tingkat kesulitan dan daya beda.
9. Pisahkan butir untuk mahasiswa dari catatan dosen.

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
- Coverage against blueprint
- Key verified
- Distractors plausible
- Time estimate
- Fairness and accessibility
```

## Standar Mutu Ahli
- [ ] Bobot kisi-kisi sesuai dengan rencana mata kuliah.
- [ ] Setiap butir terpetakan ke capaian dan level kognitif.
- [ ] Data dan asumsi yang diperlukan untuk menyelesaikan butir sudah lengkap.
- [ ] Kunci jawaban benar dan tidak ambigu.
- [ ] Pengecoh masuk akal dan tidak menyesatkan secara tidak adil.
- [ ] Durasi realistis untuk jumlah butir.
- [ ] Tidak ada kebocoran jawaban antarbutir.
- [ ] Bahasa butir aksesibel dan tidak bias.

## Pertimbangan Profesional dan Trade-off
- Cakupan versus kedalaman: banyak butir dangkal mengukur cakupan; sedikit butir mendalam mengukur penalaran.
- Jumlah butir versus waktu: menambah butir meningkatkan keandalan tetapi menurunkan kelayakan.
- Pilihan ganda versus uraian: pilihan ganda efisien dan objektif; uraian lebih sahih untuk penalaran kompleks.
- Buku terbuka versus tertutup: buku terbuka lebih autentik tetapi menuntut butir yang menguji penerapan, bukan pencarian.
- Tingkat kesulitan versus daya beda: butir terlalu mudah atau terlalu sulit tidak membedakan kemampuan.

## Mode Kegagalan
- Pertanyaan jebakan yang menguji kemampuan membaca, bukan capaian.
- Butir dengan lebih dari satu jawaban yang dapat dipertanggungjawabkan.
- Kebocoran jawaban antar butir.
- Level kognitif lebih rendah daripada capaian yang dinyatakan.
- Data atau asumsi yang diperlukan tidak lengkap.
- Durasi tidak realistis sehingga butir terakhir tidak pernah dikerjakan.
- Kunci jawaban salah atau skor parsial tidak konsisten.

## Protokol Tinjauan
- Audit butir terhadap kisi-kisi dan capaian.
- Verifikasi kunci secara independen dan pemeriksaan skor parsial.
- Uji coba butir dan analisis kesulitan serta daya beda bila data tersedia.
- Tinjauan keadilan, bias, dan aksesibilitas bahasa.
- Uji waktu terhadap durasi sesi.

## Serah Terima
Teruskan ke `assessment-rubric` untuk konsistensi penskoran dan ke `scientific-validation` untuk kebenaran teknis.

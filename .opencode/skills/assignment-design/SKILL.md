---
name: assignment-design
description: Rancang tugas, proyek, pekerjaan rumah, studi kasus, atau set soal perkuliahan yang selaras dengan capaian pembelajaran. Gunakan ketika dosen meminta pembuatan tugas, kerja proyek, latihan analitis, atau pekerjaan mandiri di rumah.
---

# Desain Tugas

Rancang tugas yang menghasilkan bukti sahih atas capaian pembelajaran yang dituju, bukan sekadar pertanyaan yang tampak masuk akal.

## Kerangka Keilmuan
- Terapkan constructive alignment (keselarasan konstruktif): tugas harus memicu kinerja yang menjadi bukti langsung capaian, bukan proksi yang mudah dinilai.
- Gunakan asesmen autentik: konteks, data, dan kendala yang menyerupai praktik disiplin, dengan tuntutan transfer.
- Kalibrasi beban kerja terhadap SKS dan jam belajar mahasiswa; nyatakan asumsi waktunya.
- Rancang transparansi tugas (tujuan, langkah, kriteria, contoh mutu) agar mahasiswa dari latar berbeda menafsirkan tuntutan secara setara.
- Rancang integritas ke dalam tugas (data unik, konteks lokal, refleksi proses) alih-alih mengandalkan pengawasan.
- Terapkan scaffolding yang memudar: panduan rinci untuk pemula, kebebasan lebih untuk mahasiswa lanjut.

## Masukan
- Capaian yang dituju dan level kognitif.
- Alokasi waktu, format individu atau kelompok, dan sumber daya yang diizinkan.
- Luaran (deliverable), aturan pengumpulan, kebijakan penggunaan AI, dan batasan integritas akademik.
- Pengetahuan awal mahasiswa dan kebutuhan aksesibilitas.

## Alur Kerja
1. Identifikasi capaian, level, alokasi waktu, format, dan sumber daya yang diizinkan.
2. Tentukan bukti kinerja yang paling langsung menunjukkan capaian tersebut.
3. Pilih jenis tugas yang autentik: penurunan, analisis, desain, kritik, analisis data, studi kasus, atau sintesis.
4. Tetapkan konteks, data, batasan, luaran, dan bukti penilaian.
5. Susun progresi kesulitan dan perkirakan waktu penyelesaian; buang langkah yang tidak menambah bukti.
6. Rancang akuntabilitas individual untuk kerja kelompok.
7. Sediakan panduan solusi untuk dosen secara terpisah dari ringkasan tugas untuk mahasiswa.
8. Uji kejelasan dengan pembaca yang belum mengenal topik.
9. Panggil `assessment-rubric` untuk kriteria penilaian.

## Template Keluaran
```text
Student brief
- Context and purpose
- Intended outcomes and evidence required
- Task and deliverables
- Constraints, allowed resources, and AI policy
- Submission, timeline, and integrity rules
- Accessibility accommodations

Instructor note
- Outcome mapping and cognitive demand
- Time estimate and workload rationale
- Solution approach and expected answer features
- Common errors and misconceptions
- Rubric link and weighting
```

## Standar Mutu Ahli
- [ ] Setiap tugas terpetakan ke capaian dan bukti kinerja yang dinyatakan.
- [ ] Tuntutan kognitif sesuai level mata kuliah, tidak dinaikkan atau diturunkan tanpa alasan.
- [ ] Beban kerja realistis terhadap SKS dan diuji dengan perkiraan waktu.
- [ ] Rumusan lengkap, tidak ambigu, dan dapat dikerjakan tanpa bertanya ulang.
- [ ] Kriteria penilaian transparan dan tersedia sebelum pengerjaan.
- [ ] Kebijakan penggunaan AI dan sumber daya dinyatakan eksplisit.
- [ ] Kerja kelompok memiliki akuntabilitas individual.
- [ ] Materi mahasiswa dan dosen dipisahkan.

## Pertimbangan Profesional dan Trade-off
- Autentik versus layak: konteks nyata menambah transfer tetapi menambah waktu dan ketidakpastian.
- Individu versus kelompok: kelompok mengembangkan kolaborasi tetapi menyulitkan atribusi kontribusi.
- Terbuka versus terstruktur: kebebasan menumbuhkan penalaran, tetapi meningkatkan variasi tafsir.
- Cakupan versus kedalaman: lebih sedikit tugas yang dinilai mendalam biasanya memberi bukti lebih sahih.
- Penggunaan AI: izinkan bila menjadi kompetensi; larang dengan alasan yang dapat diajarkan, bukan sekadar deteksi.

## Mode Kegagalan
- Pertanyaan hafalan padahal capaian menuntut analisis atau desain.
- Luaran ambigu yang tidak dapat dinilai secara konsisten.
- Asumsi tersembunyi, data hilang, atau kendala yang baru muncul saat pengerjaan.
- Solusi atau petunjuk kunci terselip di ringkasan mahasiswa.
- Tugas yang mustahil diselesaikan dalam alokasi waktu.
- Kerja kelompok tanpa cara menilai kontribusi individu.
- Klaim capaian yang tidak didukung bukti yang diminta.

## Protokol Tinjauan
- Penelusuran kognitif oleh pembaca yang belum mengenal topik.
- Uji waktu atau perkiraan beban oleh dosen lain.
- Audit keselarasan tugas–rubrik–capaian.
- Pemeriksaan integritas: kebocoran jawaban, data, dan kebijakan AI.

## Serah Terima
Pasangkan dengan `assessment-rubric`, teruskan butir teknis ke `quiz-exam` bila relevan, dan wajibkan `scientific-validation` untuk data atau klaim teknis sebelum dirilis.

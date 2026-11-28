---
description: Rancang kisi-kisi kuis atau ujian dengan butir soal yang selaras dan kunci jawaban
agent: assessment-designer
---

Gunakan @learning-objectives, @quiz-exam, dan @assessment-rubric. Hasilkan kisi-kisi, butir soal dengan kunci jawaban dan penskoran, serta daftar periksa tinjauan. Pisahkan butir soal untuk mahasiswa dari catatan dosen.

## Contoh prompt
```text
/create-quiz
Outcome: analyze a first-order RC transient response
Cognitive levels: apply and analyze
Duration: 60 minutes
Format: 5 multiple choice, 2 constructed response
```

## Keluaran yang diharapkan
- Kisi-kisi yang memetakan topik, level kognitif, jumlah butir, dan bobot.
- Butir soal dengan rumusan yang tidak ambigu, data lengkap, dan kunci jawaban.
- Aturan penskoran dan daftar periksa tinjauan.

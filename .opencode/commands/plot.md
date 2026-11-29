---
description: Membuat grafik ilmiah yang menjawab pertanyaan dan dapat ditelusuri ke data serta script.
agent: lecturer-lead
---

Bantu saya membuat atau meninjau grafik ilmiah ini: $ARGUMENTS

Gunakan `scientific-plotting`. Jika intent jelas dan data tersedia, lanjut tanpa menanyakan ulang. Tentukan **question**, x/y variables, units, comparison, uncertainty, plot type, dan alasan. Periksa data/source dan transformation yang sudah ada; jangan menjalankan ulang analisis jika artifact persetujuan dapat dipakai.

Pilih tipe grafik sesuai data: line, scatter, error bar, histogram, bar bila tepat, calibration, residual, time-series, parameter sweep, atau comparison. Sertakan labels/units, caption/title, scale dan limits yang jujur, legend bila perlu, uncertainty jika tersedia. Hindari 3D dekoratif, axis truncation misleading, menutupi uncertainty, atau seri terlalu banyak.

Jangan membersihkan/mengubah data diam-diam. Simpan hanya format yang diminta dan caption `figXX-caption.md`; rekam source data, script, transformation, parameter, dan batas. Untuk publication quality, tanyakan dimensi/format hanya jika belum diberikan. Manusia meninjau grafik sebelum dipakai.

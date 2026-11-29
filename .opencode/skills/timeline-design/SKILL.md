---
name: timeline-design
description: Menyusun timeline proposal berdasarkan dependencies, durasi, milestone, dan buffer.
---

## Purpose
Menyusun urutan waktu yang masuk akal, bukan membagi pekerjaan rata per bulan.

## When to use
Setelah work packages dan batas waktu/call tersedia.

## Input requirements
Perlu durasi proyek, WP, dependencies, kalender/call, ketersediaan fasilitas/partisipan, dan batas waktu kritis.

## Decision logic
Perhitungkan dependency, lead time, approval etik/pengadaan, rekrutmen, pengumpulan/analisis data, iterasi, dan buffer. Nyatakan asumsi durasi; jangan mengarang kapasitas tim.

## Workflow
1. Urutkan kegiatan menurut dependency.
2. Tandai jalur kritis, overlap yang aman, milestone, dan buffer.
3. Uji apakah deliverables tercapai sebelum tenggat.
4. Tandai durasi yang membutuhkan konfirmasi.

## Quality checks
Tidak ada kegiatan dimulai sebelum prasyarat; buffer dan review tercakup; milestone observable.

## Failure / stop conditions
Jika tenggat, resources, atau approval time tidak diketahui, berikan struktur relatif dan label `[ASUMSI]`.

## Output contract
`timeline.md`: tabel waktu/WP/dependency/milestone/asumsi.

## Human checkpoint
Tim dan pemberi dana/institusi mengonfirmasi kalender dan estimasi.

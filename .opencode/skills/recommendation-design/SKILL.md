---
name: recommendation-design
description: Menyusun rekomendasi laporan yang actionable, proporsional, dan tertaut ke evidence.
---

## Purpose
Mengubah findings yang disetujui menjadi opsi tindakan yang sesuai cakupan.

## When to use
Setelah findings dan limitations tersedia.

## Input requirements
Perlu findings/evidence, audience/pemilik tindakan, constraints, dan horizon keputusan.

## Decision logic
Setiap rekomendasi harus terkait temuan, menyebut tindakan/pemilik atau target bila diketahui, kelayakan, ketidakpastian, dan indikator follow-up. Jangan melebihi scope data atau menyatakan sebab tanpa desain pendukung.

## Workflow
1. Petakan finding ke implikasi yang layak.
2. Susun tindakan spesifik dan proporsional.
3. Tandai prasyarat, risiko, owner, dan kebutuhan bukti lanjutan.
4. Pisahkan rekomendasi dari hasil dan opini.

## Quality checks
Tiap rekomendasi memiliki basis yang dapat ditelusuri; actionable dan sesuai otoritas penerima.

## Failure / stop conditions
Jika evidence belum cukup untuk tindakan, rekomendasikan pengumpulan/validasi bukti, bukan intervensi.

## Output contract
`recommendations.md`: action, evidence basis, owner/audience, feasibility, risk, uncertainty, follow-up.

## Human checkpoint
Pemilik laporan memutuskan rekomendasi yang diterima dan sumber daya/otoritasnya.

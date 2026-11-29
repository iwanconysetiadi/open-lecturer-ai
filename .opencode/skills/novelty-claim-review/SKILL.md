---
name: novelty-claim-review
description: Menguji klaim kebaruan proposal agar tidak lebih kuat daripada cakupan bukti literatur.
---

## Purpose
Meninjau jenis dan kekuatan kontribusi yang diklaim berdasarkan peta literatur yang tersedia.

## When to use
Saat proposal menyatakan novelty, originality, first, atau kontribusi baru.

## Input requirements
Perlu klaim persis, research question, literature map/sumber, cakupan dan tanggal pencarian, serta kontribusi pembanding.

## Decision logic
Tanyakan bukti apa yang mendukung; apakah kebaruan pada teori, metode, konteks, data, pengukuran, validasi, atau implementasi; apakah hanya aplikasi lama pada domain baru; dan apakah klaim terlalu luas. Tanpa verifikasi memadai gunakan `[NOVELTY REQUIRES LITERATURE VERIFICATION]`.

## Workflow
1. Pecah klaim novelty menjadi proposisi yang dapat dibandingkan.
2. Cocokkan tiap proposisi dengan sumber dalam cakupan yang dinyatakan.
3. Usulkan redaksi lebih sempit dan jenis kontribusi yang dapat dipertahankan.
4. Daftarkan pencarian/verifikasi yang masih diperlukan.

## Quality checks
Tidak menyimpulkan “pertama” dari pencarian terbatas; bedakan novelty konteks dari novelty konsep/metode.

## Failure / stop conditions
Tanpa literature map, hentikan validasi dan beri status requires verification.

## Output contract
Bagian `novelty.md`: klaim, jenis, evidence, risiko overclaim, redaksi bersyarat, dan status verifikasi.

## Human checkpoint
Peneliti dan pembimbing menyetujui klaim kontribusi setelah pencarian literatur memadai.

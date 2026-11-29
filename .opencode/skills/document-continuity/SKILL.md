---
name: document-continuity
description: Mengaudit konsistensi terminology, notation, aims, methods, results, references, dan claims lintas dokumen panjang.
---

## Purpose
Menemukan kontradiksi dan drift antarbagian tanpa membaca ulang seluruh project yang tidak relevan.

## When to use
Untuk proposal, report, manuscript, atau modul panjang setelah bagian-bagian utama tersedia.

## Input requirements
Gunakan PROJECT.md, section summaries, convention/decision ledgers, serta hanya bagian yang saling terkait.

## Decision logic
Bandingkan research objectives, pertanyaan, terminology, notation, methods, results, limitations, conclusions, internal references, dan repeated claims. Bedakan inkonsistensi nyata dari perubahan yang sengaja diputuskan.

## Workflow
1. Ambil ringkasan proyek dan daftar section yang berubah.
2. Pilih bagian yang memiliki dependency.
3. Catat pasangan lokasi, jenis mismatch, dampak, dan usulan.
4. Perbarui continuity summary dan cek ulang hanya setelah revisi terkait.

## Quality checks
Setiap temuan punya lokasi kedua sisi; ledger/PROJECT.md dipakai; tidak melakukan full rewrite.

## Failure / stop conditions
Jika versi file atau keputusan tidak jelas, minta konfirmasi dan hindari menyatakan kontradiksi.

## Output contract
`continuity-review.md`: checked scope, terminology/notational decisions, mismatches, cross-references, open items.

## Human checkpoint
Penulis memutuskan apakah perubahan adalah error atau keputusan substantif yang disengaja.

---
name: scientific-argumentation
description: Memperjelas struktur argumen ilmiah dan hubungan alasan, evidence, warrant, serta batas klaim.
---

## Purpose
Membantu pembaca mengikuti mengapa evidence mendukung klaim tertentu.

## When to use
Saat argumen artikel/proposal terasa meloncat, berulang, atau klaim tidak diikuti alasan.

## Input requirements
Gunakan draft, research question, claims, evidence, intended audience, dan batas disiplin bila tersedia.

## Decision logic
Petakan claim→reason/warrant→evidence→counterargument/limitation. Pisahkan fakta sumber, inferensi penulis, dan kesimpulan. Jangan menambah data atau menaikkan kepastian.

## Workflow
1. Tandai klaim utama dan struktur dukungannya.
2. Temukan lompatan logika, alternatif, atau bukti yang hilang.
3. Sarankan urutan argumen dan redaksi transisi.
4. Batasi kesimpulan menurut evidence.

## Quality checks
Setiap klaim besar punya alasan dan dukungan; counterevidence relevan tidak disembunyikan.

## Failure / stop conditions
Jika evidence tidak diberikan, sarankan slot `[BUKTI DIPERLUKAN]`; jangan menambal logika dengan fakta baru.

## Output contract
Peta argumen atau komentar revisi per klaim/paragraf.

## Human checkpoint
Penulis memutuskan tesis, interpretasi, dan bukti yang benar-benar mendukungnya.

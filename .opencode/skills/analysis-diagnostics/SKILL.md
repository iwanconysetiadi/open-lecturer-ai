---
name: analysis-diagnostics
description: Memeriksa residual, influential observations, convergence, sensitivity, uncertainty, instability, dan overfit.
---

## Purpose
Menjelaskan apakah computation/model berperilaku sesuai asumsi dan tujuan.

## When to use
Untuk regression/fitting/statistics/numerical models bila diagnostic relevan.

## Input requirements
Perlu data/model/script, outputs, assumptions, fitted/residual values, convergence/error info, dan goal.

## Method selection logic
Pilih diagnostics sesuai metode: residual-vs-fit/QQ/influence untuk regresi; assumptions dan robustness untuk statistik; convergence/stability/step sensitivity untuk numerik; parameter sensitivity untuk model. Hindari checkbox tests yang tidak relevan.

## Workflow
1. Tautkan setiap diagnostic ke asumsi/risiko spesifik.
2. Hitung/visualisasikan dan jelaskan ambang hanya bila sumber/aturan tersedia.
3. Klasifikasikan pass/concern/unknown beserta dampak.
4. Sarankan alternatif atau sensitivity check.

## Scientific checks
Tidak menyebut model valid hanya berdasar satu diagnostic; sampel kecil membatasi power diagnostik.

## Diagnostics
Laporkan residual structure, influential points, convergence, sensitivity, uncertainty, numerical stability, overfit, dan keterbatasan.

## Failure conditions
Jika data/model tidak mendukung diagnostic, nyatakan tidak dapat dinilai; jangan hapus titik atau ganti metode otomatis.

## Output contract
`analysis-diagnostics.md` dengan metode, check, hasil, status, konsekuensi, dan follow-up.

## Human checkpoint
Peneliti memutuskan apakah model/analisis memadai dan apa yang harus direvisi.

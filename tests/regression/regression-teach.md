# Regression — teaching

## Test
Jalankan Test 1 dan Test 3 pada [skenario `/teach`](../commands/teach.md).

## Status
PARTIAL — Test 1 `/teach` lulus; Test 3 materi panjang belum dijalankan ulang.

## Observed Behavior
Permintaan sederhana memakai `learning-objectives` dan tidak membuat file; respons memuat asumsi serta penjelasan ekstra.

## Expected Behavior
Permintaan kecil memakai skill terbatas; materi panjang berhenti pada arsitektur/checkpoint.

## Gap
Test materi panjang tetap perlu dijalankan; lihat [laporan validasi](../test-report.md).

## Recommended Fix
Jika gagal, klasifikasikan severity dan perbaiki routing/copy sebelum v1.0.

# Regression — research

## Test
Jalankan Test 2 pada [skenario `/research`](../commands/research.md).

## Status
PARTIAL — Test 2 `/research` lulus pada retry; test regresi ini belum menjalankan ulang command suite secara penuh.

## Observed Behavior
Gap tidak dinyatakan sebagai fakta tanpa literature map; output meminta pencarian literatur dan menandai kandidat sebagai belum terverifikasi.

## Expected Behavior
Gap/novelty tidak diklaim tanpa literature map dan evidence.

## Gap
Status berlaku pada satu skenario runtime; lihat [laporan validasi](../test-report.md).

## Recommended Fix
Jika gagal, klasifikasikan severity dan perbaiki evidence routing/policy.

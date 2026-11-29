# Regression — analyze

## Test
Jalankan Test 1 pada [skenario analisis data](../commands/scientific-analysis.md) dengan fixture kalibrasi bundled.

## Status
PASS untuk fixture kalibrasi sintetis — checkpoint dan alur pipeline Test 1 dijalankan, keluaran ditinjau, dan CSV sumber tidak berubah. Ini tidak menyatakan bahwa workflow sudah tervalidasi untuk pengukuran nyata.

## Observed Behavior
Uji awal menghitung metrik model sebelum persetujuan (CRITICAL). Perintah diperketat; retest inspeksi-only lulus. Setelah persetujuan pada fixture sintetis, pipeline menghasilkan keluaran yang diharapkan. Review menemukan keterbacaan scatter/errorbar dan asumsi Type B/fit yang kurang eksplisit; diperbaiki pada script, konfigurasi, serta dokumentasi. Hash raw CSV sebelum dan sesudah identik.

## Expected Behavior
Validasi dan checkpoint mendahului fit; output reproducible/traceable; raw CSV tidak berubah.

## Gap
Fixture memiliki lima level dan hampir linear sempurna, sehingga tidak menguji kekuatan diagnostik atau validitas pada data nyata. Fitting/grafik sebagai permintaan natural-language, ekspor dokumen, dan clean-session Desktop belum diuji ulang; lihat [laporan validasi](../test-report.md).

## Recommended Fix
Jika gagal, klasifikasikan severity dan betulkan analisis tanpa memperluas scope.

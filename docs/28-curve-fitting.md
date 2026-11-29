# Curve fitting

Curve fitting memperkirakan parameter model dari data. Kecocokan numerik bukan bukti bahwa model tersebut menjelaskan mekanisme ilmiah atau dapat digunakan untuk prediksi.

## Sebelum fit

Nyatakan variabel respons dan prediktor, unit, desain replikasi, rentang data, tujuan fit, alasan bentuk model, dan asumsi error. Plot data terlebih dahulu. Pertimbangkan apakah error bar, bobot, batas parameter, atau struktur replikasi diperlukan. Jangan memilih model semata-mata dari R².

Minta curve fitting dengan bahasa biasa, lalu diskusikan model kandidat dan kebutuhan input. Sebelum fitting utama, konfirmasi pilihan model, bobot, pembatasan, serta perlakuan data dengan peneliti.

## Setelah fit

Simpan persamaan, estimasi parameter dan ketidakpastiannya, metode/bobot, rentang data, diagnostics residual, dan software yang digunakan. Evaluasi apakah hasil masuk akal secara domain dan apakah jumlah serta cakupan data cukup. Tandai ekstrapolasi sebagai berisiko dan jangan menyimpulkan hubungan sebab-akibat dari fit saja.

Demo kalibrasi di `examples/data-analysis/calibration/` memakai data sintetis dan model linear yang ditetapkan untuk contoh, bukan dipilih sebagai model terbaik.

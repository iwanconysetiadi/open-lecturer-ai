# 13 — Merancang modul dan diktat secara bertahap

Modul biasanya membantu peserta belajar lebih mandiri; diktat menyusun materi untuk satu mata kuliah dalam bab yang saling berhubungan. Keduanya memerlukan alur dan state yang konsisten, bukan kumpulan file tanpa hubungan.

## Mulai dengan arsitektur

Di OpenCode, ketik `/teach` dan sebutkan jenis materi, mata kuliah, jenjang, topik, outcomes bila ada, serta perkiraan panjang. Tidak perlu mengisi semuanya; AI akan bertanya hanya untuk hal penting atau menandainya sebagai informasi/asumsi.

Sebelum menulis bab, periksa:

- siapa pembaca dan bekal awalnya;
- apa yang termasuk/tidak termasuk cakupan;
- urutan prasyarat dan konsep;
- hubungan bab dengan learning outcomes;
- kedalaman dan **planned page budget**;
- convention istilah/notasi bila perlu.

Setujui atau revisi arsitektur. Checkpoint ini mencegah penulisan panjang dengan scope yang keliru.

## Menulis per bagian

Setelah persetujuan, minta satu bab atau bagian. Untuk modul, tambahkan tujuan, penjelasan, contoh, aktivitas, latihan, refleksi, rangkuman, atau asesmen sesuai kebutuhan. Untuk diktat, jaga dependency bab, notasi, contoh, latihan, referensi, dan kesinambungan.

`PROJECT.md` menyimpan status penulisan, review, keputusan, dan `Next Section`. Jika proyek memiliki beberapa bab, simpan ringkasan tiap bab dan konvensi notasi seperlunya agar tidak perlu membaca seluruh naskah setiap kali.

Review ilmiah, pedagogis, dan kontinuitas adalah tahap berbeda. Tinjau satu per satu, revisi bagian bermasalah saja, lalu minta persetujuan dosen sebelum melanjutkan. Perkiraan halaman tidak sama dengan jumlah aktual; jumlah aktual baru diketahui setelah hasil dirender.

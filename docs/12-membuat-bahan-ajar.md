# 12 — Membuat berbagai bahan ajar dengan `/teach`

Anda tidak perlu tahu istilah agent atau skill. Cukup jelaskan bahan ajar yang ingin dibuat di percakapan OpenCode.

```text
/teach
Saya ingin membuat handout singkat tentang interferensi untuk mahasiswa S1.
```

`/teach` membantu membuat rencana satu sesi, handout, lecture notes, modul, diktat, bab/buku ajar, panduan praktikum, latihan, atau struktur slide. Jika permintaan belum menyebut jenisnya, ia akan menampilkan pilihan dalam bahasa sederhana. Jika jenisnya sudah jelas, ia tidak bertanya ulang.

## Handout singkat

Untuk handout, minta tujuan, konsep penting, penjelasan ringkas, satu atau dua contoh, rangkuman, dan latihan. Hasil dibuat secukupnya; minta review sebelum digunakan.

## Modul atau diktat

Untuk materi beberapa bagian, beri informasi yang tersedia, misalnya:

```text
/teach
Jenis: Diktat
Mata kuliah: Optika Gelombang
Jenjang: S1
Target: sekitar 60 halaman
Topik utama: interferensi, difraksi, dan polarisasi
```

AI akan merancang pembaca sasaran, tujuan, cakupan, prasyarat, peta konsep, outline bab, dan rencana panjang terlebih dahulu. Perkiraan halaman adalah **rencana**, bukan jumlah halaman final. Periksa arsitektur dan setujui sebelum meminta penulisan bab.

## Setelah struktur disetujui

Tulis satu bagian/bab pada satu waktu. Simpan keputusan dan bagian berikutnya di `workspace/<nama-project>/PROJECT.md`. Review ilmiah memeriksa klaim/sumber/persamaan; review pedagogis memeriksa keselarasan dan penjelasan; review kontinuitas membandingkan bab terkait. Jangan membuat seluruh buku dalam satu permintaan. File contoh kecil ada di `examples/teaching/module-interferensi/`.

Untuk praktikum, prosedur dan keselamatan wajib diperiksa dosen/ahli sebelum digunakan. Untuk slide, minta arsitektur slide; fitur ini tidak otomatis membuat PowerPoint.

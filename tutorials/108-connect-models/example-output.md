# Contoh Hasil Koneksi Model

## Tanda berhasil

Setelah `/connect`, OpenCode menerima metode login atau API key dari provider yang dipilih. Setelah itu:

```text
/models
```

Daftar model yang saat itu tersedia untuk koneksi dan akun Anda akan muncul. Pilih salah satu, lalu uji:

```text
Balas hanya dengan: koneksi berhasil.
```

## Jika gagal

- Provider tidak muncul: buka lagi `/connect` dan cek provider/auth method yang tersedia.
- Login sukses tapi model kosong: periksa hak akses dan kuota provider, lalu buka `/models` lagi.
- API key ditolak: buat atau salin ulang key dari dashboard provider ke form `/connect`; jangan menempelkannya di percakapan.
- Pemakaian berbayar: periksa billing dan usage pada dashboard provider sebelum melanjutkan.

Contoh ini tidak menggunakan atau menyimpan kredensial sungguhan.

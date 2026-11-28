# Menghubungkan GPT, Claude, atau Gemini di OpenCode

## Tujuan

Pilih model gratis yang tersedia atau hubungkan model dari akun GPT, Claude, atau Gemini Anda. Setelah memilih, kirim satu permintaan uji. Anda tidak perlu membuka berkas konfigurasi proyek.

## Sebelum mulai

1. Buka folder Open Lecturer AI di OpenCode Desktop.
2. Pastikan komputer tersambung ke internet.
3. Jika memakai penyedia tertentu, pastikan Anda punya aksesnya. Paket chat dan akses API bisa memiliki biaya serta kuota berbeda.

## Mulai tanpa biaya API

Jika ingin mencoba gratis, ketik `/models` lebih dulu dan pilih model yang ditandai **Free** bila ada. Lihat [katalog model gratis OpenCode](https://opencode.ai/docs/console/models/) untuk detail terbaru. Daftar, kuota, dan ketentuan privasi model gratis dapat berubah; beberapa penyedia dapat memakai prompt untuk meningkatkan layanan. Jangan kirim informasi rahasia. Gemini Developer API juga menawarkan free tier terbatas untuk model/wilayah tertentu; pada tier gratis Google dapat menggunakan konten untuk meningkatkan produk. Jangan menambahkan metode pembayaran atau menyalakan auto-recharge untuk mencoba jalur gratis. Jika tidak ada model gratis yang muncul, jangan pilih model berbayar; gunakan koneksi dari paket yang sudah Anda miliki atau berhenti sampai akses gratis tersedia.

Untuk menghemat token, kirim satu tugas pada satu waktu, sertakan hanya sumber yang diperlukan, dan nyatakan batas panjang jawaban. Hindari meminta beberapa versi atau menempelkan ulang sumber. Jangan mengurangi pemeriksaan ilmiah yang diperlukan.

## Hubungkan penyedia

Di kotak prompt OpenCode, ketik:

```text
/connect
```

Pilih salah satu penyedia, ikuti layar login atau masukkan API key hanya pada formulir koneksi OpenCode. OpenCode mendukung metode autentikasi berbeda menurut penyedia; pilihan yang muncul di aplikasi adalah yang tersedia untuk koneksi Anda. Lihat [panduan provider OpenCode](https://opencode.ai/docs/providers/) bila nama menu berbeda.

### OpenAI dengan ChatGPT Plus/Pro atau API

- Pada `/connect`, pilih **OpenAI**.
- Jika ingin memakai paket ChatGPT Plus/Pro, pilih opsi **Sign in with ChatGPT** bila tersedia, lalu selesaikan login akun di browser.
- Jika memilih API key, buat key melalui platform OpenAI dan periksa pengaturan billing API. Pemakaian API ditagih terpisah dari langganan ChatGPT. OpenCode saat ini juga menyediakan metode login ChatGPT; penggunaan model lewat metode ini mengikuti kuota dan ketentuan akun ChatGPT yang terhubung.

Petunjuk OpenCode tentang login ChatGPT dapat berubah. Periksa [panduan provider OpenCode](https://opencode.ai/docs/providers/). Penjelasan langganan dan API ada di [Pusat Bantuan OpenAI](https://help.openai.com/en/articles/6950777-what-is-chatgpt-plus).

### Anthropic Claude

- Pada `/connect`, pilih **Anthropic**.
- Untuk penggunaan melalui API di OpenCode, buat API key pada Claude Console dan ikuti formulir autentikasi yang ditampilkan.
- Langganan Claude Pro tidak otomatis memberi pemakaian API melalui Claude Console; pengaturan dan biaya API terpisah. Gunakan API hanya bila Anda sudah menyetujui billing Anthropic, atau pilih model gratis dari `/models`.

Lihat [bantuan resmi Claude tentang paket Pro](https://support.claude.com/en/articles/8325606-what-is-the-pro-plan) dan [panduan autentikasi OpenCode](https://opencode.ai/docs/cli/providers/).

### Google Gemini

- Pada `/connect`, pilih **Google**.
- Untuk Gemini Developer API, buat API key di [Google AI Studio](https://aistudio.google.com/apikey), lalu masukkan lewat formulir autentikasi OpenCode.
- Periksa kuota gratis yang berlaku bagi model dan wilayah Anda. Model tertentu atau pemakaian setelah kuota gratis dapat memerlukan Cloud Billing. Jangan tambahkan metode pembayaran jika ingin menjaga biaya nol, dan jangan menganggap paket Google AI di aplikasi Gemini otomatis menjadi API key.

Lihat [panduan mulai Gemini API](https://ai.google.dev/gemini-api/docs/get-started) dan [harga Gemini API](https://ai.google.dev/gemini-api/docs/pricing) sebelum mengaktifkan tier berbayar.

## Pilih model dan uji

Setelah koneksi selesai, jalankan:

```text
/models
```

Pilih nama penyedia dan model yang tampil. Pastikan label biaya/kuota sesuai akun Anda. Kirim uji sederhana yang tidak berisi bahan kuliah rahasia:

```text
Balas dalam bahasa Indonesia: koneksi berhasil. Sebutkan nama model yang sedang Anda gunakan jika terlihat pada sesi ini.
```

Jika ada beberapa provider terhubung, pastikan model yang dipilih berasal dari provider yang dimaksud. Pilihan model dan kuota dapat berubah; `/models` menunjukkan daftar yang tersedia di akun Anda saat ini.

## Jika koneksi gagal

- Pastikan Anda memilih jenis login yang sama dengan akun yang dimiliki.
- Untuk API key, cek apakah key dibuat pada layanan yang benar, tidak kedaluwarsa, dan billing/kuotanya aktif.
- Hapus spasi yang tidak sengaja ikut tersalin. Jangan kirim API key ke chat, berkas proyek, GitHub, atau tangkapan layar.
- Jalankan `/connect` lagi dan ikuti metode autentikasi yang saat ini ditampilkan.
- Periksa status penyedia dan batas wilayah bila proses login atau daftar model tidak muncul.

## Privasi dan biaya

Koneksi sukses tidak berarti pemakaiannya gratis atau bahan yang dikirim boleh bersifat rahasia. Sebelum mengirim materi kuliah, data penelitian, atau informasi mahasiswa, periksa kuota, biaya, ketentuan retensi/penggunaan data, serta kebijakan institusi pada penyedia dan jenis akun yang dipilih. Mulailah dengan teks latihan yang tidak sensitif.

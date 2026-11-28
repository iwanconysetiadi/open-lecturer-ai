# Memulai dengan Open Lecturer AI

Ikuti empat langkah ini untuk mencoba satu tugas. Anda tidak perlu mengikuti semua tutorial atau memakai terminal.

## Mengapa OpenCode?

OpenCode memberi Anda pilihan berbagai model AI dari satu aplikasi, termasuk beberapa opsi gratis. Ini memudahkan Anda mencoba sebelum memilih model berbayar. Opsi gratis dan batasnya bisa berubah, dan aturan penggunaan data berbeda antarpenyedia. Periksa daftar `/models` serta [ketentuan model](https://opencode.ai/docs/models) sebelum mengirim materi kuliah.

## 1. Pasang OpenCode Desktop

Unduh aplikasi dari [situs OpenCode](https://opencode.ai/desktop) dan buka.

## 2. Unduh dan buka proyek

Di halaman GitHub proyek ini, pilih **Code → Download ZIP**. Ekstrak ZIP, lalu buka folder `open-lecturer-ai` di OpenCode Desktop.

## 3. Hubungkan model

Di sesi proyek, jalankan `/connect` dan ikuti petunjuknya. Jalankan `/models` untuk memilih model. Penyedia dapat memiliki biaya dan aturan data yang berbeda; periksa ketentuannya.

## 4. Coba satu tugas

Salin prompt ini ke sesi OpenCode dan isi bagian dalam kurung siku:

```text
/create-summary
Sumber: [lampirkan materi kuliah atau tulis jalur berkasnya]
Audiens: [program dan tingkat mahasiswa]
Panjang: [misalnya satu halaman]
Jawab dalam bahasa Indonesia.
```

Pastikan materi sumber boleh digunakan. Setelah AI menjawab, cocokkan isi dengan sumber dan tinjau hasilnya sebelum digunakan.

## Kalau belum tahu harus memilih apa

Buka [indeks tutorial](tutorials/README.md), lalu pilih satu kebutuhan. Setiap tutorial menjelaskan prompt yang bisa disalin dan hal yang perlu diperiksa.

## Jalur lanjutan (opsional)

- [Buat PDF dengan LaTeX](tutorials/301-export-latex-pdf/README.md) jika Anda perlu berkas siap cetak.
- [Buat Skill](tutorials/302-generate-skill/README.md) jika ingin menjadikan tugas berulang sebagai panduan yang bisa dipakai kembali.
- [Berkontribusi ke proyek](CONTRIBUTING.md) jika ingin mengubah atau menambah berkas proyek.

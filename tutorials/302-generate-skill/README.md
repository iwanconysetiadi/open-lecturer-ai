# Membuat Skill untuk Tugas Berulang

## Tujuan
Mengubah pekerjaan akademik yang dilakukan berulang kali menjadi panduan yang dapat dipakai kembali.

## Coba
Pilih tugas yang memang berulang, lalu kirim prompt berikut:

```text
/create-skill
Tugas berulang: memberi umpan balik terstruktur pada laporan praktikum mahasiswa
Pengguna: dosen Fisika Teknik
Masukan: laporan, rubrik, dan capaian mata kuliah yang diberikan dosen
Keluaran: templat umpan balik yang merujuk rubrik
Jangan menilai tanpa rubrik atau mengarang data mahasiswa.
Jawab dalam bahasa Indonesia.
```

## Jika berhasil
Usulan memuat berkas Skill, cara penggunaannya, batasan, dan daftar periksa. Contoh bentuknya ada di `example-output.md`.

## Periksa sebelum dipakai
Pastikan Skill hanya memakai bukti dalam laporan dan rubrik, menjaga privasi mahasiswa, dan meminta tinjauan dosen. Setelah menambahkan berkas Skill, jalankan `python tests/validate_project.py` dari folder utama proyek.

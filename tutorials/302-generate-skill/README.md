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

## Memilih folder Skill

Simpan Skill di dalam kategori yang sesuai, misalnya `.opencode/skills/teaching/<id>/SKILL.md`, `.opencode/skills/assessment/<id>/SKILL.md`, atau `.opencode/skills/research/<id>/SKILL.md`. Kelompokkan berdasarkan tugas utama, bukan jenis pengguna. Nama folder terakhir menjadi ID Skill: `teaching/lecture-notes/SKILL.md` dipanggil dengan `@lecture-notes`, bukan `@teaching/lecture-notes`. Lihat [peta folder Skill](../304-skill-map/README.md#peta-folder-skill) untuk daftar yang tersedia.

## Periksa sebelum dipakai
Pastikan Skill hanya memakai bukti dalam laporan dan rubrik, menjaga privasi mahasiswa, dan meminta tinjauan dosen. Setelah menambahkan berkas Skill, jalankan `python tests/validate_project.py` dari folder utama proyek.

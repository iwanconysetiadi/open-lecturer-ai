# 14 — Merancang buku ajar tanpa menulis semuanya sekaligus

Buku ajar memerlukan keputusan intelektual dan pedagogis dari dosen. Open Lecturer AI berperan sebagai asisten penulisan bersama, bukan penulis otonom. Dosen menentukan scope, framing, contoh utama, penekanan pengajaran, interpretasi, dan klaim ilmiah final.

## Sebelum menulis

Jalankan `/teach` dengan jenis `Buku ajar`, pembaca sasaran, mata kuliah, outcomes, scope, prasyarat, dan perkiraan panjang. AI membantu merancang peta konsep, dependency bab, outline rinci, estimasi panjang, serta rencana figur bila diperlukan. Tandai kebutuhan sumber/figur sebagai `[REFERENSI DIPERLUKAN]` bila belum tersedia.

Periksa audience, scope, urutan bab, kedalaman, notasi, dan planned page budget. **Setujui arsitektur dahulu** sebelum meminta naskah panjang.

## Tulis dan review bertahap

Alur yang disarankan:

```text
Arsitektur
→ outline bab 1
→ draft bab 1
→ scientific review
→ pedagogical review
→ revisi/persetujuan
→ bab berikutnya
→ continuity review lintas bab
```

Jangan meminta buku lengkap dalam satu kali generate. Jangan mengarang citation. Review ilmiah memakai sumber yang diberikan; ia tidak dapat mengesahkan fakta yang belum diverifikasi. Review pedagogis menilai alignment dan kejernihan. Review kontinuitas membaca ringkasan serta bab terkait, bukan seluruh buku tanpa alasan.

## Panjang dan visual

Alokasi halaman per bab adalah rencana. Jumlah halaman aktual baru diketahui setelah render/compile. Buat figur hanya bila membantu; tentukan fungsi dan sumbernya terlebih dahulu. Dosen meninjau isi, layout, referensi, dan artifact final.

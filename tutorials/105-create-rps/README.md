# Membuat RPS dengan Pemetaan CPL-CPMK

## Tujuan
Susun Rencana Pembelajaran Semester yang menghubungkan capaian program dengan pengajaran dan asesmen mingguan tanpa mengarang kebijakan institusi.

Buka proyek ini di OpenCode Desktop, mulai sesi, dan masukkan command di bawah. Berikan teks CPL institusi Anda persis seperti tertulis.

## Coba

```text
/create-rps
Course: Waves and Optics (3 credits, semester 4)
CPL: paste the institutional CPL text here
Assessment: midterm 30%, final 40%, assignments 20%, project 10%
```

## Alur kerja
1. `rps-cpmk` mencatat identitas mata kuliah dan mempertahankan CPL secara verbatim.
2. `learning-objectives` merumuskan CPMK yang terukur.
3. `assessment-rubric` memeriksa bobot asesmen dan keselarasannya.
4. Pemeriksaan konsistensi memverifikasi kredit, minggu, dan jam kontak.

## Pembelajaran yang diharapkan
Anda seharusnya dapat memeriksa matriks CPL-CPMK, mengkritik rencana mingguan, dan mengganti placeholder dengan teks resmi institusi Anda.

Lihat `example-output.md` untuk contoh ringkas.

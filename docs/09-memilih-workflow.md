# 09 — Memilih workflow yang tepat

Mulai dari pekerjaan yang ingin diselesaikan. Anda tidak perlu memilih agent atau skill; cukup jelaskan kebutuhan dengan kata-kata biasa. Command di tabel adalah shortcut opsional.

| Jika Anda ingin… | Shortcut opsional | Contoh permintaan biasa |
| --- | --- | --- |
| Menyiapkan tujuan, sesi, bahan ajar, atau struktur slide | `/teach` | “Buat struktur satu pertemuan tentang interferensi untuk mahasiswa S1.” |
| Membuat latihan, asesmen, rubrik, atau bank soal | `/assess` | “Buat tiga soal latihan dari tujuan belajar ini: …” |
| Menyiapkan dokumen akademik siap cetak | `/export` | “Siapkan source LaTeX dari naskah ini lalu compile PDF dari `.tex`.” |
| Memperjelas topik dan rencana riset | `/research` | “Saya tertarik meneliti …, tetapi belum tahu jenis risetnya.” |
| Mengembangkan ide menjadi proposal | `/proposal` | “Bantu susun proposal dari ide ini. Saya akan lampirkan panduan pendanaan.” |
| Menyusun laporan dari data/sumber yang tersedia | `/report` | “Susun laporan dari file dan periode berikut: …” |
| Mendapatkan kritik pada draft | `/review` | “Tinjau metodologi di file yang saya lampirkan.” |

## Mulai dengan informasi minimum

Berikan topik/tujuan, siapa pembacanya, dan bahan yang tersedia. Jika belum tahu jenis metode, format, atau struktur, katakan saja. Sistem dapat membantu membandingkan pilihan dan menandai informasi yang masih diperlukan.

Jangan sertakan data sensitif atau bank ujian aktif ke layanan publik sebelum memahami aturan akses dan privasi. Untuk proyek akademik, simpan keputusan penting, asumsi, evidence tersedia/hilang, status, dan tindakan berikut di `workspace/<nama-project>/PROJECT.md`.

## Kapan perlu checkpoint manusia?

Periksa dan setujui tujuan, framing, atau outline sebelum materi panjang ditulis. Peneliti memilih pertanyaan dan metode, memeriksa evidence, lalu memutuskan interpretasi dan kesimpulan. Dosen menetapkan nilai akhir. Sebelum file dibagikan atau dipublikasikan, manusia memeriksa isi dan hasil ekspor.

AI dapat membantu membuat draft dan menunjukkan kekosongan; status **Draft**, **Assumed**, atau **Reference required** tidak berarti hasil sudah tervalidasi. Lanjutkan ke panduan khusus: teaching di `docs/10-workflow-teaching.md`, asesmen di `docs/11-workflow-assessment.md`, dan research di `docs/18-workflow-research.md`.

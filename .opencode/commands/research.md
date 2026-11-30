---
description: Menyusun rencana riset bertahap dari framing sampai rencana analisis.
agent: lecturer-lead
---

Bantu saya memperjelas dan merencanakan riset ini: $ARGUMENTS

## Mulai dengan scope yang ringan

Untuk pertanyaan sempit seperti meminta research gap tanpa memberi sumber, jawab paling banyak sekitar 120 kata: nyatakan bahwa gap belum dapat divalidasi, sebutkan evidence minimum yang dibutuhkan, dan tawarkan satu langkah berikutnya. Jangan membuat daftar kandidat gap spekulatif, pendahuluan panjang, atau disclaimer berulang.

Jika konteks belum tersedia, minta dalam bahasa sederhana: **Topik**, **tujuan awal**, **jenis riset (jika tahu)**, dan **data/sumber yang sudah tersedia**. Maksimal ajukan tiga pertanyaan penting sekaligus. Jika pengguna tidak tahu jenis risetnya, bantu membandingkan kemungkinan. Simpan state ringkas di `workspace/<nama-project>/PROJECT.md`.

## Alur kerja

```text
research interest → problem framing → research landscape → research questions
→ evidence/literature needs → gap analysis (hanya bila evidence cukup)
→ hypothesis/propositions bila relevan
→ method alternatives → human checkpoint → research design → analysis plan
→ risk/limitation review → research plan
```

Gunakan hanya skill yang dibutuhkan, berurutan:

Untuk permintaan **review paper yang diberikan (termasuk beberapa paper atau tautan)**, gunakan jalur ini secara proporsional; jangan memulai seluruh workflow perencanaan riset jika pengguna hanya meminta review:

- `scientific-review` menentukan scope, status akses sumber, dan kritik yang berlokasi.
- Untuk perbandingan lintas paper, `literature-mapping` membuat matriks dan sintesis berbasis bukti.
- `research-gap-analysis` merumuskan kandidat gap hanya setelah map cukup; batasi klaim pada korpus dan cakupan pencarian nyata.
- Kembalikan temuan, locator, konflik, kandidat gap, batas akses/cakupan, dan pemeriksaan manusia yang masih diperlukan. Jika paper berasal dari tautan, jangan menyatakan teks penuh telah dibaca bila hanya abstrak/metadata yang tersedia.

1. `research-framing` memisahkan topic, problem, phenomenon, context, dan pertanyaan.
2. `literature-mapping` memetakan sumber yang benar-benar diberikan/diperiksa. Tanpa sumber, buat peta kebutuhan pencarian; jangan menulis literature review seolah penelusuran telah dilakukan.
3. `research-question-design` mematangkan kandidat berdasarkan peta awal dan menilai fokus, keterjawaban, data, dan feasibility.
4. Catat evidence/literature yang diperlukan untuk tiap pertanyaan. `research-gap-analysis` hanya digunakan setelah map memadai; gap perlu alasan dan evidence status. Jangan mengklaim novelty hanya dari “belum pernah dilakukan”.
5. `hypothesis-design` hanya untuk studi yang sesuai; jangan memaksakan hipotesis pada studi eksploratif/kualitatif.
6. Sajikan opsi dengan `methodology-design`. **Berhenti untuk persetujuan peneliti atas masalah, research question, serta arah metode sebelum mengembangkan desain/analysis plan terperinci.**
7. Setelah persetujuan, gunakan `experimental-design` bila relevan, `analysis-plan`, `methodology-audit`, `limitation-analysis`, dan `scientific-validation` sesuai kebutuhan.

## Artifact

Buat hanya file relevan di `workspace/<nama-project>/`: `PROJECT.md`, `research-framing.md`, `research-questions.md`, `literature-map.md`, `research-gap.md`, `assumptions.md`, `methodology-options.md`, `research-design.md`, `analysis-plan.md`, `research-plan.md`, `methodology-audit.md`, `research-review.md`. Jangan membuat folder kosong atau seluruh paket untuk permintaan sederhana.

Gunakan status evidence proyek dan tandai kekosongan `[BUKTI DIPERLUKAN]`, `[REFERENSI DIPERLUKAN]`, `[ASUMSI]`, atau `[INFORMASI DIPERLUKAN]`. Jangan mengarang citation, DOI, data, hasil, statistik, atau novelty. Hanya baca sumber terkait; gunakan summary di PROJECT untuk melanjutkan pekerjaan dan revisi section yang berubah saja.

Keputusan final tentang research question, metode, etik, interpretasi, dan publikasi tetap milik peneliti.

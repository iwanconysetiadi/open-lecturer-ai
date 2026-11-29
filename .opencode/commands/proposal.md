---
description: Menyusun proposal akademik atau pendanaan secara bertahap dengan checkpoint manusia.
agent: lecturer-lead
---

Bantu saya merancang proposal dari konteks berikut: $ARGUMENTS

Mulai dengan tujuan proposal, call/funder/institusi (jika ada), tenggat/format yang diketahui, masalah riset, sumber evidence, dan data yang tersedia. Jika detail belum diketahui, ajukan maksimal tiga pertanyaan penting sekaligus atau tandai placeholder. Jangan mengasumsikan format institusi.

## Urutan kerja

1. Gunakan `proposal-architecture` untuk memetakan generic proposal logic ke call/template yang diberikan.
2. Susun problem framing, evidence needs, objectives, dan contribution. Gunakan `novelty-claim-review`; tanpa peta literatur cukup, tandai `[NOVELTY REQUIRES LITERATURE VERIFICATION]`.
3. **Checkpoint manusia:** minta peneliti menyetujui masalah, tujuan, dan kontribusi yang diklaim. Jangan lanjut merinci metode sebelum keputusan ini.
4. Setelah disetujui, bandingkan opsi metodologi. Gunakan `methodology-design`/`methodology-audit` seperlunya; peneliti memilih desain.
5. Gunakan `work-package-design`, lalu `timeline-design` sesuai dependency. Gunakan `budget-rationale` untuk memetakan kategori dan alasan; pakai aturan/harga yang diberikan dan tandai angka kosong `[BIAYA DIPERLUKAN]`.
6. Susun output, risk management, dan draft hanya sejauh input cukup. Tinjau dengan `proposal-review`, `scientific-validation`, `reference-management`, serta `document-continuity` bila relevan.
7. Terapkan compliance review terhadap call/template yang benar-benar diberikan. Jangan mengklaim patuh jika dokumen syarat tidak tersedia.

Simpan state di `workspace/<nama-project>/PROJECT.md`. Buat subset artifact sesuai kebutuhan: `problem-framing.md`, `objectives.md`, `novelty.md`, `methodology.md`, `work-packages.md`, `timeline.md`, `budget-rationale.md`, `expected-outputs.md`, `risks.md`, `proposal-draft.md`, `proposal-review.md`. Perbarui keputusan, evidence tersedia/hilang, status, dan next action.

Jangan mengarang sumber, biaya, hasil yang diharapkan sebagai fakta, eligibility, timeline institusi, atau syarat call. Proposal tetap draft sampai diperiksa dan disetujui peneliti; jangan kirim/submission otomatis.

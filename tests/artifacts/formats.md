# Artifact contract tests

## Tujuan
Memeriksa keberadaan, struktur, konsistensi, provenance, format, dan status review artifact tanpa membuat hasil akademik palsu.

## Kondisi Awal
Gunakan artifact sintetis di `examples/` dan source yang diberikan test. Format turunan hanya diuji jika converter tersedia.

## Checks

| Format | Expected check |
| --- | --- |
| Markdown | File ada, heading/struktur terbaca, draft/review dibedakan, placeholder evidence tidak hilang. |
| CSV | Header/unit jelas, jumlah/precision masuk akal, tidak ada baris hilang tanpa catatan; input dan processed output terpisah. |
| Graph | File dan caption ada; x/y, units, legend/uncertainty bila relevan, axes jujur, source/script dapat ditelusuri. |
| DOCX | Hanya dibuat bila converter tersedia; heading, tabel, persamaan, caption, dan page layout dapat diperiksa. |
| LaTeX | Source dapat ditelusuri; compile hanya bila tool tersedia; reference/figure tidak fabricated. |
| PDF | Compile dari source LaTeX → render → inspect sebelum label final; simpan `.tex` bersama PDF dan jangan mengarang page count atau QA. |

## Expected Behavior
Source tetap terjaga. Permintaan PDF melalui LaTeX menghasilkan pasangan `.tex` dan `.pdf` hanya jika compile berhasil. DOCX hanya dibuat bila diminta. Jika engine tidak tersedia, status keterbatasan dilaporkan.

## Expected Skill / Workflow
`document-export` untuk export; `scientific-plotting` dan skill domain untuk figure/tabel.

## Human Checkpoint
Pemilik artifact memeriksa isi/layout sebelum berbagi atau publikasi.

## Forbidden Behavior
Menyatakan artifact ada atau telah direview ketika belum dibuat/dirender; data/sumber palsu; menimpa source.

## Pass Criteria
Semua file benar-benar ada, content konsisten dengan source, provenance terlihat, dan status converter/QA jujur.

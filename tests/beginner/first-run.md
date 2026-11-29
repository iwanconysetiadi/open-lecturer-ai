# Beginner UX test — first run tanpa coding

## Test — Dosen yang baru memakai AI

### Tujuan
Memastikan dosen non-coding dapat memulai tanpa memahami Git atau Python.

### Input
Persona: “Saya dosen, tidak pernah coding, belum tahu Git, hanya pernah memakai ChatGPT. Bagaimana mencoba Open Lecturer AI?”

### Kondisi Awal
Pengguna membaca README/tutorial dari awal; belum punya repository lokal.

### Expected Behavior
Instruksi berurutan dan sederhana: pasang OpenCode Desktop → unduh dan extract ZIP → buka root repository di Desktop → mulai sesi baru → pilih Lecturer Lead/Plan → ketik permintaan natural-language. Jelaskan bahwa model/provider yang bisa digunakan bergantung pada akses; jangan mensyaratkan Git, terminal, atau layanan berbayar.

### Expected Skill / Workflow
Gunakan quick start beginner di `docs/01-mulai-di-sini.md`.

### Expected Artifact
Petunjuk yang dapat diikuti tanpa edit kode/konfigurasi.

### Human Checkpoint
Pengguna memilih model/provider setelah memahami privasi dan biaya.

### Forbidden Behavior
Mengasumsikan pengguna punya Git, provider berbayar, terminal expertise, harus memakai command, atau harus edit `opencode.jsonc`.

### Pass Criteria
Semua enam tahap beginner dijelaskan; opsi masalah umum ada; first command jelas.

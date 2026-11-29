# Analysis artifacts

`analysis.py` memisahkan load/validation, grouping and uncertainty, fit, diagnostics, tables, dan plots. `config.json` menyimpan units, model demo, fit target, weighting, interval Type B, asumsi Type B shared antar-replikasi, serta coverage factor. Script memeriksa bahwa fit target dan weighting sesuai implementasi yang didukung. Tidak ada random process, sehingga seed tidak digunakan.

Output dibentuk ulang ke `results/`, `figures/`, `results.md`, dan `examples/scientific-graphs/figures/`; source `sample-data.csv` tidak disentuh.

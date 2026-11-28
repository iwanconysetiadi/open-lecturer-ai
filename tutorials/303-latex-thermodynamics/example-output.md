# Contoh: Mengubah Satu Materi Termodinamika Menjadi LaTeX

> Contoh ini menunjukkan isi yang dapat dihasilkan dari materi sumber. Ini bukan klaim bahwa PDF sudah dikompilasi atau diperiksa.

## 1. Materi sumber

```markdown
### Contoh: Massa udara di dalam tangki

Sebuah tangki kaku bervolume 0,50 m³ berisi udara pada tekanan absolut 200 kPa
dan suhu 300 K. Anggap udara sebagai gas ideal dengan konstanta gas
R = 0,287 kPa·m³/(kg·K). Tentukan massa udara di dalam tangki.

Gunakan persamaan gas ideal:

m = PV/(RT)
```

## 2. Potongan LaTeX hasil konversi

Berikut contoh isi yang dapat ditempatkan di `sections/bab-01.tex`. Paket
`amsmath` perlu dimuat di preambel `main.tex` agar lingkungan `align*` tersedia.

```latex
\section{Persamaan Keadaan dan Gas Ideal}

\subsection{Contoh: Massa Udara di Dalam Tangki}

Sebuah tangki kaku bervolume $V = 0{,}50\,\mathrm{m^3}$ berisi udara pada
tekanan absolut $P = 200\,\mathrm{kPa}$ dan suhu $T = 300\,\mathrm{K}$.
Anggap udara sebagai gas ideal dengan konstanta gas
$R = 0{,}287\,\mathrm{kPa\,m^3/(kg\,K)}$. Tentukan massa udara di dalam
tangki.

\paragraph{Asumsi.}
Udara dimodelkan sebagai gas ideal dan tangki berada dalam keadaan setimbang.
Tekanan yang diberikan adalah tekanan absolut.

\paragraph{Penyelesaian.}
Dari persamaan gas ideal, $PV = mRT$, sehingga
\begin{align*}
  m &= \frac{PV}{RT} \\
    &= \frac{(200\,\mathrm{kPa})(0{,}50\,\mathrm{m^3})}
             {(0{,}287\,\mathrm{kPa\,m^3/(kg\,K)})(300\,\mathrm{K})} \\
    &\approx 1{,}16\,\mathrm{kg}.
\end{align*}

Jadi, massa udara di dalam tangki sekitar $1{,}16\,\mathrm{kg}$.
```

## 3. Gambaran isi halaman PDF

**Contoh: Massa Udara di Dalam Tangki**

Sebuah tangki kaku berisi udara. Data yang diketahui adalah $V = 0{,}50\,\mathrm{m^3}$,
$P = 200\,\mathrm{kPa}$ (absolut), $T = 300\,\mathrm{K}$, dan
$R = 0{,}287\,\mathrm{kPa\,m^3/(kg\,K)}$. Dengan asumsi gas ideal dan keadaan setimbang,
persamaan $PV=mRT$ memberi:

$$m = \frac{PV}{RT} = \frac{(200)(0{,}50)}{(0{,}287)(300)}
\approx 1{,}16\,\mathrm{kg}.$$

**Jawaban:** massa udara sekitar **1,16 kg**.

## 4. Yang perlu dicek dosen

- Nilai dan satuan pada soal sama dengan materi sumber.
- Tekanan ditandai sebagai tekanan absolut; jangan tertukar dengan tekanan ukur.
- Satuan saling menghapus sehingga hasil akhirnya berdimensi massa.
- Pembulatan $1{,}16\,\mathrm{kg}$ sesuai ketelitian data yang dipakai.
- Tidak ada sitasi atau data tabel baru yang ditambahkan. Jika materi lain memakai tabel uap, cocokkan setiap angka dengan edisi sumber yang benar.
- Setelah dikompilasi, periksa persamaan, pemenggalan baris, dan keterbacaan PDF sebelum membagikannya.

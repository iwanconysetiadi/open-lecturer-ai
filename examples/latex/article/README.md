# LaTeX article example

A minimal, dependency-light article that compiles with `pdflatex`.

Build from this folder:

```text
latexmk -pdf main.tex
```

The example demonstrates semantic sections, equations with labels, cross-references, and a booktabs table. It intentionally contains no bibliography; add verified entries to a `references.bib` and use biblatex or natbib in real documents.

If `latexmk` is unavailable, run `pdflatex main.tex` twice to resolve references.

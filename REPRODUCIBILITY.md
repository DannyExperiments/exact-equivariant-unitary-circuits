# Reproducibility

Compare the output of `python3 -IB verification/check.py` with [the diagnostic receipt](receipts/finite.txt). In formalization/ use the pinned Lean release with `lean -DwarningAsError=true Supporting.lean` and compare the axioms receipt. In paper/ run `latexmk -pdf main.tex` with BibTeX. From the root verify `sha256sum -c SHA256SUMS.txt`. The guide uses a standard Python interpreter with Pillow.

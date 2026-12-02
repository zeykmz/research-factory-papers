# Offline replay

From the project directory in a checkout or a reproduction archive, run `python paper/v1/replay.py` with Python 3.10 or later. The entry point uses only the standard library. It resolves its data relative to itself, then runs the two author calculations, the two independent implementations, and the independent domain generator in separate processes.

The comparison covers 256 rule identities, 13 finite trajectory fixtures, four rule mutations and ten path mutations. A missing case, changed value, missing mutation or altered domain fails the run. The path checker also tests all size-one to size-three sources at horizon four (both partitions and all valuations and tables), and the sharp family through horizon nine. The proof extends to arbitrary source models.

Inputs are in `blind/`. For public replay the two independent directories supply algorithms and sealed stdout. The local research archive additionally retains first answers, process receipts, provenance and post-unblinding audits. The historical withdrawn claim and its replacement are explained in the scope and priority material. All models and fixtures were constructed for this study.

To typeset the paper, run `pdflatex -no-shell-escape main.tex`, `bibtex main`, and twice more `pdflatex -no-shell-escape main.tex` from `paper/v2/`. Required files are `main.tex`, `appendix.tex` and `references.bib`. The two formal results use pen-and-paper proofs and independent AI technical reviews. The finite computations do not constitute machine-checked proofs for infinite models.

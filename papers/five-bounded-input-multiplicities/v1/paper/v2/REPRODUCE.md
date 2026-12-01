# Reproduce the threshold classifications

Extract the reproduction bundle, change to its root and run the following command with Python 3.11 or later. It checks the 485 full refutations from the inspectable proof text, both independently generated domains, all keyed results, the physical construction and the negative controls. It requires only the Python standard library.

~~~text
python -I -B public-release/reproduce.py
~~~

The four independent calculations can also be run separately from that directory.

~~~text
python -I -B verify-static-current/check.py blind/static-packet.json
python -I -B verify-static-current/domain.py blind/static-spec.json
python -I -B verify-chron-current/check_packet.py blind/reversal-packet.json
python -I -B verify-chron-current/domain.py blind/reversal-domain.json
~~~

The static output contains one pair of truth values per order, the 128 transfer-mask results and a changed-load control. It distinguishes 12 three-only, 192 four-only and 281 infeasible order orbits. The chronological output covers 485, 513 and 1,908 orbits with 0, 12 and 3 feasible in the three strata. Compare individual results and input identities against the supplied JSON files. Each result checker also reports an executed input mutation that changes an answer.

The proof uses 244,512 reverse-unit-propagation steps. An optional development-worktree entry, `python -I -B lift/replay.py`, reads the original gzip proof. The public command above reads the complete JSON-lines proof and reconstructs a temporary container for the checker. The arguments for arbitrary input sizes, arbitrary finite chain width and equivalence under restriction appear in the article and its appendix.

To compile from the directory containing the three TeX inputs, run `pdflatex main`, `bibtex main`, then `pdflatex main` twice. The authorship and journal status of a preprint are separate from reproducibility of the mathematics.

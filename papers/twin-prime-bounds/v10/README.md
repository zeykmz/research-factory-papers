# Integrating the eligibility regions in a twin-prime upper bound

**Version 10 · 27 December 2026 · AI-assisted research preprint · Unrefereed**

[Paper](paper.pdf) · [Reproduction archive](reproduction.zip) · [Argument](main.md) · [Release manifest](release-manifest.json)

We derive an upper coefficient of **3.157467306812154816** for the limsup of the twin-prime count divided by \(2C_2 X/\log^2 X\). The decrease from [v9](../v9/) is **0.000010389754885433**. This estimate is compatible with finitely many twin primes. Worldwide priority remains unconfirmed.

## What changed

- If a grouping of factors is available on only part of a cell, its [eligibility region](face/face.md) has an exactly computable volume. Two independent enumerations agree on 5,927,178 positive recoveries. In 12,889 cells both groupings would help. We use one integrated gain there. [A second derivation](face/audit.md) integrates a piecewise quadratic, checks all sieve ordinates and compares each positive recovery with the original leaf price.
- A [new traversal](cost/note.md) checks the old third term on the retained domain. It reproduces all 1,275 blocks including zeros with 1,085,767,237 terminal cells. [The later integrals](moment/note.md) are reconstructed separately by measuring losses relative to the largest possible level. We compare each retained row against the v7 sums less the v9 deletions.
- The [short calculation](brief/note.md) takes the simpler price \(10/3\) for the deficit mass. Its coefficient is **3.198723542785995875**. The [independent check](briefcheck/note.md) reverses the enumeration and uses GMP. [Two more terms](short/note.md) on smaller grids give **3.176432354971420521**. These are alternative proofs with fewer numerical inputs. Their deductions cannot be added to the strongest estimate.

## Reproduction

Extract reproduction.zip in a fresh directory. The old releases are included recursively under prior/. A repository checkout with the earlier releases alongside v10 also works. From the v10 root use Python 3.11 with assertions enabled. These steps need only the standard library.

~~~sh
python3 -B verify.py --prior
python3 -B account.py
python3 -B cross.py
~~~

The verifier checks the v10 source hashes, both ledgers, all archived moment rows and the v9 ledger. Compare [account.txt](account.txt) and [endpoints.txt](endpoints.txt). The three integers use units of \(10^{-18}\), strongest first. From the extracted archive, run `python3 -B faults.py` to test the rejection of eight deliberate data errors in a temporary copy.

Use 64-bit Linux with GCC, C++17, OpenMP, signed 128-bit integers and the GMP C++ headers and libraries for the numerical reruns. Each successive command includes the preceding v10 computations. The last one is computationally intensive.

~~~sh
OMP_NUM_THREADS=3 python3 -B verify.py --short
OMP_NUM_THREADS=3 python3 -B verify.py --checks --prior
OMP_NUM_THREADS=3 python3 -B verify.py --full --prior
~~~

The first rebuilds the two shorter estimates, including both depth-four and depth-five implementations. The second adds the small third-cost grid, the coarse and deleted-strip moment grids and both full eligibility calculations with the old leaf comparison. The third also recalculates the full retained third cost and the four production moment grids. To check only one full depth, run e.g. `python3 -B moment/verify.py --depth 7 --full`. Use [v9's instructions](../v9/README.md) for its numerical checks beyond the previous ledger. Optional PDF generation uses build_paper.py with Pandoc, Typst 0.15.2 and PyMuPDF.

## Dependencies and limits

The analytic inputs include [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2), the [split sieve](../v7/transfer/transfer.md), [signed distribution and placements](../v8/analytic/), [localization](../v9/localization.md) and the earlier numerical estimates. Computational agreement checks arithmetic and implementation. It cannot validate all analytic hypotheses. See [the comparison](main.md) for the references and normalization. No external peer review or journal submission.

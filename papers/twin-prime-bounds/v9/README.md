# A three-factor weight for the twin-prime upper bound

**Version 9 · 27 December 2026 · AI-assisted research preprint · Unrefereed**

[Paper](paper.pdf) · [Reproduction archive](reproduction.zip) · [Arithmetic](main.md) · [Release manifest](release-manifest.json)

The upper coefficient obtained here is **3.157477696567040249** for the limsup of the twin-prime count divided by \(2C_2X/\log^2X\). The decrease from [v8](../v8/) is **0.000234218149201967**. An upper estimate alone cannot establish infinitude. Worldwide priority remains unconfirmed.

## Main changes

- A [weight on triples](triple_proof.md) is subtracted after sifting to exponent .120. The [coefficients](triple/coefficients.txt) apply to triples of distinct factors. Their sum can exceed the majorant on some seven- and eight-factor products. Two algorithms check 52,236 profiles and recover the same rational upper charges by inclusion-exclusion and Eulerian numbers. The [net decrease](triple/result.txt) is 0.000031346427829518.
- The [principal sum](principal.md) uses finer intervals above .250. The heights from .120 to .250 remain fixed. We [remove an extra integration range](slab/note.md) with all its dependent terms and [select a fourth estimate](fourth/note.md) on each of 111 disjoint blocks. The two estimates are alternatives.
- The [localization argument](localization.md) handles both prescribed divisors and prime labels with signed distribution estimates. [Switched deductions](switch/note.md) and a [regional comparison](bonus/note.md) give a final switched contribution of 0.090561708500619157. The last comparison loses most of its apparent saving when competing credits are withdrawn. Two programs reprice 8,650,910 sections.
- The two ledgers use [direct sums](account.py) and [changes from v8](cross_account.py). One regression check guards the value \(w=1\) for the second factor of exponent below .120. It matters to the fourth estimate even though these exponents are outside the positive-height table.

## Reproduction

Extract reproduction.zip to a fresh directory and run from its root. Use Python 3.11 with assertions enabled. The following commands require only the standard library.

~~~sh
python3 -B verify.py --prior
python3 -B account.py
python3 -B cross_account.py
python3 -B triple/check.py
python3 -B triple/profile_check.py .
~~~

The first command checks the v9 source hashes, the two ledgers and the previous ledger. Compare [account.txt](account.txt) and [cross_account.txt](cross_account.txt). The output in [endpoint.txt](endpoint.txt) is in units of \(10^{-18}\). The archive contains the earlier source releases recursively under prior/. A checkout with v4 through v9 as siblings also works.

For the numerical checks use GCC with C++17, OpenMP and signed 128-bit integers, GMP with C++ headers, and python-flint (tested with 0.9.0) on 64-bit little-endian Linux. Keep assertions enabled. The full replay is computationally intensive.

~~~sh
OMP_NUM_THREADS=3 python3 -B verify.py --checks
OMP_NUM_THREADS=3 python3 -B verify.py --full --prior
~~~

The shorter command repeats the profile tests, ball quadrature, all three independent GMP sums, smaller grids of the main kernels, and the strip traversal. The full command rebuilds all new production grids, the two mass calculations, rational baseline, two section pricings with the v4 slot table, and the reversed strip traversal. To check previous computations beyond the earlier ledgers, follow the respective README files. The two strip traversals share the v7 local formulas. The fourth-factor implementations inherit the respective v8 parent tests. Agreement of programs does not verify the analytic theorems.

For optional discovery, install NumPy and SciPy and run from a writable scratch directory, replacing ROOT with the extracted directory. These programs solve approximate linear programs. The proof depends only on the supplied integer tables.

~~~sh
python3 -B ROOT/search/focus.py 1
cmp recovered.txt ROOT/weights.txt
python3 -B ROOT/search/pay.py
cmp pay3.txt ROOT/triple/coefficients.txt
~~~

The first search uses a heuristic price of 3.219 on four- and five-factor sections and omits later terms. The second uses a coarser exterior cost. Solver versions can affect the outputs. Rebuild the PDF with build_paper.py, Pandoc, Typst 0.15.2 and PyMuPDF.

## Sources and scope

The analytic inputs include [Pascadi's convolution estimate](https://arxiv.org/pdf/2505.00653v2), [v8's signed discrepancy and placements](../v8/analytic/), [v7's split sieve](../v7/transfer/transfer.md), [v5's product argument](../v5/analysis/) and the earlier computations in this series. See [main.md](main.md) for the comparisons. This release is a research manuscript. There has been no journal submission or independent external validation.

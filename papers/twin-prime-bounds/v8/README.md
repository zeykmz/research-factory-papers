# Lowering the sifting threshold for twin primes

**Version 8 · 27 December 2026 · AI-assisted research preprint · Unrefereed**

[Paper](paper.pdf) · [Reproduction archive](reproduction.zip) · [Claim and arithmetic](main.md) · [Release manifest](release-manifest.json)

The manuscript gives a directed upper coefficient of **3.157711914716242216** for the asymptotic count normalized by \(2C_2 X/\log^2 X\). The decrease from [v7](../v7/) is 0.000878800893834965. A counting upper bound does not imply infinitely many twin primes. Worldwide priority is unconfirmed.

## What changed

- Moving the [sieve cutoff](principal.md) to 0.120 changes all three elementary baseline formulas. Omitting the [signed correction](analytic/delay.md) would give an invalid shortcut. The [rational calculation](analytic/delay.py) and [direct three-dimensional integration](analytic/cubature.py) agree in an interval of width \(10^{-24}\).
- A [placement criterion](analytic/placement.md) reduces the number of factors needing an explicit partition. The [signed discrepancy argument](analytic/convex.md) uses [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2). It requires separate coefficient sequences and a fixed power margin. The split sieve, model limits and inherited numerical estimates remain inputs. Earlier proofs are included in the archive.
- The [fourth-factor deduction](fourth/note.md) starts from a positive alternative to a zero lower estimate. Two implementations reproduce every row of [the five grids](fourth/matrix.txt). The [active replacements](active/active.md) improve all 3,490 selected cubes. [Short and later terms](tails/note.md) are recomputed by weight.
- [Product masses](switch/mass.md) are bounded twice using exact polynomial arithmetic. Separate traversals compute the [switched credits](switch/credit.md) from the v4 slot and sector data, agreeing on both output rows for 8,592,382 positive sections.

## Reproduction

Extract reproduction.zip. Use Python 3.11 with assertions enabled at the archive root. The following need only the standard library.

~~~sh
python3 -B verify.py
python3 -B account.py
python3 -B analytic/delay.py
python3 -B analytic/check.py
python3 -B prior/verify.py
~~~

The first command checks the v8 source hashes and the two ledgers. [account.py](account.py) prices individual rows in rational arithmetic, including displaced credits. [cross_account.py](cross_account.py) reconstructs the same incidences in reverse order and totals integer numerators with a common denominator. The two outputs are [account.txt](account.txt) and [cross_account.txt](cross_account.txt). The main program also works in the repository with v7, v6 and v4 alongside v8.

The next commands require python-flint and a C++17 compiler supporting OpenMP and signed 128-bit integers. Use GCC on a 64-bit little-endian machine. Keep assertions enabled.

~~~sh
OMP_NUM_THREADS=3 python3 -B verify.py --checks
OMP_NUM_THREADS=3 python3 -B verify.py --full
~~~

The checks include direct ball quadrature, prior cube and header comparisons, both implementations on small fourth-factor grids and independent coarse checks of the later terms. The full run additionally regenerates the v8 production grids, exact mass and baseline, switch table and credits, and active refinements. It may take several minutes. Archived v7 tables used in this version have separate regeneration instructions in prior/README.md. The fine short-factor sums use one production implementation with a second algorithm on smaller grids. These checks do not constitute a formal proof of the analytic estimates.

For the optional floating-point search, use NumPy and SciPy. In a writable scratch directory, run the following with the path to the extracted root substituted for ROOT.

~~~sh
python3 -B ROOT/search/search.py 120
python3 -B ROOT/search/set.py 120 > trial.txt
cmp trial.txt ROOT/weights.txt
~~~

The search uses approximate costs including a price of 3.219 and only four- and five-factor profiles. It omits some later terms. Solver and library versions can affect its output. Only [weights.txt](weights.txt) is used in the proof. The PDF can be rebuilt using build_paper.py with Pandoc, Typst 0.15.2, and PyMuPDF.

## Sources and limits

The paper incorporates the earlier manuscripts in this series by reference. See especially [v7's split sieve](../v7/transfer/transfer.md), [v5's analysis](../v5/analysis/), and the original distribution supplement. Public comparisons and their scope are in [main.md](main.md). No journal submission has been made. No independent external certification is claimed.

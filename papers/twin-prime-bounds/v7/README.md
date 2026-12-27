# Reweighting a sieve for the twin-prime count

**Version 7 · 27 December 2026 · AI-assisted preprint · Unrefereed**

[Paper](paper.pdf) · [Reproduction archive](reproduction.zip) · [Statement and arithmetic](main.md) · [Manifest](release-manifest.json)

The upper coefficient in the manuscript is **3.158590715610077181** for the asymptotic count normalized by \(2 C_2 X/\log^2 X\). The decrease from [v6](../v6/) is 0.002863559711317024. The result gives no positive lower bound and cannot establish the infinitude of twin primes. Worldwide priority has not been established.

## How the estimate was obtained

- [Weights and principal terms](grid/integration.md) gives the 31 positive heights and the treatment of displaced integral estimates. [weights.txt](weights.txt) fixes all inputs to the proof. [account.txt](account.txt) gives the changes by component.
- [First remaining factor](first/note.md) lets the actual next prime determine how groups are formed. [Weight transfer](weighted/note.md) gives the deduction used here. [Active cells](active/active.md) replaces a direct estimate on the 3,490 cubes already chosen in v6.
- [Short factors](tails/note.md) separates the changed weights into two nonnegative parts. [Full product mass](switch/mass.md) and [switched credits](switch/credit.md) handle the cost of keeping the weight nonnegative.
- [Analytic review](transfer/transfer.md) checks the model and signed sieve decomposition. The proof uses [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2), the v5 [distribution argument](../v5/analysis/primes.md), its [localization for products](../v5/analysis/switch.md) and the estimates in the preceding versions. The [gap criterion](gaps/reflection.md) and [prefix placement](gaps/placement.md) in the appendices are separate from the numerical bounds.
- [Search](search/find.py) is an optional exploratory linear program. Its coarse input is obtained from grid/penalty.cpp with arguments 2000 and 1. The search uses floating point, the four- and five-factor profiles only, and a heuristic residual charge of 40% of the initial correction. Rerunning it with NumPy and SciPy reproduced the rational heights here. The verification accepts no optimization certificate and requires no floating-point search.

## Reproduction

Extract reproduction.zip. From the root, with assertions enabled and Python 3.10 or later, run

~~~sh
python3 -B verify.py
python3 -B account.py
~~~

The first command checks the source hashes and recomputes the exact ledger twice. The [other implementation](cross_account.py) uses a common denominator and reconstructs the withdrawn cells in reverse order from the selected cubes. The second displays the ledger alone. Both use only the standard library. They depend on earlier data included under prior/. In a Git checkout the programs can instead use the sibling v6 and v4 directories.

The following checks also require python-flint, GCC with C++17, OpenMP and signed 128-bit integer support.

~~~sh
OMP_NUM_THREADS=3 python3 -B verify.py --checks
OMP_NUM_THREADS=3 python3 -B verify.py --full
~~~

The first repeats the interval quadrature, the gap tests, section counts and smaller integral checks. The full option additionally rebuilds the new fine grids, both exact section masses, the signed model check, the v4 slot table and the old and new credit calculations. It is CPU intensive. Its purpose is reproduction. Full-resolution calculations have independent implementations for the baseline and product mass. The moment and later-term checks with separate implementations are on smaller grids. Neither script proves the underlying distribution estimates. For their earlier numerical inputs run verify.py in each of prior/ (v6), prior/prior/ (v5), prior/prior/prior/ (v4) and prior/prior/prior/prior/ (v3). The v3 background directory contains the earlier proof and verification material.

To typeset the paper run python3 -B build_paper.py with Pandoc, Typst's Python package 0.15.2 and PyMuPDF. Metadata may vary. No additional license is granted.

# A sharper upper bound for twin primes from disjoint cells and product moments

**Version 13 · 27 December 2026 · AI-assisted research preprint · Unrefereed**

[Paper](paper.pdf) · [Reproduction archive](reproduction.zip) · [Argument](main.md) · [Ledger](account.txt) · [Manifest](release-manifest.json)

Let \(\pi_2(X)\) count primes \(p\le X\) for which \(p+2\) is prime. With \(C_2\) the twin-prime constant, the new upper estimate for \(\limsup \pi_2(X)\log^2 X/(2 C_2 X)\) is **3.156344640767440690**. It improves the [v12](../v12/) upper coefficient by **0.000134990422913696**. The proof relies on the [signed distribution estimate](../v12/source/signed.md), [localization](../v12/sieve/note.md), and the earlier analytic and numerical arguments.

## What changed

- [Disjoint cells](cross/note.md) recover 0.000134098012582992. One traversal sums the gains outside the 3,490 selected cubes. Another subtracts the union of intersecting cells from the v12 grid. Both give identical results on [247 nonzero rows](cross/ledger.txt). The [old withdrawals](cross/withdraw.txt) have also been reconstructed from 105,976,149 positive payments. They remain fully charged.
- [Affine stopping levels](switch/note.md) recover 0.000000542191259511. The [switch ledger](switch/ledger.txt) uses the v9 mass to isolate this change. Separately, an exhaustive interval check recovers all 410,139 new first-factor values.
- [Reciprocal moments](mass/note.md) recover 0.000000350219071193. Two exact calculations on the sorted weight bins and the individual fine sections agree at all 22 length and degree combinations. The [third calculation](mass/fine.md) uses a Taylor expansion about the section centroid. The [enclosures](mass/fine.log) concern an auxiliary integral. The main estimate uses its upper endpoint only.

## Run the checks

Unzip reproduction.zip in an empty directory. The source tree of each earlier release is nested under prior/. Use the extracted root and enable assertions. The basic replay needs Python 3.11 or 3.12.

~~~sh
python3 -B verify.py --prior
python3 -B faults.py
~~~

The first command checks source digests, both ways of assembling the final coefficient, original withdrawals, overlap counts and stored rational sums. It also runs the default v12 and v11 checks. The second attempts twelve deliberate corruptions in a temporary copy. Ten are rejected by the arithmetic and structure tests, and two by the file digests.

The extended checks need 64-bit Linux and GCC with C++17 and OpenMP. For the full calculations also install the GMP development libraries and python-flint (tested with 0.9.0).

~~~sh
OMP_NUM_THREADS=2 python3 -B verify.py --checks --prior
OMP_NUM_THREADS=2 python3 -B verify.py --full --prior
~~~

The checks mode adds the two stopping tables and an independent piecewise integration check. Full mode also regenerates both disjoint-cell traversals, the old payments, three density calculations and both section traversals. For a multicore rerun, add --parallel. An existing v4 little-endian slot table can be supplied with --table PATH. The script checks its SHA-256 before use. Otherwise it builds the table from source. Earlier calculations retain their own instructions. Rebuild the PDF with Pandoc, Typst 0.15.2 and PyMuPDF using build_paper.py.

## Interpretation

The underlying distribution result is [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20). On p. 32 that preprint gives 3.20254. A [working manuscript by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) reports 3.176883. Both use the same normalization. Numerical comparisons and internal checks do not establish worldwide priority or supply external peer review. The estimate permits finitely many twin primes and says nothing about an improved bound for gaps between consecutive primes.

# An upper bound for twin primes with up to eleven prescribed factors

[Preprint](paper.pdf) · [Reproduction archive](reproduction.zip) · [Main result](main.md) · [Ledger](account.txt) · [Manifest](release-manifest.json)

The upper coefficient for the limsup of the twin-prime count divided by 2C₂X/log² X is **3.156082527322025954** in the extended calculation. This is 0.000213893221400430 below [v14](../v14/). The [shorter calculation](reduced.txt) gives **3.162087611538584931**, using the v14 compact proof and two of the three new estimates.

## What the computation checks

- The [signed expansion](regions.md) specifies which successive improvements are compatible. We only count new ordinary contributions outside regions affected by earlier withdrawals. The [surplus inequality](grids/note.md) uses an upper bound and a mean lower bound for a nonnegative remainder. A check on the small grids tests 97 thresholds on each of 55,480 cells, including the short grids.
- The [short final interval](grids/short.md) has 786 retained rows on three grids. The full payment is used only on the new range. The [large second exponent](side/proof.md) gives 15,466 rows at depths four through eleven. The two grids at depths ten and eleven with denominator 600 are controls. The estimates use denominator 800 at both depths. The two traversals agree on all the production rows.
- An [integer replay](exact/note.md) checks all 71,448 positive ordinary payments and 1,849 short ones on the 200 grid. It exhibits a specific cell where omitting the parent-level allowance would give a false upper estimate.
- [One ledger](account.py) extends v14, while [the other](cross.py) starts at v11, reprices the earlier terms and sums the new region by first exponent. The [rounding details](account.md) specify exactly which floors are reversed. A [fault test](faults.py) challenges the checks using twenty deliberate alterations with file hashes bypassed.

## Verification

Run these commands in the root of a newly extracted archive with Python 3.11 or later and assertions enabled. The first four commands need only the standard library.

~~~sh
python3 -B verify.py --prior
python3 -B account.py --reduced
python3 -B cross.py
python3 -B faults.py
OMP_NUM_THREADS=4 python3 -B verify.py --checks --prior
OMP_NUM_THREADS=4 python3 -B verify.py --full --prior
~~~

The checks mode uses a 64-bit system, GCC with C++17, signed 128-bit arithmetic, OpenMP and the undefined behavior sanitizer. It tests the two ordinary implementations with and without exclusions, the small grids for the short estimates, and the forward controls for the remaining region. The full mode also recomputes the production grids with both implementations. It is CPU-intensive. The prior option checks the earlier ledgers. To recompute previous analytic inputs and numerical estimates beyond that check, follow the instructions in prior/README.md and its predecessors. The repository layout with v3 through v15 as siblings works for replay, while the fault test uses the extracted archive.

The reduced ledger needs only account.py, the grids and side directories and prior/compact from the archive. The checker tests this layout in a temporary directory without the short production grids. Compiling the ordinary kernels with -DINDEPENDENT and giving them empty input omits the selection test. Compare the first four columns. The disjoint increment in the last column is unnecessary in the reduced result. Rebuilding the PDF with build_paper.py requires Pandoc, Typst 0.15.2 and PyMuPDF.

## Scope

This research preprint uses the [signed distribution input](../v14/compact/signed.md) and the [split sieve and localization](../v14/compact/sieve/note.md). The implementations share these analytic assumptions. The [comparison](comparison.md) distinguishes the explicit statement of Pascadi's corollary from a finer printed figure disputed in a separate computation. The internal checks do not certify worldwide priority. No external peer review or journal submission. No lower bound or infinitude result for twin primes follows.

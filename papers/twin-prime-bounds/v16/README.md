# A further upper bound for the count of twin primes

[Preprint](paper.pdf) · [Reproduction archive](reproduction.zip) · [Main result](main.md) · [Ledger](account.txt) · [Manifest](release-manifest.json)

For \(L_2=\limsup_{X\to\infty}\pi_2(X)\log^2 X/(2C_2X)\), the extended proof gives **\(L_2\le 3.156042929040122825\)**, and the shorter proof gives **\(L_2\le 3.159624045825177364\)**. The latter requires no input before the compact argument of version 14. These are alternative estimates of the same normalized upper count. Infinitude and worldwide priority remain open here.

## What to check

* [One extraction](brief_cross/note.md) replaces the uniform product payment only in the shorter proof. The exhaustive implementation and an independent moving split compute the same 710 rows.
* [The terminal subtraction](end/note.md) and [directed pricing](end_cross/note.md) concern only the extended proof. They preserve the old regional choice. [Additional checks](end_review/note.md) cover the delay identity, argument range and placements.
* [The eighth step](eight/proof.md) covers a separate region of the prime-side calculation. The two traversal directions check all 4,362 coarse rows and 480 replacement rows. The 270 superseded rows are removed.
* [Review of the inherited estimates](legacy/review.md) includes a counterexample to combining two earlier triple deductions, separate integration of 468 terms and checks on old withdrawals. The optional refund in that review is excluded.
* [Comparisons and limitations](comparison.md) identify public sources. The calculations are internal and the paper is unrefereed.

## Reproduction

Extract the archive. It contains the preceding sources recursively under prior. Work from the extracted root with Python 3.11 or later, with assertions enabled. These commands check both ledgers, the isolated shorter layout, previous ledgers and resistance to 19 data faults.

~~~sh
python3 -B account.py --reduced
python3 -B verify.py --prior
python3 -B faults.py
~~~

Use 64-bit GCC with C++17, OpenMP and signed 128-bit arithmetic for the following modes. The first tests the small grids, both ordinate arrays, prices, penalties and representative corners with undefined-behavior checks. The second runs the additional historical checks. The third includes both and recomputes every new production table by two implementations. It can take substantial CPU time.

~~~sh
python3 -B verify.py --checks
python3 -B verify.py --legacy
OMP_NUM_THREADS=3 python3 -B verify.py --full
~~~

The full run does not repeat all production cells from preceding versions. For those follow prior/README.md and the respective older sources. When calling individual checkers in the nested archive, pass the path prior/prior/compact/base/weights.txt from the extraction root with --weights. The upper-level verifier already passes this argument. Commands inside individual notes assume sibling version directories unless otherwise indicated. Rebuilding the paper uses Pandoc, Typst 0.15.2, and PyMuPDF via build_paper.py.

No additional license is granted. Earlier estimates and arithmetic inputs are credited in the paper and the preceding sources.

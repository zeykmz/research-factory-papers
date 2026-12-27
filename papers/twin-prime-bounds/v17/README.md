# Twin primes with a refined product estimate and a four-step alternative

[Preprint](paper.pdf) · [Reproduction archive](reproduction.zip) · [Main result](main.md) · [Integer ledger](account.txt) · [Manifest](release-manifest.json)

For \(L_2=\limsup_{X\to\infty}\pi_2(X)\log^2 X/(2C_2X)\), the extended proof gives **\(L_2\le3.156040591679242234\)**. The separate four-factor proof gives **\(L_2\le3.176764108751099120\)**. These are upper estimates of an asymptotic count. Neither result implies infinitely many twin primes. The preprint has no external peer review or certification of worldwide priority.

## What changed

The [mean estimate](prices/boost.md) and [continuation of the competing prices](prices/robust.md) replace the v16 supplementary deduction. Three implementations agree on the 710 rows for the final rule. The improved upper integer is lower by 2337360880591 units of \(10^{-18}\). The arithmetic [review and counterexamples](analytic/review.md) address the hypotheses shared with the earlier estimates.

The [four-factor proof](four/proof.md) begins independently of the older continuations. Its [opposite traversal](four/note.md) gives the same 755 production rows. The [small-grid audit](probe/review.md) matches all intermediate calculations on the 200 grid and the inactive branch on the 400 grid. See [the comparison](comparison.md) for the precise scope. Do not add the two competing proofs.

## Reproduction

Extract the archive, enter the extraction root, and run the following with Python 3.11 or later, with assertions enabled. The initial commands use only the standard library.

~~~sh
python3 -B verify.py --prior
python3 -B four/isolated.py --extract separate
python3 -B separate/isolated.py
~~~

The extracted directory separate must be a new path. It includes just the material needed by the alternative calculation. The following commands run the analytic and grid controls, then regenerate the four-factor calculation from the extracted sources.

~~~sh
python3 -B verify.py --checks
OMP_NUM_THREADS=2 python3 -B separate/isolated.py --full
~~~

For all current production kernels use the single command below. It includes the small controls and the full four-factor calculation. This can take substantial CPU time. To rebuild older estimates from their own original kernels consult prior/README.md and the earlier directories.

~~~sh
OMP_NUM_THREADS=2 python3 -B verify.py --full
~~~

Use a 64-bit environment with Bash, GCC with C++17, signed 128-bit integers and OpenMP. Full regeneration also needs GMP and GMP C++ development headers. Rebuilding the PDF via build_paper.py uses Pandoc, Typst 0.15.2 and PyMuPDF. The prescribed factor count in the title refers to the principal expansion only. Labelled products of five primes still occur in the separate payment.

No additional license is granted. Source credits are in the paper and the earlier research materials.

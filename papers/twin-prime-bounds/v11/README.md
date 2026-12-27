# A limit on reweighting and a sharper twin-prime bound

**Version 11 · 27 December 2026 · AI-assisted research preprint · Unrefereed**

[Paper](paper.pdf) · [Reproduction archive](reproduction.zip) · [Argument](main.md) · [Release manifest](release-manifest.json)

We obtain **3.157460738656992458** as an upper coefficient for the limsup of the twin-prime count divided by \(2C_2 X/\log^2 X\), a decrease of **0.000006568155162358** from [v10](../v10/). A counting upper bound permits finitely many twin primes. Worldwide priority remains unconfirmed.

## How far can changing weights go?

Keep the twenty small intervals, the single and pair weights, the ordered triple integrals and the exterior price fixed. A [dual witness](dual.md) caps the net deduction with the earlier reciprocal-density estimate at **0.000037706093423479** for all nonnegative arrays of 1,540 triple coefficients. The witness includes 4,644 [multipliers](multipliers.txt). The cap applies to that numerical rule alone.

The sum of the prime exponents tends to one on each retained full product. Using this constraint [tightens the reciprocal-density estimate](mass/ratio.md). The [chosen coefficients](coefficients.txt) now give a net deduction of **0.000037914582991876**. Even the smallest comparison grid exceeds the old ceiling. We replace the earlier triple deduction once and keep all other parts of v10.

- [Exterior payment](mass/note.md) and [independent audit](audit/note.md) check 3,918,989 positive-volume profiles, including 88,085 requiring an additional payment.
- [Plane sections](integral/note.md) reduce the triple integrals to 2,138 triangles. Directed enclosures have width at most \(9\cdot10^{-24}\) on each of the 468 positive fine blocks. The other 1,072 integrals vanish.
- [Secant lower sums](secant/note.md) provide a separate one-sided check. Two grid programs compare integer values and counts on all 1,540 blocks at each of three mesh sizes.

## Reproduction

Extract reproduction.zip into an empty directory. Earlier releases are nested under prior/. A checkout with all versions as siblings also works. Keep assertions enabled. With Python 3.11 and only the standard library run

~~~sh
python3 -B verify.py --prior
python3 -B dual.py
python3 -B audit/verify.py
python3 -B integral/verify.py --full --coefficients coefficients.txt --witness secant/s60000.txt
~~~

The first command checks source hashes, the exterior sums, both dual checks, the small integral table, the comparison with the archived large table and the previous ledger. The fourth repeats the full fine integration. The last line of [account.txt](account.txt) gives the coefficient. The [integer endpoint](endpoint.txt) uses units of \(10^{-18}\).

For numerical controls on 64-bit Linux, install GCC with C++17, signed 128-bit integers and the GMP C++ headers and libraries. From the archive root run

~~~sh
python3 -B verify.py --checks --prior
python3 -B verify.py --full --prior
python3 -B faults.py
~~~

The first command adds the two GMP payment sums and both grid programs at mesh 5000. The full command also repeats the fine integration, both larger comparison grids, earlier price controls and additional arrays. The last command tests deliberate errors in a temporary copy. Follow [v10](../v10/README.md) for earlier numerical work beyond its ledger.

To explore the search, install NumPy and SciPy and run `python3 -B ROOT/discovery/search.py` from an empty scratch directory, replacing ROOT with the absolute v11 directory. Compare both generated text files to the supplied coefficients and multipliers. Solver-dependent discovery is separate from the integer proof. Rebuilding the PDF uses Pandoc, Typst 0.15.2 and PyMuPDF.

## Analytic inputs and scope

The argument depends on [Pascadi's convolution theorem](https://arxiv.org/pdf/2505.00653v2), the [v7 split sieve](../v7/transfer/transfer.md), [v8 distribution and placement arguments](../v8/analytic/), [v9 localization](../v9/localization.md) and numerical bounds from the prior releases. Agreement between implementations does not certify every analytic hypothesis. See [the comparison](main.md) for the normalization and external benchmarks. No external peer review or journal submission.

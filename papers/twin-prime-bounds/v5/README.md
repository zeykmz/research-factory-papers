# Three prescribed factors in an upper sieve for twin primes

**Version 5 · 27 December 2026 · AI-assisted research preprint · Unrefereed**

[Paper](paper.pdf) · [Source and verification archive](reproduction.zip) · [Mathematical statement](main.md) · [File manifest](release-manifest.json)

The proposed asymptotic upper coefficient is **3.161560565896611199** in units of twice the twin prime constant times X divided by the square of log X. This lowers the [v4 calculation](https://github.com/zeykmz/research-factory-papers/tree/0e39d3bcdc3b871466acaebb09dca0c693baf374/papers/twin-prime-bounds/v4) by 0.000691035754138183. It supplies no positive lower bound for the count.

## What changed

- The [placement proposition](third/lemma.md) gives an exact criterion in a restricted model. It requires one of two designated groups to be filled by the three prescribed primes before the tail is assigned. The assignment can depend on the intermediate scale. An [interval-union check](third/check_lemma.py) tests every real scale for each of 376,162 discrete inputs.
- The [integration argument](third/integration.md) charges earlier estimates in full wherever a new choice could invalidate their averages. A [direct certificate](third/certificate.py) prices the decision on 2,585 cubes independently of the solver.
- The [short last factors](tails/tails.md) and [eighth and ninth terms](slices/note.md) use slices of the middle coordinates and exact conditional means. Each new sum replaces its predecessor.
- The [baseline](core/baseline.md) uses rational series. The [sieve table certificate](core/correction.md) checks 4,400,002 entries against piecewise polynomial enclosures of the delay equations.
- The [prime-side argument](analysis/primes.md) details how to sum signed discrepancies. The [switched argument](analysis/switch.md) fills a gap in boundary localization in the earlier exposition. A bound with shifted divisors fixed alone loses the product coordinates. Apply an upper estimate proportional to the product section mass before expanding in shifted divisors.

## Reproduce

Use Python 3.10 or later with assertions enabled. Extract the archive and run from its root.

    python3 -B third/certificate.py
    python3 -B verify.py
    OMP_NUM_THREADS=2 python3 -B verify.py --checks
    OMP_NUM_THREADS=4 python3 -B verify.py --full

The first command checks the explicit choice. The second also verifies SHA-256 sums, recomputes the baseline and flow, reads the production integers and computes the endpoint in two ways. Both require only the standard library. The last two commands use GCC with C++17, OpenMP and signed 128-bit integers on a 64-bit system. The checks include independent small grids, the assignment test and the complete table comparison. The full option regenerates production outputs for all changes since v4. The independent short-factor and depth-eight and depth-nine implementations use small grids. The large grids are replays of the production algorithms.

The archive includes the v4 package in prior/ and v3 in prior/prior/. Use python3 -B prior/verify.py and python3 -B prior/prior/verify.py to check their stored calculations. Their optional production replays are separate and can require python-flint. The earlier proof texts are in prior/prior/background/. The PDF can be rebuilt with python3 -B build_paper.py using Pandoc, Python typst 0.15.2 and PyMuPDF. PDF metadata may vary.

## Scope and sources

The distribution input is [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2). See also [Maynard](https://arxiv.org/pdf/2006.07088v1) and the separate [Mingus calculation](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md). The code reuses the earlier versions' sieve recurrences, moment and grouping kernels and flow implementation. All checks described here are internal. The analytic derivation has not received external peer review. No claim of worldwide priority is made. No submission to a journal is implied. No additional license is granted.

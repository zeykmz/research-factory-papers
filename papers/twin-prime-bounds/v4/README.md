# Choosing where to stop an upper sieve for twin primes

**Version 4 · 27 December 2026 · AI-assisted research preprint · unrefereed**

[Paper](paper.pdf) · [Reproduction archive](reproduction.zip) · [Proof and arithmetic](main.md) · [File manifest](release-manifest.json)

The proposed asymptotic upper coefficient for the twin-prime count is **3.162251601650749382**, in units of twice the twin prime constant times X divided by the square of log X. The [previous endpoint](https://github.com/zeykmz/research-factory-papers/tree/ad07d0357900bbfe7df64da505ab91bfb9b091c1/papers/twin-prime-bounds/v3) was 3.162421923408093935. This is a one-sided estimate. It cannot establish infinitely many twin primes.

## Why the optimization matters

An estimate for three prescribed prime factors and the deductions derived by expanding it can compete for the same region. Losing even part of a cell can invalidate a bound on the average over the whole cell. The [minimum cut](trade/trade.md) treats each earlier cell as a cost paid once, however many regions displace it. The [selected triples](trade/selected.txt) specify a concrete feasible choice. [An independent verifier](trade/certificate.py) checks its value without calling the optimizer.

Of 1,897 selected cubes, 379 would lose credit in isolation. Page 3 of the paper gives a worked example. The [fifth-term estimate](fifth/fifth.md) is retained only where compatible. The [two deeper terms](deep/note.md) are on a disjoint range of the largest factor. The [averaged switched contribution](switch/switch.md) replaces the previous one in full.

## Reproduce the calculation

Extract the archive and run with Python 3.10 or newer, keeping assertions enabled. The standard library suffices for the first two commands. The last two use GCC with C++17, OpenMP and signed 128-bit integers on a 64-bit system.

    python3 -B trade/certificate.py
    python3 -B verify.py
    OMP_NUM_THREADS=2 python3 -B verify.py --checks
    OMP_NUM_THREADS=2 python3 -B verify.py --full

The first command checks the cut from the stored tables. The second checks the [file hashes](SHA256SUMS), repeats the optimization and computes the endpoint. The third adds independent coarse implementations and inclusion-exclusion checks. The fourth regenerates the production data for the changes since v3 and may take considerably longer. The switched grid uses two threads internally. The files moments.cpp and coarse.cpp in trade are from v3. The former has an added preprocessor guard around its standalone entry point.

For the earlier bound, the archive includes the extracted v3 reproduction package in prior/. Run python3 -B prior/verify.py or add --full to regenerate earlier production data, which requires python-flint. The earlier proof texts are in prior/background/. The PDF can be rebuilt with python3 -B build_paper.py using Pandoc, the Python typst package (0.15.2) and PyMuPDF. Metadata may vary.

## Status

The analytic transfer to convolution estimates remains a premise of the numerical reduction. See [the v3 review](../v3/placement/review.md), [Pascadi](https://arxiv.org/pdf/2505.00653v2) and [Maynard](https://arxiv.org/pdf/2006.07088v1). See also [Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) for another computation in this normalization. All audits described here are internal. No claim of external review or worldwide priority is made. No additional license is granted.

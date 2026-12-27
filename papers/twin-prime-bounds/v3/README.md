# Changing factor placements in an upper sieve for twin primes

**Version 3 · 27 December 2026 · AI-assisted research preprint · unrefereed**

[Paper](paper.pdf) · [Argument and arithmetic](main.md) · [Reproduction archive](reproduction.zip) · [Manifest](release-manifest.json)

Count primes p ≤ X with p + 2 prime. The denominator is twice the twin prime constant times X divided by the square of the natural logarithm of X. The proposed upper bound on the limsup of the ratio is **3.162421923408093935**, hence strictly below **3.162422**. The directed endpoint is 0.002340277019500534 lower than the [version 2 calculation](../v2/). This one-sided estimate allows finitely many twin primes.

## What changed

The [factor placement lemma](placement/placement.md) allows the assignment of prescribed primes to change at the first failed fit. It gives a positive lower estimate on an open set where the previous third term earned nothing. The second region requires a separate check to rule out counting the same gain twice.

The [cell averages](moments/moments.md), [small last factors](small/wedge.md) and [two additional Buchstab steps](deep/note.md) enter the same calculation. Including the third term, the deduction is at least 0.028809642962569359. The [switched estimate](switch/switch.md) is recomputed separately.

## How to check it

Unzip the archive and work in the extracted directory. Use Python 3.10 or later with assertions enabled. The first command uses the standard library. The others also use GCC with C++17, OpenMP and 128-bit integer support on a 64-bit system. The full run needs python-flint and is much slower.

    python3 -B verify.py
    OMP_NUM_THREADS=4 python3 -B verify.py --checks
    OMP_NUM_THREADS=4 python3 -B verify.py --full

The first checks [source and data digests](SHA256SUMS), sector sums, density corrections and final integer arithmetic. The second adds the finite placement test, rational checks, independent small-grid calculations and switch controls. The third also rebuilds production grids. In core, B comes from baseline.txt. Only C is taken from final.txt, whose B is a historical control.

The archive includes nine earlier proof texts and a separate SHA256SUMS in the background directory. To typeset the paper, use python3 -B build_paper.py with Pandoc on PATH, the typst Python package (0.15.2) and PyMuPDF.

## Dependencies and scope

Read the [review of the distribution argument](placement/review.md) alongside the [original reduction](../v1/count/supplement.md). It uses [Pascadi, §§4–5](https://arxiv.org/pdf/2505.00653v2) and [Maynard, §§4–5](https://arxiv.org/pdf/2006.07088v1). A related [calculation by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) is cited in the paper. The source programs include retained controls from versions 1 and 2.

The arithmetic tests do not certify the analytic transfer from convolution estimates to sieve weights. The audits are internal. No external review or worldwide priority is claimed. No additional license is granted.

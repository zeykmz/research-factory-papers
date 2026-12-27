# Delaying a factorization decision in the twin-prime sieve

**Version 6 · 27 December 2026 · AI-assisted research preprint · Unrefereed**

[Paper](paper.pdf) · [Reproduction archive](reproduction.zip) · [Statement and arithmetic](main.md) · [File manifest](release-manifest.json)

The proposed upper coefficient for the twin-prime count, normalized by the Hardy–Littlewood prediction, is **3.161454275321394205**. It is 0.000106290575216994 below the [v5 calculation](https://github.com/zeykmz/research-factory-papers/tree/f003f21fb1ccd592402f5d5c86289c95916acb3a/papers/twin-prime-bounds/v5). No positive lower bound for the count follows.

## What changes

- The [packing lemma](packing/note.md) permits the choice of a closed group to depend on the remaining prime factors. The [gap criterion](criterion/criterion.md) gives a necessary and sufficient test for that particular rule, using 36 pairs of gaps. An independent interval union checks all real intermediate scales at each discrete test input.
- The [large-factor extension](large/extension.md) proves a further sufficient condition and gives an example outside the exact criterion for the preceding rule. The numerical calculation allows up to three large tail factors in this extension.
- The [integration argument](third/integration.md) applies the results to three disjoint regions. On the active region a direct integer witness selects [3,490 cubes](third/selected.txt). The whole earlier decision is replaced, with withdrawals for every affected old integral estimate.
- The [signed distribution argument](../v5/analysis/primes.md) and [switched localization](../v5/analysis/switch.md) are inherited from v5. We use [Pascadi](https://arxiv.org/pdf/2505.00653v2) as analytic input. See also the separate [Mingus calculation](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md).

## Verification

Extract the archive. Run from the root with Python 3.10 or later and assertions enabled. The first two commands need only the standard library. The last two use GCC, OpenMP and signed 128-bit integers.

    python3 -B third/certificate.py
    python3 -B verify.py
    OMP_NUM_THREADS=3 python3 -B verify.py --checks
    OMP_NUM_THREADS=4 python3 -B verify.py --full

The default verifier checks file hashes, the choice by both flow and direct pricing, the three regional sums, two calculations of the final coefficient and the inherited files when prior/ is present. The checks include independent interval enumeration, tail-state tests, a separate implementation at denominator 1000 and block totals at denominator 200. The full option also regenerates all changed production data. Independent numerical implementations check smaller grids. The fine grids use repeated production runs. These checks cannot certify the analytic estimates or establish worldwide priority.

The archive includes v5 in prior/, v4 in prior/prior/ and v3 in prior/prior/prior/. Run the verify.py in each of these directories for the earlier estimates. Production replays of older versions may require python-flint. The current moment kernel, grouping script, closure solver and fifth-term data come from v5. The PDF build uses Pandoc, Python typst 0.15.2 and PyMuPDF via python3 -B build_paper.py. PDF metadata can vary. No additional license is granted.

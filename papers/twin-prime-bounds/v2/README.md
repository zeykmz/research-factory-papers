# A smaller upper coefficient for the twin-prime count

**Version 2 · 27 December 2026 · Unrefereed research preprint**

[Paper](paper.pdf) · [Reproduction archive](reproduction.zip) · [Directed sum and proof](main.md) · [Source hashes](SHA256SUMS) · [Release manifest](release-manifest.json)

Count primes $p\le X$ for which $p+2$ is prime, and set $C_2=\prod_{p>2}(1-(p-1)^{-2})$. The claim is

$$
\limsup_{X\to\infty}\frac{\pi_2(X)\log^2 X}{2C_2 X}<3.164763.
$$

| Calculation | Upper coefficient |
|---|---:|
| [Mingus, public working calculation](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) | 3.176883 |
| [Version 1, direct calculation](https://github.com/zeykmz/research-factory-papers/tree/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1) | 3.174338094656696315 |
| Version 1, with additional inequalities from external price tables | 3.173112103139756006 |
| **Version 2, direct calculation** | **3.164762200427594469** |

The new calculation moves two cut points, extends the Buchstab expansion through seven positions and bounds the switched price internally. The new direct endpoint is lower than the previous direct endpoint by **0.009575894229101846**. The global priority of the result has not been established. An upper estimate gives no proof of infinitude.

## How the proof fits together

1. [Main argument](main.md) specifies the bins, domains of validity, independent subtractions and final integer sum. The [v1 distribution supplement](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/supplement.md) is incorporated by reference. The use of convolution estimates with selected factors is a substantive mathematical dependency requiring expert review.
2. [Quadrature](quadrature/proof.md) controls the baseline, triple correction and cutoff. Use the baseline in `weights/baseline.txt` for v2. The old baseline in `quadrature/final.txt` is a comparison only.
3. [Further extractions](levels/deeper.md) gives the gain formulas and reflection argument. The chosen grids are 6000, 2600, 1200 and 800. For each depth use one result.
4. [Switch](switch/SWITCH.md) derives the first-stage price and bonus. Its original-weight repayment is a control. The v2 mass and best per-cell credits are recomputed in `weights/`. Both enumerators match on 7,786,532 contributing sorted cells in aggregate, including each factor count and each credit column.

## Verification

Extract the archive into a fresh directory. From its root, use Python 3.11 or later with assertions enabled.

~~~sh
python3 -B verify.py
OMP_NUM_THREADS=4 python3 -B verify.py --checks
OMP_NUM_THREADS=4 python3 -B verify.py --full
~~~

The first command uses only the standard library. It verifies SHA-256 hashes, checks the stored numerators and rebuilds the endpoint. The second also needs GCC with OpenMP and signed 128-bit support. It compiles separate coarse implementations, runs a decimal diagnostic on 2,000 cells, and checks the switched section calculation at resolution 400. The last command also needs python-flint (tested with 0.9.0) and reruns all production bounds. Allow substantial CPU time. All executables are built in a temporary directory. Coarse checks and full regeneration serve different purposes. No analytic theorem follows from a successful run alone.

The PDF can be rebuilt with `python3 build_paper.py` using Pandoc with Typst output, the Python typst package (0.15.2) and PyMuPDF. Fonts, timestamps and PDF identifiers may vary. The source archive excludes the PDF and the external release manifest. For offline review the ZIP includes a background directory with five unchanged proof texts from the pinned v1. Their numerical endpoints are historical. The script weights/cross_mass.py checks the exact mass by ordinary polynomial evaluation and Newton interpolation.

## Scope and attribution

This version is limited to the count of twin primes. The other results in v1 are unchanged. This is an AI-assisted research draft with internal checks, without peer review, formal verification or journal submission. The comparison table uses the normalization above. The [Pascadi paper](https://arxiv.org/abs/2505.00653v2), the references in the distribution supplement and the [Mingus hybrid](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/HYBRID.md) supply background and prior work. No external price table is used to obtain the v2 endpoint. No additional license is granted.

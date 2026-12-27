# Stand-alone twin-prime upper estimate

These files give **3.162177757381564458** for the upper coefficient in the normalization of [the continuation argument](continuation.md). The larger figure **3.164711314165194996** follows without the tighter integration of the third term. Both are upper estimates. They are compatible with a finite count. The analytical input includes [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20).

The files in this directory suffice for this calculation. To check that property the enclosing verifier runs this directory after copying it alone to temporary storage.

## Reading order

1. [Signed distribution](signed.md), [split sieve and localization](sieve/note.md), [placement](base/placement.md).
2. [Initial reduction](base/principal.md), [third integral](section/note.md) and [independent integration](section/independent.md). The earlier, more expensive elementary charge for the third term is retained for comparison. The two charges replace each other.
3. [Deficit integral](mass/note.md) and [independent section sums](mass/fine.md). Charge the upper mass at 10/3. The historical gross price printed at the end of some diagnostics is unused.
4. [Successive improvements](continuation.md), [cell bounds](means.md), [reciprocal means](grids/ordered.md), [arithmetic](grids/ranges.md) and [adversarial examples](checks/checks.md).
5. [Complete ledger](ledger.txt). Each of the four grids in grids/ has two bin indices, two complete prices and a final amount used only by the extended calculation. For this calculation use the fourth column alone after reweighting. With INDEPENDENT defined, the two generators require no selection data and give the entire difference of the first two prices in the last column. The first four columns are identical to the stored files. All price units have scale 10^18.

## Commands

Run in this directory with Python 3.11 or newer, without disabling assertions. The plain replay uses the standard library and the stored sums. The checks and grids need 64-bit Linux with GCC supporting C++17, OpenMP and 128-bit integers. The base and full modes additionally use the GMP development libraries and python-flint 0.9.0.

~~~sh
python3 -B replay.py
python3 -B replay.py --checks
OMP_NUM_THREADS=4 python3 -B replay.py --base
OMP_NUM_THREADS=4 python3 -B replay.py --grids
OMP_NUM_THREADS=4 python3 -B replay.py --full
~~~

The checks add the finite convolution and sieve tests, the two third-term calculations at denominator 1000, probes of the primitives, adverse examples, and both four-depth traversals at denominator 200. The base mode rebuilds the original principal terms, the initial coarse third charge and all the mass estimates. The grids mode computes the four full lower sums twice. The full mode includes all these checks and regenerates the third integral also at denominators 20000 and 60000. The full runs are CPU-intensive.

Passing the checks verifies a finite computation under the stated analytic reductions. They do not machine-check the limiting argument or prove external theorems.

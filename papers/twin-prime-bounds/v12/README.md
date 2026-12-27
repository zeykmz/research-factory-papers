# Upper bounds for twin primes by ordered integration and early stopping

**Version 12 · 27 December 2026 · AI-assisted research preprint · Unrefereed**

[Paper](paper.pdf) · [Reproduction archive](reproduction.zip) · [Argument](main.md) · [Release manifest](release-manifest.json)

Let \(\pi_2(X)\) count primes \(p\le X\) with \(p+2\) prime. We use the Hardy–Littlewood normalization \(2C_2X/\log^2 X\), with \(C_2=\prod_{\ell>2}(1-1/(\ell-1)^2)\) over primes. The strongest upper coefficient for the limsup is **3.156479631190354386**, a decrease of **0.000981107466638072** from [v11](../v11/).

## A shorter route

The [short calculation](short/principal.md) through three factors gives 3.195417941452505594. [Two further pointwise estimates](short/point.md) reduce this to **3.175738523821185646**. Both figures can be checked from the short directory without numerical data from earlier releases. The proof uses the [signed distribution estimate](source/signed.md), the [split sieve and localization](sieve/note.md) and the [placement argument](short/placement.md). The latter restates the v8 construction with twice the initial margin for the localization step.

One numerical check visits 1,794,816,891 cells in the third correction. The lower grids have 203,282,998 and 608,703,014 positive increments. Two implementations agree on these counts and sums. The deficit calculation uses a polynomial convolution and a second enumeration by individual product sections. To regenerate these calculations separately, use Python 3.11, GCC with C++17 and OpenMP, 64-bit Linux and GMP development libraries.

~~~sh
python3 -B short/verify.py --full
~~~

## The stronger estimate

[Ordered integration](density/note.md) and its [arithmetic checks](density/ranges.md) recover part of the loss from uniform density bounds. The two full grid calculations agree on 2,642 nonzero pairs of leading bins counted across four depths. The new deduction is **0.000966646273776540** after excluding whole blocks touched by the earlier active selection. A [separate reconciliation](density/old_ledger.py) decodes the v6 overlap masks and checks the actual withdrawals in [all four layers](density/old_ledger.txt). The [switching argument](switch/note.md) stops selected terms after one or two factors and withdraws the corresponding later estimates. This saves **0.000014461192861532** on the earlier deficit. It leaves the separate v11 triple payment intact.

The strongest estimate starts at v11 and takes no numerical deduction from the short route. See [ledger](account.txt), [grid reweighting](density/ledger.txt), [product charges](switch/ledger.txt), [short result](short/ledger.txt) and [endpoint at scale 10^18](endpoint.txt).

## Reproduction

Extract reproduction.zip into an empty directory. Earlier source trees are nested under prior/. Keep assertions enabled. From the extracted root run

~~~sh
python3 -B verify.py --prior
python3 -B faults.py
OMP_NUM_THREADS=2 python3 -B verify.py --checks --prior
~~~

The first two commands check the current and preceding ledgers, finite sieve inequalities and ten deliberate errors. The third adds the 200-grid comparisons and two evaluations of the new price tables. To regenerate every new large calculation use

~~~sh
OMP_NUM_THREADS=2 python3 -B verify.py --full --prior
~~~

This may take hours on a small CPU. It runs both grid implementations, both product traversals and the short proof, with the same prerequisites as the short route. To repeat a single grid pair use, for example,

~~~sh
OMP_NUM_THREADS=2 python3 -B density/verify.py --full --depth 6
~~~

Earlier dependencies retain their own verification instructions. Rebuilding the PDF uses Pandoc, Typst 0.15.2 and PyMuPDF.

## Scope

The two routes share [Pascadi's Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20), classical prime distribution estimates and the analytic arguments cited above. Computational comparisons and finite negative controls cannot certify those inputs, every limiting argument, or worldwide priority. The preprint has not been submitted to a journal. This upper bound is compatible with finitely many twin primes.

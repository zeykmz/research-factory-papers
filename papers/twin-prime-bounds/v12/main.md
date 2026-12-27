# Upper bounds for twin primes by ordered integration and early stopping

Let \(\pi_2(X)\) count primes \(p\le X\) for which \(p+2\) is prime and put
\[
 \Pi_2(X)=\frac{2C_2 X}{\log^2 X},\qquad
 C_2=\prod_{\ell>2\ {\rm prime}}\left(1-\frac1{(\ell-1)^2}\right).
\]
Our strongest estimate is
\[
 \limsup_{X\to\infty}\frac{\pi_2(X)}{\Pi_2(X)}\le 3.156479631190354386.
\]
The two arguments below use the same distribution input. Their numerical deductions are separate.

## A short route for independent checking

Parts II–IV derive the analytic steps from [Pascadi's Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20), the classical Siegel–Walfisz theorem and the stated standard estimates. The distribution input applies to a signed sum. A choice of labelled subproduct must work for every applicable tail at the point in question. We fix the partition of the modulus on each small rectangle at each scale. The localization theorem also allows geometric complexity growing like any fixed power of \(\log X\).

Parts V–VI yield **3.175738523821185646** with a product-section estimate and just two pointwise lower sums. Neither the earlier production tables nor the later regional comparisons enter this calculation. The directory short contains all its numerical inputs and two implementations. The grids agree on the number of positive increments and the sum at each depth. This is a check with fewer moving parts, sharing the analytic results of Parts II–IV.

## The stronger estimate

Begin with [v11](https://github.com/zeykmz/research-factory-papers/tree/21cfdac0daf6db65f70f31574cd0ce7ab84ef6b1/papers/twin-prime-bounds/v11). Keep its triple term and every previous decision except those repriced here. Parts VII–VIII give a lower sum for the ordinary integrals from the expansion of the principal terms. Aligning earlier coordinates makes it possible to bound an integral of up to seven variables using six evaluations on a box. The remaining reciprocal density is charged using a pointwise lower bound. We remove all additional credits in the 63 leading blocks that touch any previous active replacement.

Part IX changes the cost of the *original* deficit on complete products. At the first or second prescribed factor of their shift, we may stop and forgo every later saving on that region. This changes neither the ordinary integrals nor the separate excess payment made in v11. In units of \(10^{-18}\) the calculation is
\[
 \begin{aligned}
 3157460738656992458 &-90561708500619157+90547247307757625\\
 &-966646273776540=3156479631190354386.
 \end{aligned}
\]
The first subtraction removes the entire old switched charge. The last uses only the improvement in the ordinary lower sums. All three changes are rounded outward.

The last column below gives the weighted increments in units of \(10^{-18}\) before rounding. The denominator \(N\) fixes the mesh \(1/N\). We round the sum down once.

| Depth | \(N\) | Nonzero rows | Excluded | Retained | Retained increment |
|---:|---:|---:|---:|---:|---:|
| 4 | 4800 | 568 | 63 | 505 | 36793541855248.52555 |
| 5 | 2000 | 664 | 63 | 601 | 300109168779821.71313 |
| 6 | 1000 | 701 | 62 | 639 | 410928422497913.24188 |
| 7 | 800 | 709 | 62 | 647 | 218815140643557.32038 |

## Comparison and limits

[Pascadi, p. 32](https://arxiv.org/pdf/2505.00653v2#page=32) gives 3.20254. A [working manuscript by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) reports 3.176883. The two estimates here are numerically smaller with the same normalization. These comparisons do not establish worldwide priority. The paper is unrefereed. Neither estimate gives a positive lower bound or proves infinitude.

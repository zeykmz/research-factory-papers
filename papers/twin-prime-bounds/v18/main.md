# Adaptive sieve assignments in an upper bound for twin primes

Write \(\pi_2(X)=\#\{p\le X:p,\ p+2\text{ prime}\}\) and \(C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})\), over primes \(\ell\). Our extended estimate is
\[
 L_2=\limsup_{X\to\infty}\frac{\pi_2(X)\log^2 X}{2C_2X}
 \le \mathbf{3.156024453624991470}.
\]
A shorter argument gives \(L_2\le\mathbf{3.159348665813577339}\). We use the signed sieve reduction of the [compact calculation](https://github.com/zeykmz/research-factory-papers/tree/de1eef4cdaca9a3e0bcffe449882201091321821/papers/twin-prime-bounds/v14/compact), which invokes [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20). Both estimates are upper bounds. They give no positive lower bound and leave infinitude open.

## What the order of the choices changes

On the original prime side we weight divisors of \(p+2\). The resulting polynomial may be negative on composites. Compensation requires an upper estimate for the number of labelled prime products \(W\) for which \(W-2\) is prime. To transfer a sieve term on this second side, we group some labels into a product of an appropriate length. A single grouping that must work for every continuation of the sieve is unnecessarily restrictive.

The key observation is that the weights are tested on separated boxes. After expanding the sieve, split its remaining large factors into boxes and choose the group of labels on each box. This preserves the order of the analytic estimates and the principal term. Part II exhibits an open set on which this succeeds and every fixed group fails. The finite witness excludes all 14 groups by testing 2298 assignments. Part III turns this freedom into a sufficient interval test for a continuum of continuations. The group is fixed before applying the distribution estimate. Choosing it by inspecting the congruence error would invalidate the argument.

## Combining the estimates

For the extended route use [version 17](https://github.com/zeykmz/research-factory-papers/tree/0f3c9e8a1479d0b1fab80e63c7eb14ffb0d6b8b6/papers/twin-prime-bounds/v17). For the shorter route use the separate estimate of [version 16](https://github.com/zeykmz/research-factory-papers/tree/1a2ac8776e74506b30855ca70fe60ea383be50e7/papers/twin-prime-bounds/v16). Each row of the table is an independent calculation in units of \(10^{-18}\). Subtract both entries to the right of its input.

| Route | Input | Prime side | Product side |
|:--|--:|--:|--:|
| Extended | 3156040591679242234 | 15813231160309 | 324823090455 |
| Shorter | 3159624045825177364 | 15039786861876 | 260340224738149 |

**Product side.** The shorter argument replaces the entire earlier deduction of 2463565713407567 by 2723905938145716. In the extended argument we instead compare complete estimates after continuing the sieve. Part IV distinguishes a mean credit along an affine function from a uniform lower bound. Of the 8650910 labelled sections, 1537346 have strictly increased prices. Combining the two old deductions and replacing their sum gives
\[
 379669734450662-351565064050404-27779847309803
 =324823090455 .
\]

**Prime side.** Part V improves the integral of a nonnegative gain on the same cells as [version 15](https://github.com/zeykmz/research-factory-papers/tree/89813aee73dec510c9f098756e51cb3c2848e5cd/papers/twin-prime-bounds/v15). Pairing reflected points gives a bound on their joint surplus. Only surplus still available after this step may be used in a second estimate. No inherited level changes, including on later descendants. The extended route drops increases intersecting any of the 3490 selected older cubes, then includes eligible short final intervals. With denominator \(10^5\), the increase is
\[
1496430852152979036+84892263877889538
=1581323116030868574 .
\]
Floor the new and old joint totals separately, using numerators 134819473669093005590 and 133238150553062137016. The shorter argument has no earlier cube term. It replaces the whole ordinary price, from numerator 3067931415507531614083 to 3069435394193719229196, and uses no short final intervals.

## Correction to the previous example

In the example \(k=(120,245,280,354)\), the v17 note and its small test assigned weight 1607 at index 280. That is the weight at 281. Reading the original table gives \((90836,36977,3537,0)\) and deficit **3537**. The positive deficit and the comparison of endpoint levels survive. Production programs used the original file. Their totals are unchanged. For a case in which the affine estimate wins, see \(k=(134,236,276,353)\) in the accompanying trace. Giving that estimate the full continuation credit would overstate it by 32061461 price units, prior to section weighting.

## Scope of the checks

Two traversals agree on every row of the seven grids and on the 710 groups of product sections. A third traversal checks the complete comparison with some shared component routines. An integer implementation independently checks terminal rates at 9369 recorded sections. The release includes the arithmetic, damaging edits that the checks must reject, and the earlier source chain. The analytic input remains external. These are internal replications with shared assumptions. Independent external acceptance and worldwide priority remain unresolved.

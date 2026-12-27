# A rational sieve weight for prime pairs

Let \(\pi_2(X)\) count primes \(p\le X\) for which \(p+2\) is prime. Put
\[
 C_2=\prod_{q>2\ {\rm prime}}\left(1-\frac{1}{(q-1)^2}\right),
 \qquad \Pi_2(X)=2C_2X/\log^2 X .
\]
With the analytic inputs specified below we obtain
\[
 \limsup_{X\to\infty}\frac{\pi_2(X)}{\Pi_2(X)}
 \le 3.158590715610077181 .
\]
The inequality would hold even if only finitely many pairs existed. It gives no positive lower bound on their count.

## Where the improvement comes from

A negative coefficient for integers having a factor in a given size interval saves part of an upper bound. It can also make the counting weight negative on some composite integers. To restore a majorant, we pay for the shortfall on each complete factorization. We use 31 positive rational heights with denominator 1572. The baseline rises and so does the cost of imperfect distribution at depth three. The decline in the cost of the shortfall more than pays for both.

At the same time we use the first unscheduled factor in a sieve divisor to decide how to group factors for the distribution estimate. At \((t,u,v)=(.201,.116,.095)\) the repeated-factor tests of [v6](https://github.com/zeykmz/research-factory-papers/tree/32d03d04d5f77956577969462ea3a7f8d97e0ad9/papers/twin-prime-bounds/v6) fail at a middle scale for \(J=.608\), even with no bound on the number of repetitions. The construction in Part IV works for every scale and every possible first remaining factor. The extra deduction from this change alone, at the new weights, is 0.000041218678818269.

## Directed sum

All entries are in units \(10^{-18}\). Let \(B\) be the baseline, \(C\) the initial correction for replacing the reference third level, \(G_*\) the total of the compatible principal deductions and \(S\) the switched estimate for the shortfall. The proof uses \(B+C+1-G_*+S\). The unit covers the initial cutoff error. All displayed costs are rounded up, and all deductions down.

| Upper contribution | Numerator |
|:---|---:|
| Baseline \(B\) | 3052753092067306642 |
| Third correction \(C\) | 50660193452129346 |
| Cutoff | 1 |
| Switched estimate \(S\) | 87087620103946200 |

| Principal deduction | Numerator |
|:---|---:|
| Moments at depths four to seven | 29715482536205797 |
| Three inactive terms | 640870145330222 |
| First remaining factor | 41218678818269 |
| Active terms after withdrawals | 145238447900984 |
| Short factors and depths eight and nine | 1355087732367288 |
| Depths ten and eleven | 12292472682448 |
| Total \(G_*\) | **31910190013305008** |

Subtracting the v6 result directly gives a decrease of **0.002863559711317024**. The switched estimate starts from the v4 price \(3.232508270266\) applied to the full rational mass bound of Part VIII. The resulting cost, rounded up, is 87439962369595244. The four- and five-factor credits are respectively 330563598189179 and 21778667459865. Both are already included in \(S\).

## Dependencies and status

We use the analytic framework of [v5](https://github.com/zeykmz/research-factory-papers/tree/f003f21fb1ccd592402f5d5c86289c95916acb3a/papers/twin-prime-bounds/v5), Parts VIII and IX, and the original distribution supplement. In particular the progression discrepancies are summed with signs over prescribed prime divisors. The proof uses the convolution estimates and decomposition of prime sums discussed there, including [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2) and [Maynard, §§4–5](https://arxiv.org/pdf/2006.07088v1). We incorporate the earlier proofs by reference. They are included in the source archive. Part III checks the normalization and the signs of the two parts of the sieve. The appendices give additional placement results, with no extra numerical deduction.

Pascadi's Corollary 1.4 gives 3.203 in this normalization. A separate [working calculation of Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) reports 3.176883. These comparisons do not establish priority. The present proof is unrefereed. Independent checks of finite calculations do not verify the external distribution theorems or eliminate the possibility of error in their application.

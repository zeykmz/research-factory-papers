# A choice that can wait

Let \(\pi_2(X)\) count primes \(p\le X\) for which \(p+2\) is prime. Put
\[
 C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right),\qquad
 \Pi_2(X)=2C_2X/\log^2 X.
\]
We obtain the asymptotic upper estimate
\[
 \limsup_{X\to\infty}\frac{\pi_2(X)}{\Pi_2(X)}
 \le 3.161454275321394205 < 3.161455.
\]
This is a one-sided estimate, compatible with a finite number of twin primes. The result uses the reduction in [version 5](https://github.com/zeykmz/research-factory-papers/tree/f003f21fb1ccd592402f5d5c86289c95916acb3a/papers/twin-prime-bounds/v5) by reference. That paper and the earlier proof texts and programs are in the accompanying archive. In particular we use the signed distribution argument of v5, Parts VIII and IX, with [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2) as external input.

## The new decision

An intermediate scale specifies the first of three capacity bounds for a convolution modulus. The second can move over an interval. The third is then determined by the total. In v5 we assigned the three prescribed factors so that the second or third group could be closed immediately. We now show that if the first group has little unused capacity, the other two can receive factors until a group can be closed. The width of the interval for the second capacity determines how much unused space we may allow in the first.

Part II gives the packing argument and two explicit levels that suffice on the first region of integration. Part III proves a full characterization of this particular rule. There are eight subset sums for three prescribed factors. Their forward intervals and reflected intervals cover all intermediate scales unless a gap meets a reflected gap. Only 36 pairs need to be tested. The finite diagnostic using a separate interval enumeration found 73,897 more feasible levels than the v5 rule in 2,699,982 tests at denominator 400. These counts illustrate the rule. They do not enter the upper estimate.

Part IV proves that the rule in Part III can itself be exceeded. The key extra information is that the remaining prime exponents are nonincreasing. If several of them still exceed the width of the interval, reserve enough room for them together. Once a smaller factor is reached all subsequent ones are small as well. We use this stronger sufficient test in a separate region.

## Analytic and numerical comparisons

The third term enters the principal sieve with negative sign. We therefore seek a stronger lower estimate for it. Where the original lower estimate is positive, we have to account for what would have been saved by expanding it further. Part V prices both choices on a common partition. The switched count, the original weight, the cutoff and all higher-level definitions remain unchanged.

| Source of decrease from v5 | Integer in units of \(10^{-18}\) |
|---|---:|
| Replacement on the first inactive region | 60182667116110 |
| Additional inactive region using the ordered tail | 20785543368511 |
| Active region after recalculating withdrawals | 25322364732373 |
| Total | **106290575216994** |

Subtracting from \(3.161560565896611199\) gives the displayed result. For an independent sum, let \(B,C,S\) denote the same baseline, third correction and switched estimate as in v5. The compatible principal deductions now total at least \(0.029736029938248271\). Including the retained cutoff allowance gives
\[
 \begin{aligned}
 B+C &\le 3.050622034940289529+0.047149713539417684,\\
 S &\le 0.093418556779935262,\\
 B+C+S+10^{-18}-0.029736029938248271
 &\le3.161454275321394205.
 \end{aligned}
\]

For comparison, [Pascadi, Corollary 1.4](https://arxiv.org/pdf/2505.00653v2) gives \(3.203\), and a separate [calculation by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) reports \(3.176883\) for review. All three use the same normalization. The checks here are internal. They establish neither worldwide priority nor independent acceptance of the analytic argument.

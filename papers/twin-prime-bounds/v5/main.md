# A sharp rule for three prime factors

Let \(\pi_2(X)\) count primes \(p\le X\) such that \(p+2\) is prime. Write
\[
 C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right),
 \qquad \Pi_2(X)=\frac{2C_2X}{\log^2 X}.
\]
Our upper estimate is
\[
 \limsup_{X\to\infty}\frac{\pi_2(X)}{\Pi_2(X)}
 \le 3.161560565896611199 < 3.161561 .
\]
As in [version 4](https://github.com/zeykmz/research-factory-papers/tree/0e39d3bcdc3b871466acaebb09dca0c693baf374/papers/twin-prime-bounds/v4), the argument uses an analytic distribution theorem and computer-assisted bounds for integrals. The estimate permits a finite number of twin primes.

## Why the scale matters

Three prime divisors with decreasing exponents \(t,u,v\) have to fit into a factorization of the modulus of a congruence. The admissible sizes of the groups vary with an intermediate scale in a bilinear sum. One fixed choice of factors for a group can work for small and large scales but fail in between. Part II bridges that interval by first fixing \(t\) and then \(u\) in the third group. The width available for this change is \((5-8J)/3\) at level \(J\). It must cover the distance \(t-u\). Together with two other tests this gives the limiting level
\[
 J_*=\min\left\{\frac{1+u+v}{2},\ 1-\frac32(u+v),\
           1-t-u,\ \frac{5-3(t-u)}8\right\}.
\]
We prove necessity as well as sufficiency for a precise assignment rule above the previous levels. This optimality is restricted to that rule. There may be stronger methods that use later factors to choose all three groups jointly.

For example at \((t,u,v)=(.210,.175,.074)\) the previous level .605 falls below the threshold .607 for a nonzero lower sieve. The new level .611875 crosses that threshold. Part III integrates this effect and accounts for what a changed third term displaces. Parts IV and V improve the remaining lower sums by slicing the domains according to the sum of intermediate exponents. Parts VI and VII bound the original integrals more closely.

## Reduction and proof dependencies

We use [v3](https://github.com/zeykmz/research-factory-papers/tree/ad07d0357900bbfe7df64da505ab91bfb9b091c1/papers/twin-prime-bounds/v3) and v4 by reference with the changes below. Their proof texts, including [the distribution supplement](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/supplement.md), are in the archive. Use the weights \(7,6,5,4,3,2,1,0\) on bins starting at \(0,.125,.155,.180,.200,.250,.261,.277\). Let \(g(t,u)=(w(t)+w(u)-7)_+\) and \(t_i\) be the decreasing exponents of the prime factors of \(p+2\) to base \(X\). On the set sifted to \(X^{1/8}\) take
\[
 R=7-\sum_i w(t_i)+\sum_{i<j}g(t_i,t_j).
\]
Then \((R+(-R)_+)/7\) majorizes the indicator of primality for large \(p+2\). The first term gives the principal sieve and the deficit gives the switched count. The auxiliary cutoff in the principal expansion remains \(h=.001\). Estimates for the separate steps use Buchstab's identity with a fixed inherited level. Improving an integral bound for the change in level leaves later differences intact. Changing where to stop the expansion requires the separate accounting in Part III.

Parts VIII and IX give two complementary checks of the transfer to [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2). Part VIII treats signed discrepancy sums with prescribed divisors and also gives elementary placements to reduce dependence on later factorization propositions. Part IX isolates a point requiring a fuller argument in v4. An estimate with the divisors of \(W-2\) fixed gives no localization in the prime factors of \(W\) itself. Before expanding in divisors of the shift, cover each exceptional product strip by rectangles and apply a uniform empty-prefix upper estimate on each. Its cost is proportional to the section mass. This handles the internal cuts in the switched integral without a new numerical charge. We retain the v4 switched value throughout.

## Directed arithmetic

All entries are integers in units of \(10^{-18}\). The reductions compare complete alternatives, including withdrawals.

| Source of decrease from v4 | Numerator |
|---|---:|
| Baseline and third correction | 3835957296986 |
| New third estimate where the original lower sieve vanishes | 105661639345892 |
| Replacing the v4 decision for active third terms | 23695417452553 |
| Short last factors at depths four through seven | 382179494695596 |
| Replacing the eighth and ninth lower sums | 175663245347156 |
| Total | **691035754138183** |

The prior endpoint was \(3.162251601650749382\). For a second calculation let \(B,C\) be the bounds in Parts VI and VII, \(S\) the v4 switched bound and \(G\) the sum of all compatible principal deductions. Starting with the v3 placements and moment sums, add the two net deductions from Part III relative to v3, the six new lower sums and the two v4 terms at depths ten and eleven. This gives
\[
 \begin{aligned}
 B+C+10^{-18}&\le 3.050622034940289529+0.047149713539417684+10^{-18},\\
 S&\le 0.093418556779935262,\qquad G\ge0.029629739363031277,\\
 B+C+10^{-18}+S-G&\le3.161560565896611199 .
 \end{aligned}
\]
The extra unit pays for the unchanged cutoff. The verification script checks both calculations. It also reconstructs the finite choice and prices the selected cubes independently.

For comparison, the separate [Mingus calculation](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) reports \(3.176883\) with the same denominator. It is labeled as a result for review. Comparing numbers and repeating finite computations cannot establish priority or certify the transfer of the analytic estimates. The arguments here remain subject to external scrutiny.

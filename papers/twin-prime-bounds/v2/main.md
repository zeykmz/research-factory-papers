# A smaller upper coefficient for the twin-prime count

Let \(\pi_2(X)\) count primes \(p\le X\) for which \(p+2\) is also prime. Write
\[
 C_2=\prod_{p>2}(1-(p-1)^{-2}),\qquad
 \Pi_2(X)=2C_2X/\log^2 X .
\]
**Claim of this preprint.** The sieve argument described here gives
\[
 \limsup_{X\to\infty}\pi_2(X)/\Pi_2(X)
 \le 3.164762200427594469 < 3.164763.
\]
The estimate is one-sided. It is consistent with finitely many twin primes. The computation bounds explicit integrals. Its implication for primes requires the application of distribution results explained below.

## What changes in the argument

This paper extends [the first version](https://github.com/zeykmz/research-factory-papers/tree/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1), referred to as v1. The [starting sieve](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/note.md), [distribution supplement](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/supplement.md), [fourth and fifth levels](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/refinement.md) and [switched density bound](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/switch_linear.md) form part of the argument by reference. In particular we use the convolution estimates and factor placement in [Pascadi, version 2](https://arxiv.org/pdf/2505.00653v2), with the separation of the sieve weights and the treatment of the other ranges as in the supplement. The analytic question is whether those estimates apply after the specified factors have been selected. Integer computations alone cannot decide it.

There are two changes of substance. We continue the Buchstab expansion past five factors both for the main sieve and after switching. We also change the last two cut points of the starting weight. All deeper improvements on the main side occur below the first changed interval. This permits a new integration of the baseline and the switched part while preserving the other integrals exactly.

## The weight and its admissible range

Let \(a=1/8,\ h=1/1000,\ b=.277\). For the logarithmic exponent \(t\) of a prime divisor of \(n=p+2\), use the following left-closed bins. The last bin includes 1.

| \(1000t\) | [0,125) | [125,155) | [155,180) | [180,200) | [200,250) | [250,261) | [261,277) | [277,1000] |
|---|---|---|---|---|---|---|---|---|
| \(w(t)\) | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |

Take \(n\le X\), at an endpoint cost of at most two pairs. On numbers with all prime factors at least \(X^a\) put
\[
 g(t,u)=(w(t)+w(u)-7)_+,\quad
 R=7-\sum_i w(t_i)+\sum_{i<j}g(t_i,t_j),\qquad D=(-R)_+.
\]
The majorant \((R+D)/7\) is nonnegative and equals one on primes above \(X^b\). Discarding small integers and repetitions of primes at least \(X^h\) in the relevant counts costs \(O_h(X^b+X^{1-h})\) by bounded multiplicity. A positive deficit requires at least three nonzero weights. With just three factors this forces \(n\le X^{3b}=X^{.831}\), negligible. On the full section \(\sum t_i=1\) with each \(t_i\ge a\), eight factors have zero section measure and no distinct-prime realization. The remaining values are \(4\le r\le7\).

Put \(T(t)=\min((1+t)/2,1-3t/2)\) and \(L(t)=\min(5/8,1-3t/2)\). We still have \(2t<T(t)\) on the one-factor support since \(b<2/7\). For \(u<t\) with \(g>0\), check \(t+2u<T(t)\). Below \(1/4\) the bin tests of v1 are unchanged. At and above \(1/4\) the respective upper endpoints of \(u\) are .155 and .125. Thus \(5t+4u\) is at most 1.925 and 1.885 in the two ranges, respectively. Everywhere \(t+u\le .43\), leaving room for the positive boundary-strip estimate with level .47. The one-factor reference argument has minimum at least \((.5845-.277)/a=2.46\), and the pair argument exceeds one by the bin tests. These replace the original bounds involving .275. The changes need no enlargement of the exponent range in the distribution proposition.

## Main integral and signed increments

With \(F,f\) normalized as in Part II the reference integral is
\[
 B=\frac{F(5)}a-\int_a^b\frac{w(t)}{7at}f\left(\frac{L(t)-t}{a}\right)dt
 +\int_{a<u<t<b}\frac{g(t,u)}{7atu}F\left(\frac{L(t)-t-u}{a}\right)dt\,du .
\]
Only positive weights are integrated. The collapsed reference and the available third level coincide for \(t>1/4\), where both are \(T(t)\). Consequently the entire difference integral \(C\) of v1, and all subsequent gains \(G_j\) on it, involve only \(t<1/4\). Part II gives the enclosure of \(C\). Its displayed baseline is an original-weight control. For the present \(B\) use the identical chord argument with the new bins and argument floor 2.46. At cutoff \(h\) all relevant arguments are at least 70, since \(T\ge.5\) on the support and \(t+u\le.43\). The loss is bounded by
\[
 1000(1+\log277+\tfrac12\log^2 277)\,2/70! <10^{-50}.
\]
We charge one unit at scale \(10^{-18}\).

For \(j=4,5,6,7\), write \(\sigma_j=\sum_{i\le j}t_i\). On the region defined by v1 for \(j=4,5\) and Part III for \(j=6,7\), set \(s_i=(H_i-\sigma_j)/t_j\). The gains integrate
\[
 \frac{g(t_1,t_2)}{7t_j}\prod_{i=1}^j\frac{dt_i}{t_i}
 \ \times\
 \begin{cases} F(s_{j-1})-F(s_j)& j\ \text{even},\\
 f(s_j)-f(s_{j-1})& j\ \text{odd}.
 \end{cases}
\]
The difference at each step replaces the inherited estimate by one at a better level. Expanding a subsequent term at that inherited level first is an identity. This explains why gains at successive depths add even on overlapping projections. Each integral uses only one mesh in the final sum. In particular a lower sum on a coarse mesh does not restrict the domains available to later depths.

The code for depths four and five applies the reflected lower sum in Part III with the parent levels \(H_3,H_4\). At depth four the new position is joined to one of the sets
\[
 \{1\},\ \{2\},\ \{1,2\},\ \{1,3\},\ \{2,3\}.
\]
At five all nonempty earlier subsets are used. The third-prefix activity test is imposed at the upper corner with an eligible witness. For a level attained by a fixed candidate, subtracting \(\sigma_3+2t_3\) makes each affine piece coordinatewise nonincreasing. The conditional tests persist downward. At five use the additional parent threshold \(\sigma_4+3t_5\) exactly as at seven. The first two depths discard some boxes using a bound on the sum of reflected parent levels, the last two using a bound on an individual level. Such omissions remove only nonnegative gains.

For both direct grids every index plus one is at most 1500. The first four denominator factors with multiplicity are bounded by \(7\cdot24\cdot1500^4\) in signed 64-bit arithmetic. The denominator including the last repeated factor and the reflection is at most \(14\cdot120\cdot1500^6\) in signed 128-bit arithmetic. Numerators are at most \(10^5\cdot6000\cdot7\cdot4\cdot10^{13}\). The final index in the inner array is below 750. The gains are nonnegative and their sum is bounded by \(C\) by comparison with the reference levels.

## Switching on the full factorization

The density for \(D/7\) is integrated on \(\sum t_i=1\) with measure \(dt_1\cdots dt_{r-1}/\prod_i t_i\) and the usual permutation divisor \(r!\) on labelled coordinates. In each contributing box at least one coordinate is in a bin below .25. Otherwise \(r\ge4\) and the lower endpoints sum to at least 1, so the section has zero measure. This fixes one eligible coordinate throughout the box for Part IV, even after extending the last bin of positive weight. Boundary terms use fixed slack before the limiting section is taken.

The program for the mass uses the reciprocal chords and Eulerian sections of v1 on grid 6000. As an independent check on coefficient extraction we evaluate the ordinary product \(\prod_i(U_i+zV_i)\) of the bin polynomials at integers \(0\le z\le r\). For any resulting coefficient polynomial \(P\), the constant and linear terms are \(P(0)\) and
\[
 P'(0)=\sum_{m=1}^r(-1)^{m-1}\Delta^mP(0)/m,
\]
by differentiating the Newton interpolation formula. This gives the same exact fraction as multiplication modulo \(z^2\). The enumeration gives 44 positive bin profiles at length four, 56 at five and none at six or seven. The resulting total \(M\) already includes the deficit and the factor \(1/7\). For each multiset of bins the permutation factor is the reciprocal of the product of repeated-bin factorials. We obtain
\[
 M\le .029020843042,\qquad K\le 3.238255534401.
\]
Here \(K\) is the first-stage price for a sift to exponent .2 from Part IV. It includes its own cutoff allowance. Its construction is independent of the weight on the outside of that integral.

On a finer partition of the original weight bins, now at denominator 1000, use the better of the direct upper price and the first-stage price less the rational bonus in Part IV. The credit is the difference from the displayed uniform price, multiplied by a lower estimate for cell mass. The integrand \(1/\prod t_i\) is convex on positive coordinates by log-convexity, so its value at the section mean suffices. For sorted cells the divisor is the product of repeated-index factorials. The use of distinct meshes for upper mass and lower credit is valid because both bound integrals over the whole section. The two independent enumerations give the same integers.

| Factors | Sorted cells with deficit | Direct credit | Best credit |
|---:|---:|---:|---:|
| 4 | 1247838 | 184658073467910 | 249784629481397 |
| 5 | 6538694 | 31134028675997 | 33906132837731 |

Credits are in units of \(10^{-18}\). Only the last column is subtracted. Thus the switched contribution satisfies
\[
 S\le .029020843042\cdot3.238255534401-.000283690762319128
 \le .093693214831420125.
\]
The original-weight result in Part IV serves only as a control. No additional weight factor or price reduction is taken.

## Final sum and scope

The following directed numerators are in units of \(10^{-18}\).

| Term | Grid | Direction | Numerator |
|---|---:|---|---:|
| \(B\) | 60000 | upper | 3050622048093882176 |
| \(C\) | 8000, two splits | upper | 47153536343122023 |
| Cutoff | | upper | 1 |
| \(G_4\) | 6000 | lower | 12313534926414374 |
| \(G_5\) | 2600 | lower | 10979617171380203 |
| \(G_6\) | 1200 | lower | 2833594108899603 |
| \(G_7\) | 800 | lower | 579852634135676 |
| \(S\) | 6000 and 1000 | upper | 93693214831420125 |

Hence
\[
 B+C+10^{-18}+S-\sum_{j=4}^7G_j\le 3.164762200427594469 .
\]
This is smaller than the v1 direct enclosure \(3.174338094656696315\) by \(0.009575894229101846\). It also improves the v1 alternative \(3.173112103139756006\), without importing a table of switched prices. For context the [public computation by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) reports \(3.176883\) in the same normalization. The comparison is with specified public numbers. It makes no claim of exhaustive priority.

For reproducibility the archive includes a second section count using complementary subsets and a different order of enumeration, an independent low-resolution implementation of all four gains, and decimal checks of two thousand quadrature cells. The latter checks are diagnostic. The main arithmetic uses directed integer bounds. All these checks were conducted within this project. They do not give external validation or a formal proof of the distribution argument.

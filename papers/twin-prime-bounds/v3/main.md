# The argument and the final bound

Let \(\pi_2(X)\) count primes \(p\le X\) for which \(p+2\) is prime, and put
\[
 C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right),\qquad
 \Pi_2(X)=\frac{2 C_2 X}{\log^2 X}.
\]
**Claim of this preprint.** The argument gives
\[
 \limsup_{X\to\infty}\frac{\pi_2(X)}{\Pi_2(X)}\le 3.162421923408093935 < 3.162422.
\]
This is an upper estimate only. It is consistent with finitely many twin primes. The reduction from prime counts to definite integrals depends on the distribution arguments specified below. The finite computations evaluate bounds on those integrals.

## Why a different placement helps

In the convolution estimate used by the sieve we must assign the prime factors of a modulus to three groups subject to size constraints. An earlier sufficient test kept a particular selected subproduct fixed in the second group. If a remaining prime fit in neither of the other two groups, the test could fail. Part II shows that at the first failure one can close the third group with that prime, revise the second group and finish by placing the suffix in two groups. Which assignment works can depend on the scale of the convolution variable. The sum of the assigned sizes and the separate inequalities of the convolution estimate are checked together.

For an example take the logarithmic prime exponents \((t,u,v)=(.192,.154,.085)\). The original and improved levels can be evaluated from the explicit formulas of Part II. The level is \(H_3=.596\), below the activity threshold \(t+u+3v=.601\). With \(A=u+v=.239\) the new level can approach \(\min(.6195,1-2t)=.616\). The original complementary test fails because \(A+2t=.623\). The new lower-sieve argument approaches \((.616-.431)/.085>2\). The inequalities hold on an open neighborhood.

Two other changes improve the integrated estimate. First, instead of bounding each factor in an integral by its most adverse endpoint, we average a function argument and a chord over a box. This is useful when the parent and child levels differ by much less than a typical variation across the box. Second, on a restricted region the parent level has a three-term upper envelope independent of the number of subset choices. This permits grouping several coordinates before the last integration and reaching depth nine.

## Analytic inputs and notation

This paper continues [version 2](https://github.com/zeykmz/research-factory-papers/tree/c1c629edccb59cdb436278769708dd84cd66c770/papers/twin-prime-bounds/v2). We incorporate its definitions of \(B,C,H_j,G_j\), the [original majorant](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/note.md) with the two changes of bins in v2, and the [distribution supplement](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/supplement.md). The principal external inputs are [Pascadi, §§4–5](https://arxiv.org/pdf/2505.00653v2) and [Maynard, §§4–5](https://arxiv.org/pdf/2006.07088v1). The source archive includes the relevant earlier proof texts. We refer to version 2 as v2 throughout.

For clarity, the weights on the consecutive bins with left endpoints
\[
 0,\quad .125,\quad .155,\quad .180,\quad .200,\quad .250,\quad .261,\quad .277
\]
are \(7,6,5,4,3,2,1,0\). For \(n=p+2\), work on the set sifted to \(X^{1/8}\). With \(t_i\) the decreasing exponents of its prime factors set
\[
 g(t,u)=(w(t)+w(u)-7)_+,\quad
 R=7-\sum_i w(t_i)+\sum_{i<j}g(t_i,t_j),\qquad D=(-R)_+.
\]
The nonnegative weight \((R+D)/7\) is one on the large primes. The switched term \(S\) bounds the normalized contribution of \(D/7\) using the full factorization. It is computed separately from the terms of \(R/7\).

On the main side write \(h=.001\), \(\sigma_j=\sum_{i=1}^jt_i\), \(T(t)=\min((1+t)/2,1-3t/2)\). The dimension-one sieve functions are divided by \(e^\gamma\). Thus \(F(s)=2/s\) on \([1,3]\), \(f(s)=0\) up to 2, and beyond these initial intervals
\[
 (sF(s))'=f(s-1),\qquad (sf(s))'=F(s-1).
\]
The original third level \(H_3\) is as in v2. For \(j\ge4\) the later levels \(H_j\) are successive maxima with eligible new candidates. With
\[
 a_j=(H_{j-1}-\sigma_j)/t_j,\quad b_j=(H_j-\sigma_j)/t_j,
\]
the gain \(G_j\) integrates
\[
 \frac{g(t_1,t_2)}{7t_j}\prod_{i=1}^j\frac{dt_i}{t_i}
 \ \times\
 \begin{cases}
 F(a_j)-F(b_j)&j\ \mathrm{even},\\
 f(b_j)-f(a_j)&j\ \mathrm{odd}.
 \end{cases}
\]
In this formula keep the original levels at the preceding steps. Each gain measures the change at one depth after expanding the previous count by Buchstab's identity at its fixed inherited level. In particular, estimating a gain on some cells only does not change the level inherited by later terms.

## Combining the regions

Put \(t=t_1,\ u=t_2,\ v=t_3\). We retain the v2 baseline \(B\) and triple correction \(C\) before any deeper gains. The cutoff costs at most \(10^{-18}\) by v2, Part II. The sharp third-level deductions of Part II of the present paper are denoted by \(J\). The following partition is important.

- On the first region of Part II the original third lower estimate vanishes, so the old expansions below it have no credit. The replacement lower bound can be used there without changing any later sum.
- On the second region of Part II, \(t<.2\) and \(t+4u\ge.98\). For new coordinates at least .02 the old allowed masks cannot improve the inherited third level. The inequalities in Part II also exclude positive uniformly eligible improving masks on cells meeting this region. Thus Part III takes no positive credit there. Parts IV and V require \(t\ge.2\).
- Outside those changes, use Part III for \(4\le j\le7\) and \(t_j\ge.02\), and Part IV for a subset of \(t_j<.02\) at the same depths. For depths eight and nine use Part V. Terms of different depths are successive differences. Within a depth the last-coordinate ranges are disjoint.
- Part VI replaces the entire switched term. All comparisons inside a region there take the better of the competing estimates. The main-side deduction \(J\) is never subtracted from the switched contribution.

All boundary planes may be approached with positive slack before taking limits, as in the distribution supplement. The region tests for the third changes can also be imposed before the subsequent expansions because they depend only on the first three coordinates.

## Arithmetic at scale \(10^{18}\)

The two components of \(J\) are 386301355657086 and 3185297498291. The following are lower numerators. At depths eight and nine the sole entry uses the restricted region of Part V.

| Depth | Part III | Part IV | Part V |
|---:|---:|---:|---:|
| 4 | 12533314822768771 | 8770817407 | — |
| 5 | 11507070752434809 | 10791652581550 | — |
| 6 | 2907783547335708 | 99135499229299 | — |
| 7 | 704636867127901 | 369087640824216 | — |
| 8 | — | — | 224818387317999 |
| 9 | — | — | 63508368976322 |

The total \(J+\sum_{j=4}^9 G_j\) is bounded below by \(0.028809642962569359\). All raw density estimates have been replaced by their corrected values exactly once. Combining the directed bounds gives
\[
 \begin{aligned}
 B&\le 3.050622048093882176,\\
 C&\le 0.047153536343122023,\\
 S&\le 0.093455981933659094,\\
 B+C+10^{-18}+S-J-\sum_{j=4}^{9}G_j&\le 3.162421923408093935.
 \end{aligned}
\]
The decrease from v2 is \(0.002340277019500534\). The [working calculation by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) reports \(3.176883\) in the same normalization. Neither this comparison nor successful numerical verification establishes priority. The most important point for external review is the use of the convolution estimate after separating and reassigning factors. Part VII records the internal review of the earlier reduction.

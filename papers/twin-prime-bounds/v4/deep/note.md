# Two further extractions and integration over sums of coordinates

We continue the principal sieve after the ninth term of version 3. We retain its levels through \(H_9\), its normalization and the weights on \(1/5<t_1<1/4,\ t_2<.18\). This argument is separate from the estimate for switched products.

## Analytic change

Put \(\sigma_j=\sum_{i=1}^jt_i\) in decreasing order, and \(h=.001\). Restrict the negative ninth term to
\[
 h<t_9<\cdots<t_1<1/4,\quad t_1>1/5,\quad t_2<.18,\quad t_3<1/8,
 \qquad H_j>\sigma_j+2t_j\quad(j=3,5,7,9).
\]
Thus all the required earlier odd terms are active. The two additional positions satisfy \(h<t_{10}<t_9\) and, where applicable, \(h<t_{11}<t_{10}\).

For \(j=10,11\), define \(H_j\) as the maximum of the inherited \(H_{j-1}\) and the following eligible candidates. Select the newest position and any nonempty subset of the previous positions. Let \(A\) be their sum, \(b_1,\ldots,b_m\) the unselected terms in order, and put
\[
 T(A)=\min((1+A)/2,1-3A/2).
\]
Allow this value when \(A+\sum_{s<\ell}b_s+2b_\ell<T(A)\) for every complementary position. In the lower sums we use only the witness \(A=t_1+t_j\) but the upper bound for the parent includes all eligible candidates.

The condition \(\sigma_9+2t_{10}<H_9\) ensures an upper sieve with argument greater than one. At position eleven only a lower bound with \(H_{11}>\sigma_{10}+3t_{11}\) requires a distribution estimate. At either step the square inequalities hold at all preceding positions, and the inherited level allows the new position as an extra tail prime whenever needed. To see the selected-subset factorization, on a compact box choose \(1/2<\theta<T(A)\) and a frozen exponent \(J\le\theta-2\delta\) retaining the strict inequalities in the tests. The selected product \(d_2=X^A\) has \(2\theta-1\le A\le (2-2\theta)/3\). For \(X^{2\delta}\le Y\le X^{1/3+\delta}\), assign capacities \(YX^{-\delta}\) and \(\max(1,X^{\theta-\delta}/(Yd_2))\) to the other two groups. Place the complementary primes and then the ordered sieve tail greedily. By the displayed tests and the tail support the product of unused capacities is at least the square of the next prime, so it fits in one group. This gives [Pascadi, Lemma 5.7](https://arxiv.org/pdf/2505.00653v2). The separation into prime boxes and the small-divisor argument in the [distribution supplement](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/supplement.md) use only a bounded number of positions above \(X^h\).

Expand by Buchstab's identities
\[
 -S_9(t_9)=-S_9(h)+\sum_{h\le t_{10}<t_9} S_{10}(t_{10}),\qquad
 S_{10}(t_{10})=S_{10}(h)-\sum_{h\le t_{11}<t_{10}}S_{11}(t_{11}).
\]
Each sum runs over the prescribed primes. At a fixed parent level the comparison integrals are unchanged, by the differential equations for the normalized linear sieve functions. Raising the child level before continuing gives two successive nonnegative differences. With \(s_i^{(j)}=(H_i-\sigma_j)/t_j\), write
\[
 \Delta_{10}=F(s_9^{(10)})-F(s_{10}^{(10)}),\qquad
 \Delta_{11}=f(s_{11}^{(11)})-f(s_{10}^{(11)}).
\]
The additional deductions are
\[
 G_D=\int\frac{g(t_1,t_2)\Delta_D}{7t_1\cdots t_{D-1}t_D^2}\,dt_1\cdots dt_D,\qquad D=10,11 .
\]
Exhaust the open ninth region by compact boxes with fixed positive margins. At level transitions bound positive tenth terms on omitted strips using the inherited margin, and omit negative eleventh terms. All integrands are bounded for fixed \(h\), and the boundaries have zero volume. This deduction uses the analytic parent levels throughout, independently of the cells on which earlier gains were credited. The replacement third-level regions of version 3 have \(t_1<.2\) and are disjoint.

## Reducing the parent levels

On this region the simpler estimates
\[
 L=\max((1+t_1)/2,5/8-3t_3/8),\qquad
 L\le H_j\le\max(L,1-3(t_1+t_{D-1})/2)\quad(3\le j<D)
\]
follow directly from the selected-subset rules. A candidate omitting \(t_1\) must pass \(A+2t_1<T(A)\), so \(A<1-4t_1\le t_1\). Its value is at most \(T(t_1)\). Every other selected sum besides \(t_1\) alone contains \(t_1\) and at least one further term of size at least \(t_{D-1}\). The extra third minimum is \(5/8-3t_3/8\) since \(1-2t_2>.64\).

Use fine denominator \(C=BN\) for the first and last positions, with lower indices \(i,r\), and middle denominator \(N\) with upper indices \(y_2\ge\cdots\ge y_{D-1}\). Keep \(r\ge Bk_0,\ r<B(v-1)\), where \(v=y_{D-1}\) and \(k_0/N\ge h\). Put \(k=y_3,\ m=D-2,\ S=\sum y_j,\ P_j=\sum_{2\le a<j}y_a\). In units of \(1/(8C)\), take
\[
 L_0=\max(4(C+i+1),5C-3Bk),\quad
 H=\max(4(C+i+1),5C-3B(k-1),8C-12(i+B(v-1))).
\]
Thus \(H\) bounds the parent above and \(L_0\) is a lower witness at the upper corner. After subtracting the first exponent the latter test is coordinatewise nonincreasing.

Put \(w=v\) for \(D=10\) and \(w=v-1\) for \(D=11\). Group middle tuples by \(k,v,S\) and the additional integer
\[
 b=\max\left(\max_{j=3,5,7,9}(P_j+3y_j),\
         \max_{j=2,4,6,8}(P_j+2y_j+w)\right).
\]
Require \(8(i+1+Bb)<L_0\). The odd tests certify all four activity conditions. They also cover the complementary square tests there, since \(t_D<t_j\). The even tests cover the other complementary positions through eight. With \(T_C(x)=\min(4(C+x),8C-12x)\), set \(V=\min(T_C(i+r),T_C(i+r+2))\). Concavity gives this lower witness for the selected pair whenever eligible. We require \(V>H\), hence \(V>L_0\).

## Slicing by the middle sum

Write \(Nt_j=y_j-1+x_j\) in the middle positions. Decompose their unit cube by
\[
 \ell\le\sum_{2\le j<D}x_j<\ell+1,\qquad 0\le\ell<m.
\]
The unrestricted volume of a slice is \(A(m,\ell)/m!\), where \(A(m,\ell)\) is the Eulerian number. This follows by differencing the two inclusion-exclusion formulas for the volume of a truncated simplex. With \(p\) the product of factorials of equal-index multiplicities, ordering the coordinates within equal runs divides the volume by \(p\). The slice and the product of the reciprocal weights are invariant under those permutations.

Throughout a slice,
\[
 u=i+B(S-m+\ell)\le C\sigma_{D-1}\le U=u+B+1.
\]
At even depth put \(E=H\). At odd depth put \(E=\max(H,8(U+3(r+1)))\) and additionally require \(V>8(U+Bv+r+1)\). This last test is the complementary square condition at position ten, since its left-hand exponent is \(\sigma_{10}+t_{10}+t_{11}\). Retain \(V>E\). The clipped odd parent argument is thus covered even where its original lower function vanishes.

Use the linear sieve table of version 2 with mesh \(1/200000\), scale \(10^{13}\), error 2000 units, endpoint 12. An upper starting argument is \((H-8u)/(8r)-1\), clipped below at 2 for odd depth. Round it up to the mesh. The argument increment is at least \((V-E)/(8(r+1))\), rounded down. Cap the terminal argument at 12, omitting starting values at least 12. Take the decrease of the upper table at even depth or the increase of the lower table at odd depth, subtract 4000 and clip below at zero. The result \(d_{\ell r}\) is a lower numerator by convexity of decreasing \(F\) and concavity of increasing \(f\) on \([2,\infty)\), with convexity of \(F\) valid also down to 1. An omitted slice receives zero.

The lower functions and the eligibility conditions just used hold uniformly on a whole ordered slice. We may therefore average its reciprocal density. On the full slice each \(1-x_j\) has expectation at least \(n/m\), where \(n=m-\ell-1\), by exchangeability. Convexity of the product of reciprocals on positive coordinates, followed by convexity of \(y\mapsto\log(y/(y-n/m))\), gives
\[
 \mathbb E\prod_{j=2}^{D-1}\frac{y_j}{y_j-1+x_j}
 \ge\prod_j\frac{y_j}{y_j-n/m}
 \ge (1-n/S)^{-m}
 \ge 1+\frac{mn}{S}+\frac{m(m+1)n^2}{2S^2}.
\]
The average is unchanged by imposing the equal-run orders. Let \(a_\ell\) be the floor of the last expression times \(10^5 A(m,\ell)/m!\). The product \(a_\ell d_{\ell r}\) is already scaled by \(10^{18}\).

## Integer sum

The three possible weights \(g\) are \(3,2,1\) for the successive second-coordinate bins cut at .125, .155 and .18. With \(R=2^{60}\) compute
\[
 z=\left\lfloor\frac{Rg}{p\prod_{j=2}^{D-1}y_j}\right\rfloor,\qquad
 q=\left\lfloor\frac{2C}{7(2i+1)}\sum_r
  \left\lfloor\frac{\sum_\ell a_\ell d_{\ell r}}{r(r+1)}\right\rfloor\right\rfloor.
\]
The inner factor is exact integration of the last inverse square. The first reciprocal uses Jensen's inequality. Successive integer divisions give the exact stated floor for \(z\). For fixed \(i,k,v,S\) let \(Z\) sum \(z\) over the middle tuples that pass the test in \(b\). All later tests and the value \(q\) are independent of the intervening coordinates. Credit \(\lfloor qZ/R\rfloor\) once for this group. Remaining loop restrictions only omit nonnegative terms.

For \(k_0\ge3\) one has \(S\ge5m\), so the quadratic density factor is less than 4.1. As the table values are bounded by \(2\cdot10^{13}\) by induction, each slice sum over \(\ell\) is at most \(8.2\cdot10^{18}\). Telescoping over \(r\ge6\) bounds the inner accumulation by \(8.2\cdot10^{18}/6\). Thus \(q<2\cdot10^{18}\) in signed 64 bits. The program checks \(Z\le20R\), and the product fits signed 128 bits. Even before the check, \(\max(108^9,144^8)\cdot3R<2^{127}\) bounds each accumulated bucket for \(N\le800\) at depth ten and \(N\le600\) at eleven. The total fits signed 64 bits by bounding all gains by the original three-factor loss via comparison with the constant reference level \(5/8\).

## Verification

Use GCC with signed 128-bit integers, OpenMP and assertions enabled. The small checks compare a grouped computation with a direct enumeration using lower indices, explicit multiplicities, a map of accepted tuples and independent inclusion-exclusion for each slice. The latter also checks all parent masks on representatives of positive groups. An early test of the cross-check used cumulative volumes instead of individual slices. Differencing requires the binomial coefficient with upper index \(m+1\). After this correction all six values agree. The production code uses the Eulerian numbers directly.

~~~sh
python3 replay.py
OMP_NUM_THREADS=2 python3 replay.py --fine
~~~

The last option also reproduces the production grids. Data lines give the depth, middle denominator, refinement factor, minimum index and lower numerator.

| Depth | Middle grid | Fine grid | Lower numerator |
|---:|---:|---:|---:|
| 10 | 800 | 5600 | 19096291412060 |
| 11 | 600 | 6000 | 10586914512378 |

Both lower cutoffs are .005. The numerators are in units of \(10^{-18}\), giving
\[
 G_{10}+G_{11}\ge 0.000029683205924438 .
\]

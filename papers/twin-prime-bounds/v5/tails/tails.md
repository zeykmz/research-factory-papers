# Lower sums for the short last factor, depths four to seven

This section replaces the four entries of [v3, Part IV](https://github.com/zeykmz/research-factory-papers/blob/ad07d0357900bbfe7df64da505ab91bfb9b091c1/papers/twin-prime-bounds/v3/small/wedge.md). The parent levels, child candidates and signed Buchstab identities are unchanged. We integrate by slices of the middle coordinates. In particular an odd-depth cell can pass a complementary square test on part of its domain even if the test fails at the upper corner. The conditional means of the reciprocal factors give a second improvement.

## Domain and signs

At \(D=4,5,6,7\), take \(t_1>\cdots>t_D\) with
\[
 .2\le t_1<.25,\quad t_2<.18,\quad t_3<.125,\quad .001\le t_D<.020.
\]
The second-coordinate weights \(g=(w(t_1)+w(t_2)-7)_+\) are \(3,2,1\) on the intervals split at .125 and .155. Write \(\sigma_j=\sum_{s\le j} t_s\). As in v2, require \(H_j>\sigma_j+2t_j\) at earlier odd positions \(3\le j<D\). The integral to be bounded below has measure
\[
 \frac{g\,dt_1\cdots dt_D}{7t_1\cdots t_{D-1}t_D^2}
\]
and integrand \(F(s)-F(s')\) for even \(D\) and \(f(s')-f(s)\) for odd \(D\), where \(s=(H_{D-1}-\sigma_D)/t_D\) and \(s'=(H_D-\sigma_D)/t_D\). These functions use the normalization \(F(s)=2/s\) on \([1,3]\), \(f(s)=0\) up to 2.

The last-coordinate restriction separates this estimate from the moment sums at the same depth. The first-coordinate restriction separates it from the replacements and fifth-term additions restricted to \(t_1<.2\). Subsequent depths supply successive differences at their true analytic levels, independently of which cells at lower depths receive positive numerical credit. The new sums count no change to a parent level.

Put \(T(x)=\min((1+x)/2,1-3x/2)\) and
\[
 L=\max((1+t_1)/2,(5-3t_3)/8),\qquad
 U=\max(L,1-3(t_1+t_{D-1})/2).
\]
Then \(L\le H_j\le U\) for \(3\le j<D\). Both lower witnesses occur in \(H_3\) because \(1-2t_2>.64\). A selected sum \(A\) containing \(t_1\) and any other earlier position has \(T(A)\le1-3(t_1+t_{D-1})/2\). An eligible conditional sum omitting \(t_1\) has \(A+2t_1<T(A)\), hence \(A<1-4t_1\le t_1\) and \(T(A)\le T(t_1)\). This covers the earlier conditional candidates, and the unconditional ones obey the same envelope.

Use the single child witness \(T(t_1+t_D)\), available at each of these depths when all its complementary square tests hold. For every \(2\le j<D\) that test reads
\[
 t_1+t_D+\sum_{a=2}^{j-1}t_a+2t_j<T(t_1+t_D).
\]
The previous odd activity tests imply the ordinary square tests at the intervening even positions. The odd child is credited only above its own activity threshold. This is the selected-subset construction of v2. All equalities can be approached with fixed slack and the boundary estimates used there.

## Grouping the middle coordinates

Let \(m=D-2,\ C=BN\). The first and last coordinates have lower indices \(i,r\) on grid \(C\). The middle coordinates have upper indices \(y_j\) on grid \(N\). Write
\[
 Nt_j=y_j-1+x_j,\quad 0\le x_j\le1,\qquad
 k=y_3,\quad v=y_{D-1},\quad S=\sum_{j=2}^{D-1} y_j .
\]
Order the \(y_j\) decreasingly, allowing ties. Use \(k_0+2\le v\le k\le N/8,\ y_2\le .18N\) and \(Bk_0\le r<\min(B(v-1),C/50)\). Further cuts include \(Dv\le17N/40\), \(S+(2-(D\bmod 2))v\le17N/40\), and \(i+B(v-1)>C/4\). These exclusions only remove nonnegative differences.

Put \(z=\min(v-1,N/50)\). For \(2\le j<D\) form
\[
 b_j=\sum_{a=2}^{j-1} y_a +2y_j+
 \begin{cases}y_j&j\ {\rm odd},\\ z&j\ {\rm even}.\end{cases}
\]
Let \(b\) be the maximum, **omitting \(j=D-1\) when \(D\) is odd**. Require
\[
 8(i+1+Bb)<\max(4(C+i+1),5C-3Bk).
\]
The right side is \(8C L\) at the upper corner. Since \(L-t_1\) is nonincreasing in \(t_1,t_3\), this verifies every earlier odd activity threshold. It also verifies the complementary tests for the positions in the maximum when the child level exceeds \(U\), using \(t_D\le t_j\) at odd positions and \(Nt_D\le z\) at even ones.

Slice the middle cube by
\[
 \ell\le\sum_{j=2}^{D-1}x_j<\ell+1,\qquad 0\le\ell<m.
\]
Set \(u=i+B(S-m+\ell)\) and \(u'=u+B+1\). Thus \(u\le C\sigma_{D-1}\le u'\). In level units \(1/(8C)\) use the upper parent bound and lower child witness
\[
 H=\max(4(C+i+1),5C-3B(k-1),8C-12(i+B(v-1))),
\]
\[
 V=\min(T_C(i+r),T_C(i+r+2)),\qquad T_C(x)=\min(4(C+x),8C-12x).
\]
The latter uses concavity. For odd \(D\) now require
\[
 V>8(u'+Bv+r+1).
\]
This is precisely a sufficient condition at the deferred complementary position, whose left side in ordinary exponents is \(\sigma_{D-1}+t_{D-1}+t_D\). Put \(E=H\) for even \(D\) and \(E=\max(H,8(u'+3(r+1)))\) for odd \(D\). Require \(V>E\).

## Function difference on a slice

Use \(a=(H-8u)/(8r)-1\) as upper starting argument, clipped up to 2 at odd depths. The increment, measured from the clipped start if necessary, is at least \(b'=(V-E)/(8(r+1))\). Indeed the odd case compares the new argument with the larger of the parent argument and 2. The extra term in \(E\) pays for the latter comparison.

Round \(a\) up and \(b'\) down on mesh \(1/200000\). If the rounded start reaches 12 credit zero. Otherwise cap the rounded end at 12. The v2 linear sieve table has value scale \(10^{13}\) and absolute error at most 2000 table units. Take the decrease of its upper function or the increase of its lower function as appropriate, subtract 4000, and replace a negative value by zero. Call this integer \(d_{\ell r}\), also zero on discarded slices. The direction follows from convexity and decrease of \(F\) on \([1,\infty)\) and concavity and increase of \(f\) on \([2,\infty)\).

## Exact mean of a middle slice

The volume of the unrestricted slice is \(A(m,\ell)/m!\), where
\[
 A(m,\ell)=\sum_{j=0}^{\ell}(-1)^j\binom{m+1}j(\ell+1-j)^m .
\]
This follows by differencing two simplex volumes with cube constraints. Append the coordinate \(x_*=\ell+1-\sum_j x_j\). The slice is a section of the \((m+1)\)-cube, with the last coordinate eliminated. Its probability law is invariant under coordinate permutations, since exchanging the omitted coordinate with any other coordinate has absolute Jacobian 1. Consequently
\[
 \mathbb E x_j=\frac{\ell+1}{m+1},\qquad
 c_\ell=\mathbb E(1-x_j)=\frac{m-\ell}{m+1}.
\]
The product of positive reciprocals is convex by log-convexity. Jensen on the slice and then on the convex function \(y\mapsto\log(y/(y-c_\ell))\) gives
\[
 \mathbb E\prod_j\frac{y_j}{y_j-1+x_j}
 \ \ge\ \prod_j\frac{y_j}{y_j-c_\ell}
 \ \ge\ (1-\xi_\ell)^{-m}
 \ \ge\ 1+m\xi_\ell+\frac{m(m+1)}2\xi_\ell^2,
 \qquad \xi_\ell=\frac{m(m-\ell)}{(m+1)S}.
\]
All expectations here are on the unrestricted slice. Both the product and the slice are invariant under permutations within tied runs of the \(y_j\), so the ordered integral is the unrestricted integral divided by the product \(p\) of run factorials. No individual conditional mean on the ordered slice is required.

## Directed arithmetic

Use \(R=2^{60}\), \(P=10^5\) and compute
\[
 z_0=\left\lfloor\frac{Rg}{p\prod_j y_j}\right\rfloor,\qquad
 w_\ell=\left\lfloor P\frac{A(m,\ell)}{m!}
 (1+m\xi_\ell+m(m+1)\xi_\ell^2/2)\right\rfloor .
\]
The first-coordinate reciprocal is integrated below by Jensen. For the last one the inverse square integrates exactly. After combining the two denominators this gives
\[
 q_\ell=\left\lfloor\frac{2C}{7(2i+1)}
       \sum_r\left\lfloor\frac{P d_{\ell r}}{r(r+1)}\right\rfloor\right\rfloor,
 \qquad q=\left\lfloor\frac{\sum_\ell w_\ell q_\ell}{P}\right\rfloor.
\]
For fixed \(i,k,v,S\), let \(Z\) be the sum of \(z_0\) over eligible middle tuples. Credit \(\lfloor qZ/R\rfloor\) in units of \(10^{-18}\). The cumulative sums in \(b\) evaluate \(Z\) exactly. Since \(u\) depends on \(S,\ell\) only via \(S+\ell\), the code reuses \(q_\ell\) for this combined index at fixed \(i,k,v\). The slice weights are computed separately for each \(S\). The first and last densities and the slice correction are already included. No earlier density multiplier is to be applied again.

The table entries are bounded by \(2\cdot10^{13}\) by the recurrences. Since \(r\ge2\), telescoping bounds the inner sum by \(10^{18}\). As \(S\ge3m\) and \(m\le5\), one has \(\xi_\ell\le5/18\), and \(\sum w_\ell<3.6P\). Hence \(q<2.6\cdot10^{18}\). Intermediate products involving \(2C\), \(w_\ell q_\ell\) and \(qZ\) use signed 128-bit arithmetic. For \(N\le3200\) the middle indices are at most 576. Even \(3R\cdot576^5<2^{127}\) bounds a bucket before testing its size. In a fixed group with \(m\ge3\), discard all constraints except the two fixed middle positions \(k,v\) and order on the others. The remaining run factorials are bounded by \(p\). Thus
\[
 Z/R\le\frac{3}{kv}\frac{(\sum_{j=3}^{576}1/j)^{m-2}}{(m-2)!}<12.
\]
For \(m=2\) fixing \(k\) alone gives \(Z/R\le(3/k)\sum_{j=3}^{576}1/j<6\). Therefore \(qZ<2^{127}\). The total gain fits signed 64-bit arithmetic by the v2 comparison with the constant \(5/8\) reference, bounding all positive increments together by the third correction.

## Replication and independent checks

The data lines in each file give \(D,N,B,k_0\) and the lower numerator at scale \(10^{18}\). The production code adapts the grouped computation in v3 and the Eulerian slices in v4, with the deferred test for odd depth and the exact first moment of each slice. The small-grid program enumerates tuples by lower indices, reconstructs multiplicities and threshold tests, groups them by a map, and computes each slice separately by inclusion-exclusion. It also checks the parent envelope against all earlier masks on a representative of each positive group. A first diagnostic maximized conditional candidates over their entire cell after testing only whether they could be eligible somewhere. This overestimated eligible values. The check now restricts the sum for a mask missing the first factor to \(A\le1-4t_1\) before maximizing \(T\), as required by its square test. This correction affects only the diagnostic. The Python driver also checks the conditional means independently by integrating the sum on truncated simplices.

With GCC, OpenMP, Python 3 and assertions enabled, run

~~~sh
python3 check.py
OMP_NUM_THREADS=3 python3 check.py --fine
~~~

The first command checks all four depths on each of three small grids, and checks the recorded arithmetic. The optional second command repeats all production sums. The independent tuple-by-tuple comparisons use only the small grids. Both implementations use the same normalized sieve table recurrence.

| Depth | Middle grid | First and last grid | Lower cutoff | Old numerator | New numerator |
|---:|---:|---:|---:|---:|---:|
| 4 | 2400 | 12000 | 3/2400 | 8770817407 | 10809103950 |
| 5 | 1600 | 6400 | 2/1600 | 10791652581550 | 27804875426373 |
| 6 | 1600 | 6400 | 2/1600 | 99135499229299 | 115354128092875 |
| 7 | 1800 | 7200 | 2/1800 | 369087640824216 | 718033245524870 |
| **Total** | | | | **479023563452472** | **861203058148068** |

Replacing these four entries increases the deduction by \(0.000382179494695596\). The other entries remain unchanged by this replacement.

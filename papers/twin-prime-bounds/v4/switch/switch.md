# Averaging switched estimates over product sections

We bound the seven-unit deficit contribution from prime products \(W\) for which \(W-2\) is prime. This replaces the whole switched bound of [v3, Part VI](https://github.com/zeykmz/research-factory-papers/blob/ad07d0357900bbfe7df64da505ab91bfb9b091c1/papers/twin-prime-bounds/v3/switch/switch.md). We use its distribution transfers, including the dependence on known subproducts of \(W\), and its estimates before regional gains. All exponents refer to base \(X\).

## Regional estimates for the first sift

Retain the cutoff \(c=1/5\) and the auxiliary cutoff .001. With the notation of v3, the upper price for the event \(P^-(W-2)\ge X^c\) before regional deductions is bounded by
\[
 B+C+10^{-18},\qquad B\le3.211533703347000000,\qquad C\le .054116282346118231.
\]
The first bound uses \(5F(25/8)\). The second uses the grid 8000 with two bisections. The cutoff error follows from the sieve arguments at least 100 since the first two exponents sum to less than .4.

Write \(c>t>u>v>.001\) for three prescribed prime exponents of \(W-2\), \(\sigma=t+u+v\), and \(A=H_3(t,u,v)\) for the v2 level. For the correction \(C\) we need only \(v<1/8\). A region \(R\) specifies the three hundredth intervals and whether \(A>\sigma+2v\) (active) or \(A\le\sigma+2v\) (inactive). Define regional deductions \(J_R\) as follows.

* On active regions use the four depth gains at depths 4 through 7 with the mean bounds from [v3, Part III](https://github.com/zeykmz/research-factory-papers/blob/ad07d0357900bbfe7df64da505ab91bfb9b091c1/papers/twin-prime-bounds/v3/moments/moments.md). Restrict the last coordinate to at least .02. Use \(t<c\) and the coefficient \(g/7=1\). The estimates on means only concern the levels and the functions \(F,f\). Every grid is a multiple of 100. Every contributing box is active throughout by the lower estimate on the parent at depth three. Reflections stay in that box. Summing into separate regions is therefore valid.
* On inactive regions use the first gain of [v3, Part II](https://github.com/zeykmz/research-factory-papers/blob/ad07d0357900bbfe7df64da505ab91bfb9b091c1/papers/twin-prime-bounds/v3/placement/placement.md), again with \(g=7\). Use only \(.170\le t<.200\), \(.100\le u<t\), \(.060\le v<\min(u,.110)\), \(t+4u<.980\). With \(T(a)=\min((1+a)/2,1-3a/2)\), the improved level is the larger of \(\min(T(t+v),1-2u)\) and \(\min(T(u+v),1-2t)\). The first two ordinary square tests follow from \(2t<.4\) and \(t+2u<(1+t)/2=T(t)\) by \(t+4u<.98\). Use the improvement only where this level exceeds \(\sigma+2v\). The old third lower bound there is zero. The placement lemma applies to the known product by taking a smallest prime factor as the first convolution variable. Its exponent is between \(1/8\) and \(1/4\), inside the lemma's range, and it has the distribution property used in v3, Part VI. On every retained cell the low corner certifies old inactivity. The corner integration in reciprocal \(v\) is exactly that of v3, Part II.

The two sums have disjoint support. The grids and the numerators in units of \(10^{-18}\) are

| Depth | Grid | Total |
|---:|---:|---:|
| 3 | 10000 | 1281830703051231 |
| 4 | 3600 | 19465486417872042 |
| 5 | 1600 | 10156647535199441 |
| 6 | 800 | 1990743275388668 |
| 7 | 600 | 247007495783399 |

Subtract \(\sum_R J_R=.033141715427294781\) from the initial upper bound and round upward to obtain \(K=3.232508270266\).

For a known nonempty proper subproduct with exponent \(n\), use the alternative third-term lower estimate of v3, Part VI in each region. Its gain \(U_{R,l}\) over the old third bound applies throughout \(1000n\in[l,l+1]\). We retain the same grid 4000 and the same single columns. The additional available credit over \(J_R\) is
\[
 X_{R,l}=\max(0,U_{R,l}-J_R).
\]
Both methods compare with the same old third bound. Choosing the alternative on a region forgoes the entire baseline gain there.

## Integrating a choice

Fix a sorted product cell of denominator 1000 with \(r=4\) or \(5\) indices \(k_i\ge125\), \(j=1000-\sum k_i\), \(1\le j<r\). Write the prime exponents as \((k_i+x_i)/1000\). Use the uniform probability measure on the labelled section
\[
 0\le x_i\le1,\qquad \sum_i x_i=j.
\]
For repeated indices we integrate on the whole labelled section and divide by the factorial of each multiplicity. Indeed the target and deficit are invariant under these permutations. A choice on labelled factors gives a bound on the labelled count even if the choice is asymmetric. Diagonals can be removed as in v3. Fixed cuts inside sections are justified by subdividing before the limit and omitting boundary strips by the same prefix estimate. Continuous price functions follow by increasingly fine fixed subdivisions and the same order of limits.

Set \(w(x)=1/\prod_i(k_i+x_i)\) and \(w_0=w(j/r,\ldots,j/r)\). Convexity of \(\log w\) implies \(\mathbb E w\ge w_0\). Also
\[
 \frac{w(x)}{w_0}\ge \left(1-\frac{r-j}{126r}\right)^r
 \ge \rho,\qquad \rho=\frac{126-r+j}{126}.
\]
For a credit \(q(x)\ge q_0\ge0\) we obtain
\[
 \mathbb E[w q]\ge w_0\left(q_0+\rho\,\mathbb E(q-q_0)\right).
\]
This preserves the full common credit while controlling any improvement on a part of the section.

For a subset of \(m\) positions with index sum \(a\), the scaled exponent \(z=1000n\) ranges from \(l=a+\max(0,j-r+m)\) to \(h=a+\min(j,m)\). Use only \(h\le400\) for the alternative third estimates. If \(h-l=1\), use \(X_{R,l}\). If \(h-l=2\), put \(A_0=X_{R,l}\), \(A_1=X_{R,l+1}\) and split at \(z=l+1\). Under the uniform section measure, the probability of the lower part is

* \(1/2\) for \(r=4\), when \(j=m=2\).
* \(8/11\) for \(r=5\) and \(m=j\), and \(3/11\) for \(r=5\) and \(m\ne j\).

For four variables use reflection. For five variables the width-two cases have \(j,m\in\{2,3\}\). At \(j=m=2\) the lower part has volume \(\int_0^1 s(1+2s-2s^2)\,ds/2=1/3\), by the convolution densities of sums of two and three independent unit uniforms. The full section has volume \(11/24\) in the first four coordinates. Complementing the subset or reflecting the section reverses the comparison, giving the other cases.

Let \(p\) be the probability of the side with the larger credit. We can use
\[
 \min(A_0,A_1)+\rho_* p |A_0-A_1|
\]
as a credit with density \(w_0\), where \(\rho_*=124/126\) for four variables and \(123/126\) for five. Here \(j\ge2\) implies \(\rho_*\le\rho\). Round each such number or single-column credit down to units of \(10^{-11}\) and truncate at .02. Take the greatest result over subsets separately in each region. Sum these bounds to get \(g_*\). Each is a bound on the integral over the same section of a distinct regional contribution. Linearity permits these additions without any independence assumption on the splits.

## Terminal subtraction and direct price

Use \(d(n)=\min(1-n,(2+3n)/5)\). Let \(D\) be the largest guaranteed \(d(n)\) over the subsets, with fallback .6. For the subtraction for least prime exponents \(y\) in \([1/5,5/24]\) use 50 equal intervals. On an interval \([a,b]\) take
\[
 H=\max\left(D,\ \max_{k_i<200}\min\left(1-\frac{k_i+1}{1000}-b,\,
 \frac{2+3(k_i/1000+a)}5\right)\right).
\]
As in v3, Part VI the modulus capacities are \((n,H-n,0)\) for the direct level, or \((n,H-n-y,y)\) for a singleton. The fallback .6 can give no positive credit. Restrict to \(a<y<e=\min(b,H/3)\). Upon changing variable to \(1/y\), take the chord for \(f(H/y-1)\). For \(2\le s=H/y-1\le17/8\), with \(z=1-2/s\),
\[
 f(s)=4\operatorname{arctanh}(z)/s\ \ge\
 \frac{4y(H-3y)}{(H-y)^2}\left(1+\frac{(H-3y)^2}{3(H-y)^2}\right).
\]
Apply this lower estimate at each endpoint of a nonempty interval. Multiply their mean by \(1/a-1/e\). Round the ordinates and each integral down to \(10^{-12}\). Denote the sum by \(b_*\). The first-stage estimate including this subtraction gives credit \(g_*+b_*\) over \(K\) at density \(w_0\). The prescribed least prime ranges here start at \(c\), so no earlier regional contribution includes them.

The direct price \(2/D\) also applies. For each subset with \(h\ge360,\ l\le390\) we sharpen the direct bound by considering
\[
 q(z)=K-2/d(z/1000).
\]
Here \(d>.6\) throughout since \(358\le l<h\le392\). Concavity of \(d\) and increasing concavity of \(u\mapsto-2/u\) give a lower chord for \(q\). Round each endpoint cost upward to \(10^{-12}\) and retain the chord only if both resulting credits are nonnegative. Use the smaller endpoint credit as \(q_0\) and the difference times the affine interpolation fraction for the excess. The mean fraction for the right endpoint equals
\[
 \frac{r(a-l)+mj}{r(h-l)}
\]
where \(a\) is the subset index sum. Use its complement for the left endpoint. The density estimate with \(\rho=(126-r+j)/126\) gives a lower bound on this integrated credit, rounded down to \(10^{-12}\). Take the greatest of the chord credits, \(K-\lceil 2/D\rceil_{12}\), and \(g_*+b_*\), where the ceiling rounds upward to twelve decimal places. The direct and first-stage estimates are alternatives on the entire product section.

## Integer accounting and verification

Let \(\Delta\) be the seven-unit deficit of the section. Let \(V\) be \(1,4,1\) for successive \(j\) at \(r=4\) and \(1,11,11,1\) at \(r=5\). With multiplicities \(m_i'\) of distinct indices, the multiplier of the chosen credit at density \(w_0\) is
\[
 \frac{1000\,\Delta\,V\,r^r}
 {7(r-1)!\prod_i(rk_i+j)\prod_i m_i'!}.
\]
This is the v2 section formula, since the labelled volume is \(V/(r-1)!\). Round each final product down to \(10^{-18}\). The regional methods use the same arithmetic ranges as v3 with coefficient seven. Single-column estimates are bounded above by the correction \(C<.055\). The truncated column entries fit signed 32-bit integers, and the sum of 10400 such entries fits signed 64-bit integers. Sums used for a single section are at most \(C\) before the terminal credit. New ordinate numerators are below \(10^{31}\) using \(H\le37500\) in units of \(1/60000\). Section products before division are below \(10^{30}\). Both calculations use signed 128-bit products. The aggregate credit is smaller than the full price times the mass, below .1.

The control omits both the alternative regional estimates and the new direct chords. Only the last column is subtracted, in units of \(10^{-18}\).

| Factors | Positive sections | Control | Chosen credit |
|---:|---:|---:|---:|
| 4 | 1247838 | 222482551453952 | 354437874638098 |
| 5 | 6538694 | 27516719991866 | 37120488783142 |

With the v2 upper mass including the deficit divided by seven, this gives
\[
 S\le .029020843042\cdot 3.232508270266-.000391558363421240
 \le .093418556779935262 .
\]
The improvement over v3 is .000037425153723832.

From this directory run the following commands with Python 3. The default check uses exact arithmetic, including an independent computation of the section split probabilities by inclusion-exclusion on simplices. The second run also compares selected coarse columns with direct allocation. The third regenerates the production grids and final weighted sums using GCC with OpenMP and signed 128-bit support. It needs about 67 MB of temporary disk space. All claims about prices rely on the analytic transfers in v3.

~~~sh
python3 -B verify_switch.py
OMP_NUM_THREADS=2 python3 -B verify_switch.py --checks
OMP_NUM_THREADS=2 python3 -B verify_switch.py --full
~~~


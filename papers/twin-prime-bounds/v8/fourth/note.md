# A fourth factor after the inactive third estimates

With the weights of v7, the additional deduction proved here is **0.000258838141671516**. The new sum leaves the v7 deductions in place. It uses one more Buchstab step on part of the domain where the original third term had zero lower estimate, after a different method has already supplied a positive third estimate there. No fourth term is credited by expanding a zero lower estimate.

## Choice of the third level

Use the exponents \(t>u>v\) of three prescribed factors. Put
\[
 T(z)=\min((1+z)/2,1-3z/2),\quad \sigma=t+u+v,\quad D=\sigma+2v.
\]
Restrict to
\[
 .170\le t<.220,\qquad .100\le u<.195,\qquad .060\le v<.120,
 \qquad t+4u<.98,\quad H_0\le D<5/8 .
\]
Here \(H_0\) is the maximum of \(T(t),T(t+u),T(\sigma),\min((5-3v)/8,1-2u)\), with \(T(t+v)\) included if it exceeds \(t+v+2u\) and \(T(u+v)\) if it exceeds \(u+v+2t\). Thus the original third lower estimate vanishes. No descendant of that estimate is credited in v7 on this support. The active replacements require \(H_0>D\), and the other separate placement region requires \(t+4u\ge.98\).

We choose a third level \(J>D\) that pays for every alternative previously credited here. The following are the available levels, using the packing results of v5 through v7 with their original hypotheses.

1. Everywhere allow the v3 level
\[
 V=\max(\min(T(t+v),1-2u),\min(T(u+v),1-2t)).
\]
2. For \(u\ge.150\) allow the maximum of the two levels of the v6 delayed closing proposition, including outside its numerical subregion,
\[
 K=\min\left(T(u+v),\max\left(
 \min(1-2u,(5-3(t-u))/8),
 \min(1-t-u,(7+6u)/13)\right)\right).
\]
This option is needed only above \(\max(V,D)\).
3. For \(t\ge.180,\ u<.150,\ v<.110\), discard \(v<.075\) from the new calculation. Include every successful v7 second inactive placement on its credited cells. Its level is at most
\[
 Y=\max\left(D,\frac{17+6v}{29},\frac{7+6u}{13},
             1-2(u+v),1-2t,1-\frac32(t+v)\right).
\]
4. In the same region allow the v7 first-tail level
\[
 J_+=\min\left(1-t-2v,\frac{7+3(t+u)}{13},\frac{5-3(u-v)}8,
              \frac{11-6t+6u}{17},\frac{8+3t}{14},\frac58\right)
\]
only if \(D\ge\max(T(t),1-2t,(5-3v)/8,1-3(t+v)/2)\) and \(J_+>Y\). Under this condition \(Y\) reduces to the bound of v7 Part IV.

For clarity, the upper bound in item 3 extends the v7 obstruction to the larger region stated here. Suppose a successful level \(b\) exceeds \(Y\). At \(L=2b-1,\ U=(2-2b)/3,\ S=1-b,\ R=b-U,\ w=U-L\), use scale \(a=S/2\). We have \(S/2<t<L,\ U<t+v,\ u+v>S/2\). Thus \(t\) must occupy the second group alone and \(u,v\) must split. The three separate residuals are \(U-t,S/2-u,S/2-v\). The first two are strictly between \(w\) and \(v\), using \(R-S/2=(13b-7)/6>u\). The last is between \(2w\) and \(2v\), using \(29b>17+6v\) and \(S<6v\). None belongs to \([pv,(p+1)w]\) for an integer \(p\ge0\). Narrowing \(L,U\) by \(\epsilon\) decreases each residual by zero or \(\epsilon\) and the right endpoint by \(2(p+1)\epsilon\), so it cannot restore success. This excludes the v7 repeated-factor tests at \(b\).

Take the maximum of the available levels and use the construction below only where this maximum \(J\) exceeds \(D\). The v7 zero-region sum charges at most \(f((V-\sigma)/v)\), its first and second inactive additions charge at most the increases over that level clipped at 2, and the first-tail addition pays for the upper bound \(Y\) before taking any increase. The two inactive subregions are separate at \(u=.150\). Thus the total earlier direct credit is bounded by the third estimate at \(J\), with density \(1/(tuv^2)\) times the pair weight. This comparison is at the level of the integrals underlying the numerical lower sums. It preserves the v7 averaging of corner values even if a new cell cuts an old cell. In particular no pointwise inequality for a corner average is assumed. Elsewhere keep the old choices.

## One more Buchstab step

Fix \(h=.001\) as in v7. At a positive third estimate \(d=J-\sigma>2v\), the normalized comparison functions satisfy
\[
 \frac{f(d/v)}v=\frac{f(d/h)}h-\int_h^v F((d-q)/q)\frac{dq}{q^2}.
\]
Apply the actual least-divisor decomposition at this cutoff. The existing placement at \(J\) works for the lower estimate at \(h\) and for each upper estimate with prescribed fourth factor \(q\). Indeed the ordered square tests at \(J\) still hold. In particular \(\sigma+2q\le D<J\), and the upper tail satisfies the square tests at residual level \(J-\sigma-q\). The packing of a prescribed triple can treat \(q\) as its actual first tail factor. The placement may depend on that factor and the suffix.

If the upper child admits a level \(B>J\), its improvement over the retained third estimate has density
\[
 \frac{F((J-\sigma-q)/q)-F((B-\sigma-q)/q)}{tuvq^2}
\]
times the pair weight, in \(dt\,du\,dv\,dq\). This is a positive additional deduction because the third estimate is subtracted. For uncredited fourth factors use \(J\) itself. This argument only uses the split-sieve conversion and signed distribution estimates of v7. In particular the new upper child uses the upper large-prime support, whose **first** exponent \(p\) satisfies \(3p\le B-\sigma-q\) when present.

## Upper-child placement

Choose a subset of \(t,u,v,q\) with total \(A\). List its complement as \(b_1\ge\cdots\ge b_s\) and put
\[
 M_*=\max_j\left(\sum_{i<j}b_i+2b_j\right),\qquad
 W=\frac{5+\sigma+q}{9}.
\]
A sufficient upper-child level, interpreted from below, is
\[
 C_A=\min\left(1-M_*,1-\frac32A,\max\left(\frac{1+A}{2},W\right)\right).
\]
We use it only at \(J<B<C_A\). At every scale \(0\le a\le1/3\) the target capacities are \(a,b,B-a-b\) with \(b\) in a slightly narrowed interval between \(L=2B-1\) and \(U=(2-2B)/3\). All four prefix square tests hold at \(B\) since \(t+4u<.98\), \(2t<T(t)\) and \(\sigma+2q\le D\).

If \(A>L\), then \(B<\min(T(A),1-M_*)\), and the ordinary flexible placement of v7, Appendix on arbitrary prefixes, applies. If \(A\le L\), then \(B<W\). The upper cubic test gives
\[
 p\le(B-\sigma-q)/3<(5-8B)/3=U-L.
\]
In particular \(B<5/8\). Narrow the interval to \(L'=L+\epsilon,\ U'=U-\epsilon\), keeping \(J<B,\ J-\sigma-q>q,\ A<U'\), \(B-L'>M_*\) and \((B-\sigma-q)/3<U'-L'\). Place \(A\) in group two. The other prescribed factors fit in groups one and three with separate limits \(a,B-L'-a\) by the complementary square tests. Calling their loads \(x,z\), we have \(a+A+z\le B\).

All suffix factors are smaller than \(U'-L'\). If \(z\ge B-U'-a\), close group three at its actual load and pack the suffix into the other two groups by the square tests. Otherwise keep placing suffix factors in group two until its load reaches \(L'\), or the suffix ends. Before a step the two flexible loads are below \(L'\) and \(B-U'-a\). Their joint unused capacity exceeds \(U'-L'\), and the new second load cannot exceed \(U'\). After closure the other groups accept the remaining suffix by the square tests. If the suffix ends before closure, \(b=L'\) works.

As in v7, all strict tests may be imposed on compact interior boxes, with fixed levels and fixed positive margins after subdivision. An equality at \(A=L\) can use the second branch on a neighborhood with \(A\le L'\). A first-branch choice away from equality uses the ordinary strict placement. For a successful old grid level the existing narrowed placement can also be retained at its fixed total. Freeze the sieve level below the total minus the largest prescribed sum on smaller boxes. At the relevant scale use \(a=\log_X N_{\rm scale}-\delta\) with \(0<\delta<\epsilon/4\) for the narrowed branch. The two scale bounds before this replacement have left sides \(2B-b\le1-\epsilon\) and \(2B+3b\le2-3\epsilon\). Freeze the slot partition at a representative of each relative box as in v7. Exhausting the cells and passing to the limits there recovers the stated levels.

## Directed grid bounds

Use lower indices \(i,j,k\) for \(t,u,v\) on grid \(N\), divisible by 1000. Omit \(i=j\) and \(j=k\), and require \(i+4j+5\le.98N\). Check \(H_0\le D\) at the lower corner. Each difference from \(D\) is nonincreasing in all coordinates, and each conditional eligibility test can only disappear. The loop starts for \(k\) use the necessary tests against \(T(t)\) and \(\min((5-3v)/8,1-2u)\).

Use integer level units \(1/(72N)\). For each available formula bound affine expressions at their adverse endpoints, then apply maxima and minima. Fractions for lower levels are floored and for upper levels are rounded up. For \(T\) of a pair use the lesser endpoint value below and the minimum of the two separate affine upper bounds above. The lower and upper bounds for the parent are constructed as follows.

* Include the two bounds on \(V\), and those on \(K\) if \(u\ge.150\).
* In item 3 above include the upper bound on \(Y\) in the upper bound only. If the support inequality for item 4 passes at the upper corner, include the upper bound of \(J_+\) even if unavailable. Include its lower bound only if the support inequality passes at the lower corner and this lower bound exceeds the upper bound on \(Y\). The support differences are monotone in the required direction.
* Require the resulting lower bound to exceed \(D\) at the upper corner, and the upper bound \(r\) to be less than \(45N\). Thus \(R_0=r/(72N)\) bounds the actual chosen \(J\) above throughout the cell. In the difference of upper functions we may replace \(J\) by \(R_0\), since \(F\) decreases.

Put \(s=i+j+k\). The fourth lower index starts at \(\lceil(r-72s)/360\rceil\), which exceeds \(.001N\) by the support bounds. Use successive lower and upper indices \(l,m\) with the specified step, truncating the last interval at \(k\). These cover only \(q\le v\). For each cell compute a lower value of \(C_A\) using upper endpoints in \(M_*\) and \(1-3A/2\), and lower endpoints in \(W\) and \((1+A)/2\). Use the six selections
\[
 t+q,\quad u+q,\quad v+q,\quad t+v,\quad u+v,\quad t.
\]
For the last three replace the inner maximum by \(W\). In the last case \(1-3t/2>5/8\) can be dropped at the working levels. Let \(b\) be the maximum of the lower values in integer level units. Skip \(b\le r\).

## Function estimate without tables

For \(1\le x\le4\) use
\[
 -F'(x)\ge\frac{2}{x^2}P(x),\qquad
 P(x)=\begin{cases}
 1&x\le3,\\
 (4-x)(x-1)/(2(x-2))&3\le x\le4 .
 \end{cases}
\]
Up to 3 this is equality. Above 3 use \(xF'(x)=f(x-1)-F(x)\), \(F(x)\ge2/x\), and
\[
 f(x-1)=\frac{2\log(x-2)}{x-1}\le\frac{x-3}{x-2}.
\]
The last bound is the endpoint trapezoid bound for the integral of \(1/z\) from 1 to \(x-2\). The function \(P\) decreases weakly and is convex on \([3,4]\), where it equals \((3-x)/2+1/(x-2)\).

Integrate the derivative with respect to the level \(E\) from \(R_0\) to the lesser of \(b/(72N)\) and \((s+5l)/N\). In the density the resulting integrand is bounded below by
\[
 \frac{2P((E-\sigma-q)/q)}{tuvq(E-\sigma-q)^2}.
\]
Use upper cell endpoints for \(t,u,v,q\) in the four linear denominator factors and lower endpoints for \(\sigma,q\) in the squared factor and in the argument of \(P\). This increases the squared denominator and the argument of the nonincreasing function. The argument stays between 1 and 4.

Set
\[
 z=72l,\qquad x_0=r-72(s+l),\qquad
 x_1=\min(b-72(s+l),4z).
\]
Split \([x_0,x_1]\) at \(3z\). On each nonempty part \([a,c]\) the numerator at scale \(10^{18}\), before applying \(P\), is
\[
 B_{a,c}=\left\lfloor\frac{10^{18}\,144N(c-a)(m-l)}
 {(i+1)(j+1)(k+1)m\,a c}\right\rfloor .
\]
This integrates the inverse square in the level exactly and includes the four cell widths. On the lower part use this integer. On the upper part multiply it by \(P((a+c)/(2z))\) and floor again. Indeed the average of \(P(x/z)\) weighted by \(x^{-2}\) is at least its uniform average, by integrating the product of differences of the two decreasing functions over all pairs of points. Convexity on this part gives the midpoint lower bound. With \(y=a+c\) the multiplier is \((8z-y)(y-2z)/(4z(y-4z))\).

For \(N\le32000\) and step at most \(N/100\), level expressions before division fit signed 32 bits. In particular \(72(17N+6(k+1))<42\cdot10^6\). We have \(z<277000,\ c\le4z\). The large products in the first fraction are below \(10^{34}\), and those for the second rounding below \(10^{33}\), within signed 128 bits. The unweighted integral on each pair bin, even replacing \(P\) by 1, is less than
\[
 \frac{.005^2\cdot.060\cdot 2}{.170\cdot.100\cdot.060\cdot.024}<1 ,
\]
since the integral of \(2/x^2\) from 1 to infinity is 2 and \(q\ge2v/5\). Thus each bin sum fits signed 64 bits. Totals across bins use Python integers.

## Results and verification

The file matrix.txt gives the grid denominator, fourth-index step, first two bin indices of width \(1/200\), number of positive triple cells and **unweighted** lower numerator. For a row with bin indices \(a,b\) and numerator \(L\), use
\[
 \left\lfloor L\frac{(W(a/200)+W(b/200)-d)_+}{d}\right\rfloor
\]
where \(d\) is the weight denominator and \(W=d\) below the first cut (.125 in v7). These weights are constant in each bin. Transfer requires the same support and analytic estimates, with cuts aligned to the bins on this range. For a first cut at .120 the fourth-factor argument is unchanged because the third exponent is already below .120 everywhere in the sum. The table result.txt uses v7.txt, with denominator 1572. Its last two columns give the total and the part with \(t<.180\).

| Grid | Fourth step | Bins | Positive triples | Weighted numerator |
|---:|---:|---:|---:|---:|
| 1000 | 1 | 79 | 3104 | 73421336654867 |
| 2000 | 1 | 97 | 37936 | 150584860151218 |
| 4000 | 2 | 105 | 364225 | 203699988668684 |
| 8000 | 4 | 109 | 3174138 | 235356577106321 |
| 16000 | 4 | 111 | 26475163 | **258838141671516** |

Only the last grid enters the bound. Its v8 numerator is **264089966701677**, including 7898778057802 for \(t<.180\). The independent calculation at \(N=1000\) uses rational arithmetic, enumerates the corners for the first-tail support, generates the six selections from masks, and computes the complement tests from the ordered factors directly. It reproduces all 79 positive bins including the exact counts. On all five grids, sweep.cpp independently scans the two leading indices, locates the inactive interval by binary search and constructs the fourth-index intervals where each mask can improve on the parent. It uses the alternative formula for the midpoint multiplier. It agrees with child.cpp on all 501 rows, including all 111 production rows.

Run from this directory with Python 3 and GCC supporting OpenMP and signed 128-bit integers, keeping assertions enabled. The second command repeats all production rows. The option --weights accepts a separate file for transfer.

~~~sh
python3 verify.py
OMP_NUM_THREADS=4 python3 verify.py --full --weights ../weights.txt
~~~

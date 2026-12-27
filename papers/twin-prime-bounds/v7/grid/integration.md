# Changing the weights without counting a credit twice

## The upper weight

Sift \(n=p+2\le X\) to \(X^a\), \(a=1/8\), with \(p\) prime. Omit \(n\le X^{.84}\) and squares of prime factors at least \(X^{.001}\) as in v1. All exponents are to base \(X\). Write \(D=1572\), and \(W\) for the integer step function in weights.txt. It is \(D\) below \(a\), is zero from .280 onward, and on intervals of width .005 takes the following values, ordered left to right.

| First left endpoint | Five successive numerators |
|---:|:---|
| .125 | 1377, 1374, 1332, 1314, 1278 |
| .150 | 1262, 1224, 1182, 1166, 1116 |
| .175 | 1080, 1044, 984, 876, 786 |
| .200 | 786, 786, 786, 786, 696 |
| .225 | 696, 696, 657, 588, 585 |
| .250 | 492, 393, 306, 240, 195 |

The last positive interval, starting at .275, has numerator 90. Put
\[
 w(t)=W(t)/D,\qquad G(t,u)=(w(t)+w(u)-1)_+ .
\]
With the full prime factorization of the sifted integer, take
\[
 R=1-\sum_i w(t_i)+\sum_{i<j}G(t_i,t_j).
\]
Then \(R+(-R)_+\) dominates the prime indicator, equalling one on the primes under consideration. At most two positive single weights imply zero deficit, and three positive weights in a three-factor product would give \(n\le X^{.84}\). Eight factors have no interior. Part VIII treats the full deficit separately.

We found the heights by approximately minimizing a finite linear objective. The variables include single and pair coefficients and nonnegative slack for the deficit on each factor profile, constrained to dominate its affine formula. Integrating the baseline gives the cost of the first two groups of variables. Approximate section masses and estimates of the triple correction supply the remaining costs. The search was exploratory. In the proof the displayed heights are fixed, the positive parts are imposed exactly and all integrals are bounded anew. Neither optimality nor solver correctness is needed.

## Permitted exponents

Keep \(T(t)=\min((1+t)/2,1-3t/2)\), \(L(t)=\min(5/8,1-3t/2)\) and \(h=.001\). We have \(2t<T(t)\) throughout the single support above \(a\). For the 276 positive pairs of bins above \(a\), including triangles on the diagonal, endpoint enumeration gives
\[
 t+u\le .435,\quad
 t+4u\le1\quad(t<.25),\qquad
 5t+4u\le1.975\quad(t\ge.25).
\]
Thus \(t+2u<T(t)\) in the interiors. For \(u<a\) the same strict tests follow from \(u<.125\), \(t<.280\). A positive strip at the first two positions still admits the .47 estimate of v1 since \(.435<.47\). The coefficient never exceeds one. The cutoff comparison at the first three boundary terms uses arguments at least 65, by \(T\ge.5\) and \(t+u\le.435\). The v2 factorial estimate bounds the total error by
\[
 2000(1+6+18)/65!<10^{-18},
\]
using \(\log(280)<6\). At later extractions the cutoff term is evaluated at its inherited level. It is already part of the same delay identity.

Expand the empty, single and pair sums as in the original argument. Descending order and \(W=D\) below \(a\) give the same coefficients for all origins of a prefix. In particular at \(u<a\), \(G(t,u)=w(t)\), and below the first cut both extended coefficients equal one. Compare with the constant level \(L(t)\) for each leading coordinate. The reference single argument is between 2.4 and 4 and the pair argument between 1 and 3 on its support, with a strict lower margin. The baseline is
\[
 B=8F(5)-8\int_a^{.280}w(t)f(8(L(t)-t))\frac{dt}{t}
 +8\int_{a<u<t<.280} G(t,u)F(8(L(t)-t-u))\frac{dt\,du}{tu}.
\]
Only positive coefficients are evaluated. For \(t\ge.25\) the available level is already the reference, so no extra principal correction occurs there. The rational integration in baseline.py is v5, Part VI with the new coefficients. A separate complex ball quadrature integrates the combined logarithm for each inner integral and checks all four intervals by strict containment. The source of the proof bound is the rational enclosure.

## Pair tables

For \(h<v<u<t<.25,\ v<a\), use the original \(H_0\) of v6, Part V. The initial correction integrates
\[
 f((5/8-t-u-v)/v)-f((H_0-t-u-v)/v)
 \quad\text{against}\quad G(t,u)\frac{dt\,du\,dv}{tuv^2}.
\]
Use a nonzero third lower estimate only at \(H_0>t+u+3v\). The earlier square conditions follow from the pair tests above. Later steps use the same tests as v3. The larger allowed range of \(u\) when \(t\ge.2\) requires no change to that construction. The deeper estimates with extra hypotheses on the middle factors in Part VII are restricted separately.

All principal grids used here refine the partition into intervals of length \(1/200\) on both leading coordinates. A table entry on a pair of intervals is the sum of bounds with **constant pair coefficient \(1/7\)**. Multiply by \(7G\) on that pair. The ceiling is applied to the combined positive correction and the floor to each combined deduction, all in units \(10^{-18}\). Missing rows in lower sums contribute zero.

- The upper calculation in penalty.cpp uses the v5 residual bound for the sieve ordinates, grid 8000 with two further bisections per coordinate on cut cells. It uses the v5 separate chords and Jensen estimate, including the inverse-square upper density at an ordering tie. The earlier weight filter is replaced by the necessary condition \(i+4j<N\) at the lower indices.
- For the moments at depths four to seven use the v3, Part III lower sums at \(N=4800,2000,1000,800\), respectively, with last coordinate at least .020. The v3 mask and moment formulas are unchanged in by_pair.cpp. Each contribution is computed at unit numerator before accumulation. A separate recursion in direct.cpp rebuilds every mask, every parent and the final coordinate on a grid of denominator 200. All 1,541 positive pair rows agree, including their locations.
- The first inactive saving in zero.cpp uses the v3 two flexible placements on the vanishing region of \(H_0\). It keeps \(t<.2\) and \(t+4u<.98\). The tables inactive.txt and wedge.txt then use the two inactive improvements of v6, Part V. Each charges the full clipped flexible alternative before crediting the increment, even if the first table did not capture it. All three use \(N=16000\). The two incremental regions have disjoint second coordinates. Part IV further improves the second one. The v3 gain for \(t+4u\ge.98\) is omitted entirely.

In a lower table, projection back onto an old positive integer numerator \(g_0\) yields at most the old total since \(g_0\lfloor x\rfloor\le\lfloor g_0x\rfloor\). The ceiling inequality goes the other way for the upper table. The old-weight comparisons are consistency tests. There is no extrapolation from a test grid.

## Replacement of active decisions

Take the v6 set of 3,490 selected cubes with side \(1/800\). All have \(t<.2\), so \(g_0>0\). Each cube and each moment cell in any of the four grids lies in a single pair block of side \(1/200\). Cubes sharing a moment cell therefore have the same weight ratio
\[
 \rho(t,u)=7G(t,u)/g_0(t,u).
\]
Use the revised direct amount of Part VI on selected cubes and the v4 extra fifth estimate on unselected cubes, with the v6 fine table of denominator 3200. Multiply each by its own \(\rho\). Charge each old moment cell touched by a selected cube exactly once, using the full v6 edge value multiplied by the same \(\rho\). The charge covers the new unit-numerator entry because
\[
 7G\lfloor x\rfloor\le\rho\lfloor g_0x\rfloor .
\]
Here \(x\) is the original unrounded unit cell expression. The denominator and both competing cell estimates are common to the two implementations. Thus the edge withdrawal can only be excessive. Grouped edges may contain multiple cells, but they all have the same block and the same set of incident cubes. The program checks containment in the block, restores the control totals and uses exact rational arithmetic through the final net floor. No reoptimization is required.

The remaining terms use \(t\ge.2,\ u<.18\). Part VII deals with the short last coordinate at depths four through seven, disjoint from the moments, and with the eighth and ninth terms. For depths ten and eleven retain the two v4 integral bounds multiplied by the minimum \(\rho=217/524\) on that domain. The integrands are nonnegative successive differences there. These old higher-depth estimates involve no active replacements. All applications with positive contribution are made on compact subregions with fixed margins before taking limits, as in v5 and Part III.

# Checks on the reflected and logarithmic estimates

These tests concern the cell prices. They use the continuum integral and the signed distribution input of v15. They do not verify that input or establish priority over other results.

## Points that affect the sign

The reflected pair bound is pointwise in all offsets before integration. After reflection of the last coordinate it gives a lower bound on the sum of two conditional masses at every complementary pair of preceding offsets. This step requires the smaller of the two terminal densities. The mass removed from each pair is proportional to its two original masses. If the guaranteed amount is zero, remove nothing. This leaves a nonnegative function of mean at least \(m_*-p\) under the same upper cap. Both the AM–GM argument and the logarithmic trials therefore apply to the remainder. In the AM–GM argument rescale a function of mean greater than \(h\) to mean exactly \(h\) before applying Jensen. The cap still holds, so the linear first-wall bound is a lower bound for its first moment.

For the logarithmic penalty the translated orthant is subtracted. Its leading term decreases as the first wall increases. Hence the wall must be bounded from above. With \(d=2k_1+1\), summing the positive odd reciprocal powers and using \(1/(2i+1)\le1/3\) for \(i\ge1\) gives
\[
 2/d\le \log(1+1/k_1)\le (6d^2-4)/(3d(d^2-1)).
\]
The code uses the upper end. The penalty coefficient for this trial must start from the value before the linear wall adjustment. For the reflected product, rounding the square root up and the curvature sum down enlarges the argument \(g\). Its nonnegativity follows already from
\[
 \sum_i\frac1{6d_i(d_i+1)}
 \le \frac16\sum_i d_i^{-2}
 \le \frac12\sqrt{\sum_i d_i^{-2}},
 \qquad \sum_i d_i^{-2}\le6/81 .
\]
The cubic lower polynomial decreases on the whole nonnegative half-line. The integer square root corrections remove any dependence on the direction of floating point rounding.

For a tied final run the extra factor is evaluated at the minimum of that run. Symmetric extension to the cube is legitimate after replacing the increment by its pointwise lower value. Only then are the single-power tilted coordinates independent. Every multiplicity factorial remains in the denominator. There are no tied terminal indices in the short runs.

## Three negative controls

The first two examples are measurable test functions for the inequalities used after bounding \(W=Q\Delta-I\). They do not assert that a particular sieve increment equals these functions.

1. Take \(r=4\), with \(W=0,18\) on the lower and upper halves of the final interval, respectively, and 9 at its midpoint. The reflected sum is exactly 18. Multiplying it by the average terminal density would yield 90 for the mass. Direct integration gives only 80.
2. Take \(k=(7,6,5), r=4\), and \(W=9\) everywhere. The mean and cap both equal 90 and the guaranteed paired mass is 80. Keeping the whole mean in the branch that also earns \(p(T-1)\) gives \(43635263/1250000\). The actual residual is at most \(5078813/216216\) by the upper bounds on the three logarithms. The correctly split estimate gives 21.
3. For \(k=(14,6,5)\), use \(j=19\), so \(\lambda=171/1792\). Only the first logarithmic wall can intersect the simplex. The sum of the terms of orders 4 through 6 in the exact series difference with the first wall replaced by \(2/29\) bounds the integral from below. This exceeds the proposed geometric upper estimate if one incorrectly substitutes the linear wall \(1/15\). The implemented upper wall passes the same test.

## Reproduction

Run from this directory with Python 3.11 or later and GCC with OpenMP.

~~~sh
python3 -B replay.py --controls-only
python3 -B replay.py
python3 -B ranges.py
python3 -B prior.py
~~~

By default the program reads ../paired/lift.cpp and looks for v15 under ../prior or ../../v15. The switches --source and --v15 take explicit paths. The switch --ordinary-only tests the ordinary program alone.

The program compiles a temporary instrumented source with undefined-behaviour checks and executes it on one thread. It takes the positive cells from that traversal. It reconstructs their operands using the separate mask and ordinate routines in v14 and the earlier upper and simplex routines in v15. It enumerates the 97 thresholds directly, reconstructs both whole-cell prices, and checks the logarithmic trials against rational powers with the original \(yB\). It tests every output row and recomputes the exclusions using the v6 cubes. The traversal itself is shared with the priced implementation. A cell missing from both versions would need a separate enumeration to detect it.

| At denominator 200 | Ordinary | Short |
|---|---:|---:|
| Positive cells | 71,448 | 1,849 |
| Positive initial surplus | 53,920 | 1,560 |
| Paired mass above initial surplus | 31,822 | 1,560 |
| Split branch strictly better | 51,738 | 1,560 |
| Terminal ties | 1,287 | 0 |
| Increased whole-cell floor | 55,207 | 1,560 |
| Increased floors on excluded cubes | 85 | 0 |

Using denominator 100000 for the weighted amounts, the ordinary improvement before exclusion is 7952107657029280570 and the retained amount is 7927093573939735482. The short improvement is 174545295742104. These comparisons refer only to denominator 200. Production credit requires the same comparison on the actual production cells. For ordinary rows retain the eligible difference. Both short columns already omit intersecting triples, so use their difference as well. When combining these amounts with the older ledger, replace the previous joint floor once.

The separate range calculation checks conservative size bounds on the added products and the short-row estimate. It uses \(y\ge 6\) whenever a trial is evaluated, since \(y\) is a positive multiple of \(2(r+1)\) with \(r\ge2\). In particular the outer ceiling in the logarithmic penalty and the ceiling at scale \(2^{32}\) together still give a coefficient below \(2y\).


## Selecting the v15 side rows

The prior.py check reads the eight production tables for depths 4 through 11 at denominators 4000, 2200, 1600, 1200, 1000, 1000, 800, 800. It checks their leading pairs against the positive weights. Their sum is 26315050899287. The full v15 directory also contains fourteen test tables with matching names at other denominators. Their sum of 7663625708510 is excluded. Summing every matching file in that directory would fail the v15 identity. The joint floor before replacing any new cells is 1332381505530621.

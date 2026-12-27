# Estimating switched products by separate choices on three-factor regions

Use the normalization, cutoffs \(h=.001,\ c=.2\), unsieved mass and first-stage sifting argument in [v2, Part IV](https://github.com/zeykmz/research-factory-papers/blob/c1c629edccb59cdb436278769708dd84cd66c770/papers/twin-prime-bounds/v2/switch/SWITCH.md). We bound the contribution from products \(W\) of known prime factors for which \(W-2\) is prime. The outer weight and its seven-unit deficit are those of [v2, Part I](https://github.com/zeykmz/research-factory-papers/blob/c1c629edccb59cdb436278769708dd84cd66c770/papers/twin-prime-bounds/v2/main.md). The exact mass bound is unchanged. This calculation replaces the switched contribution in full.

The use of known subproducts in different places of the modulus has precedents in [Mingus's hybrid calculation](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/HYBRID.md), including the least-prime construction attributed there to Ibarra. Here the choice is made separately on **regions of the first three prescribed exponents**, including triples where the original lower bound vanishes. On each region we can choose either an improved third level or all four previously available gains. This avoids replacing a strong seven-step estimate everywhere by a weaker three-step estimate. We also vary the placement in the terminal subtraction across ten intervals. All price calculations here use the enclosed code and v2's analytic ingredients.

## First-stage estimate

A cost \(K\) for a product box means that the event \(P^-(W-2)\ge X^c\) has normalized count at most \(KI+o(1)\), where \(I\) is the section mass of the box before applying the deficit. Write \(t>u>v>h\) for the three prescribed prime exponents of \(W-2\), \(t<c\), and set
\[
 s=t+u+v,\qquad A=H_3(t,u,v), \qquad D_0=5/8.
\]
The normalized linear sieve functions are \(F,f\) of v2, with \(f=0\) below 2. From v2 the cost before the gains of depths four through seven is bounded above by
\[
 B+C+10^{-18},\qquad B=5F(25/8),
\]
\[
 C=\int\left[f((D_0-s)/v)-f((A-s)/v)\right]\frac{dt\,du\,dv}{tuv^2}.
\]
The integral is over the prescribed triples just specified. We may restrict to \(v<1/8\) since \(s+2v\ge5v\). The empty, one- and two-factor arguments at the auxiliary cutoff are all at least 100 since their usable levels are at least .5 and \(t+u<.4\). The loss from replacing these levels by \(D_0\) is therefore at most
\[
 1000(1+\log 200+\tfrac12\log^2 200)\,2/100!<10^{-18}
\]
by the factorial estimate in v2, Part II. That part's separately concave interpolation and bisection apply directly to \(C\), with constant weight one and \(t<c\). The grid 8000 with two bisections gives
\[
 B\le3.211533703347000000,\qquad C\le.054116282346118231.
\]
For \(B\) we use the v2 sieve table evaluated at the mesh point \(25/8\). The value scale is \(10^{13}\) and the upward allowance there is 2000 units, included before multiplying by 5.

Divide each of \(t,u,v\) into intervals of width .01. Further split each resulting region into the active part \(A>s+2v\) and its complement. Denote the collection by \(\mathcal R\). Let \(J_R\) be a lower bound on the sum of the four v2 gains \(G_{4,c},\ldots,G_{7,c}\) with the first triple in \(R\). Inactive parts have \(J_R=0\). The four grids are 3200, 1600, 800 and 600. All coarser region boundaries are aligned. Reflection stays in the same cell and is used only away from tied indices. Thus the proof in v2 Parts I, III and IV applies to each region separately. Every retained deeper box passes the activity test throughout.

## Alternative lower bounds for the third term

For a nonempty proper subproduct of the primes in \(W\), let \(n\) denote its exponent. As in [v1, Part IV](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/sieve/TRANSFER.md), we can use it as the first variable in [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2). We apply the proposition itself. It has no separate upper restriction \(n\le1/3\). Both coefficient sequences have bounded multiplicity by unique factorization. The first is rough and satisfies the required Siegel–Walfisz property by fixing all but one of the factors, as in v1. The product boxes, coprime average, separation into three modulus variables, treatment of the small-prime divisor, and limit passage are as in v1 and v2. The choices below depend on finitely many boxes and strict tests. Any internal hyperplanes of equality can be exhausted from the interior. The omitted positive terms are controlled by the prefix boundary estimate of v2, Part IV, while lower estimates may be replaced by zero there.

Let \(q_1,q_2,q_3\) denote exponent capacities. The limiting inequalities (4.15) are
\[
 q_1\le n,\qquad 2n+q_2+2q_3\le1,\qquad 2n+5q_2+2q_3\le2.
\]
Divide the three prescribed factors into labelled groups of sums \(P,\alpha,\beta\). Empty groups are allowed. There are two useful arrangements.

1. Fix \(q_3=P,\ q_1=n,\ q_2=L-n-P\). The inequalities give \(L\le d(n+P)\), where \(d(z)=\min(1-z,(2+3z)/5)\).
2. Fix \(q_2=P,\ q_1=n,\ q_3=L-n-P\). The inequalities give \(L\le T(P)\), where \(T(z)=\min((1+z)/2,1-3z/2)\). Here we use only \(P=t+v\) and \(P=u+v\). These choices can improve upon \(A\) when the corresponding conditional tests in its definition fail.

In either arrangement put the \(\alpha\) group in the first capacity and the \(\beta\) group in the remaining unfixed capacity. Require
\[
 \alpha<n,\qquad n+P+\beta<L,\qquad L>s+2v.
\]
After this placement the two free capacities have total remainder \(L-s\). The lower sieve tail satisfies the square-prefix tests at this level, including the first one by \(L>s+2v\). At each step the two unused capacities have product at least the square of the next prime, so the tail can be assigned greedily. When a lower bound is used, first decrease \(L\) by a fixed small amount, then decrease the first capacity by a still smaller amount. This makes both inequalities involving the other capacities strict. Leave further slack to accommodate the small-prime sieve. The limiting inequalities follow by removing these losses after the large-height limit. The fixed placement does not require either cubic support on the concatenation of the prefix and tail.

For \(n\) in an interval of length .001 use the largest guaranteed level \(L\) among these arrangements throughout each triple cell. The gain relative to the original lower estimate is the positive part of
\[
 f((L-s)/v)-f((A-s)/v).
\]
It is integrated with the same measure as \(C\). Write \(U_{R,m}\) for its lower sum on region \(R\), valid for \(1000n\in[m,m+1]\). A width-two interval uses the sum of the per-cell minima of the two adjacent credits, valid by subdivision. An actual subproduct may therefore give one single or one paired column for use throughout the product box. Write \(\mathcal L\) for all its available columns, and \(U_{R,l}\) for the corresponding lower sums.

We can now use the following upper bound on the first-stage cost.
\[
 B+C+10^{-18}-\sum_{R\in\mathcal R}
 \max\left(J_R,\ \max_{l\in\mathcal L} U_{R,l}\right).
\]
Indeed both alternatives lower-bound the same reduction on a specified region relative to the three-step bound. The second alternative leaves the improved third term unexpanded. The first keeps the original third level and expands to depth seven exactly as in v2. A different choice on every region is permissible because the terms restricted by the triple are disjoint in the iterated identity. The two alternatives are never added on the same region.


## Integer enclosures for the regional comparison

For the new lower sums let \(N=4000\) and take strictly ordered grid indices \(i>j>k\ge N/50\), with upper limits as above. A cell has endpoints \(i/N,(i+1)/N\) and similarly in the other two coordinates. Skipped cells contribute zero. Variant runs at \(N=1000\) are controls. As in v2 let \(H\) denote an upper bound on \(A\) within a cell, obtained by taking upper bounds of affine pieces and retaining conditional candidates whenever they can qualify. The upper-corner witness test puts the whole cell in the active part when it succeeds. If it fails we require \(NH\le i+j+3k\) to classify the cell as inactive, and otherwise discard it. These conventions ensure disjoint regional choices even when the four deeper estimates use different grids.

For a selected exponent sum \(P\) let \(p,r\) denote its lower and upper integer endpoints, and \(a,b\) the upper endpoints for \(\alpha,\beta\), all scaled by \(N\). Write \(q=N/1000\). For a single column \(m\), the two levels in units of \(1/N\) are
\[
 L_3^*=\min(N-r-(m+1)q,(2N+3(p+mq))/5),\quad
 L_2^*=\min((N+p)/2,N-3r/2).
\]
The subscript indicates the fixed modulus position. Require \(a<mq\) and \(r+(m+1)q+b<L_i^*\). The code loops over the intervals of \(m\) satisfying these linear tests, omitting values below the reference. The second placement requires neither of the original conditional tests for \(A\). Its own assignment suffices.

Let \(V\) denote the best valid value of \(L_i^*\). Put
\[
 d=(V-\max(NH,i+j+3k+5))_+,\qquad
 x=\max(2,(NH-i-j-k)/k).
\]
The actual starting argument, clipped up to 2, is at most \(x\). The argument increment is at least \(d/(k+1)\) when positive credit is taken. Since \(f\) is increasing and concave on \([2,\infty)\), a lower bound on the difference is \(f(x+d/(k+1))-f(x)\). Round \(x\) upwards and the increment downwards on the table of v2 Part II, cap the final argument at 12, and give no credit when the initial argument reaches 12. After twice the table error is subtracted and negative values are replaced by zero, let \(\Delta\) be the lower numerator at scale \(10^{13}\). The cell contributes at least
\[
 \left\lfloor\frac{10^5 N\Delta}{(i+1)(j+1)(k+1)^2}\right\rfloor
\]
units of \(10^{-18}\). Each paired column is formed before the cell sums by taking the lesser of the two adjacent integers.

A check at \(N=1000\) in audit.cpp uses all 27 allocations directly on 26 single and 13 paired columns. It shares the v2 sieve table and triple test with the main calculation but does not use the interval sweep. The two methods agree in each region in these tests.

## Varying the level in the terminal subtraction

Let \(D\) be the maximum guaranteed value of \(d(n)\) over all proper nonempty subproducts, with fallback .6. The direct price \(2/D\) remains available. To improve the first-stage cost, split the range of possible least-prime exponents \(y\) between \(1/5\) and \(5/24\) into ten equal intervals. On \([l,r]\) use the level
\[
 H=\max\left(D,\ \max_{\text{chosen singletons}}
   \min(1-n_{\mathrm{hi}}-r,(2+3(n_{\mathrm{lo}}+l))/5)\right).
\]
Only singleton product coordinates with \(n_{\mathrm{lo}}<.2\) are needed in the inner maximum. The proof of v2 Part IV applies with \((n,H-n,0)\) for the direct level or \((n,H-n-y,y)\) with the prescribed prime alone in the third position for the singleton level. The fallback .6 yields no positive contribution by itself. At \(H>3y\) the square tests and all capacities hold with the usual arbitrarily small losses on compact interior boxes.

Let \(u=\min(r,H/3)\). Ignore the interval if \(u\le l\). Substituting \(z=1/y\) and using a chord of \(f\) gives
\[
 \int_l^u f((H-y)/y)\frac{dy}{y^2}
 \ \ge\ \frac{1/l-1/u}{2}\bigl(\phi(H,l)+\phi(H,u)\bigr),
 \qquad \phi(H,y)=\frac{4y(H-3y)}{(H-y)^2}.
\]
Indeed \(2\le H/y-1\le 17/8\), and the endpoint bound follows from \(f(s)=2\log(s-1)/s\) and \(\log z\ge 2(z-1)/(z+1)\) for \(z\ge1\). On the final truncated interval the upper endpoint has zero ordinate. The code rounds both endpoint values and each resulting integral downward at scale \(10^{12}\). Denote the sum of these credits by \(b\).

## Integration and checks

Put \(J=\sum_R J_R\) and let \(K_0\) be the upward rounding of the upper enclosure for \(B+C+10^{-18}-J\) at scale \(10^{12}\). The universal upper mass \(M\le.029020843042\) already includes the deficit divided by seven. Use sorted grid sections of denominator 1000 as in v2. For a subset of \(m\) positions with index sum \(a\), the possible exponents multiplied by 1000 lie between \(a+\max(0,j-r+m)\) and \(a+\min(m,j)\), where \(j=1000-\sum k_i\) and \(r\in\{4,5\}\). The interval width is one or two. For a section crossing a slot boundary, subdivide before taking limits. The column for a paired interval is valid throughout. The tight bounds from the limiting section are used with prior fixed power slack as in v1.

Let \(g\) be the sum over regions of the excess of the chosen bound over \(J_R\), rounded down at scale \(10^{12}\) after summing. The two alternative prime costs are
\[
 \left\lceil 2/D\right\rceil_{12}\quad\text{and}\quad K_0-g-b.
\]
Here the ceiling denotes upward rounding to twelve decimal places. The second price combines two distinct estimates on the same product box, a better first sift and a subtraction for least prime divisors above the first cutoff. Only the smaller cost is used. The credit relative to \(K_0\) is integrated by the v2 section formula, using the density at the mean by Jensen, then rounding down per section at scale \(10^{18}\). Multiplying the upper mass by \(K_0\) and subtracting this integrated credit gives the final bound.

All logarithmic grids are rational. The triple arithmetic uses units of \(1/(40N)\) for levels and signed 128-bit products for scaling by \(10^5N\). The four depth sums obey the bounds of v2, with weight numerator 7 and smaller grids. Each regional or selected gain is nonnegative and the aggregate cannot exceed \(C<.055\), by comparison with the reference level \(5/8\). For the bonus the level unit is \(1/60000\), the greatest possible scaled level is 37500, and each ordinate numerator is below \(10^{20}\). The products for each section credit are below \(10^{29}\), within signed 128-bit arithmetic. Total section credits cannot exceed the uniform price times the entire mass, less than .1. The intermediate matrices are ordinary binary arrays passed directly between local programs in a temporary directory. The checks compare exact integer totals.

## Final values

| Depth | Grid | Summed regional lower numerator |
|---:|---:|---:|
| 4 | 3200 | 18726934035559595 |
| 5 | 1600 | 9235770701025008 |
| 6 | 800 | 1732418931434319 |
| 7 | 600 | 225506841677438 |

The gains above use units of \(10^{-18}\). The resulting uniform cap is \(K_0=3.235729355184\). The last column below includes the entire gain over the cap. The adjacent control column leaves out the alternative third-level estimates. The columns are alternatives.

| Factors | Sorted positive cells | Control credit | Best credit |
|---:|---:|---:|---:|
| 4 | 1247838 | 242965036314118 | 407684521842391 |
| 5 | 6538694 | 31208050713473 | 39927287685249 |

Thus
\[
 S\le .029020843042\cdot3.235729355184-0.000447611809527640
 \le 0.093455981933659094.
\]
The decrease from the v2 switched endpoint is \(0.000237232897761031\). These checks concern the numerical inequalities and continue to rely on the analytical distribution transfers described above.

From this directory use Python with assertions enabled. The first command combines all stored totals. The second also checks 613,558 triple cells on selected columns by direct allocation. The third additionally rebuilds the production bounds using GCC with OpenMP and signed 128-bit integer support. The temporary matrices need about 67 MB on disk. Use at most two threads for these programs.

~~~sh
python3 -B verify_switch.py
OMP_NUM_THREADS=2 python3 -B verify_switch.py --checks
OMP_NUM_THREADS=2 python3 -B verify_switch.py --full
~~~

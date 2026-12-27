# Sixth and seventh terms in the seven-unit sieve

We retain the definitions of \(g,h,a,\sigma_j,H_3,H_4,H_5,F,f\) and the ordering \(t_1>t_2>t_3>t_4>t_5\) of the [v1 refinement](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/refinement.md). We give two further gains. Both can be deducted from the same bound, including when the fourth and fifth integrals have been estimated on different meshes. All numerical values are in units of the Hardy–Littlewood main term.

## The expansion

Expand only negative fifth terms on the open set
\[
 h<t_5<t_4<t_3<t_2<t_1<1/4,\quad t_3<a,\quad g(t_1,t_2)>0,
\]
\[
 H_3>\sigma_3+2t_3,\qquad H_5>\sigma_5+2t_5 .
\]
This last condition involves the improved fifth level. Extend the order to \(h<t_7<t_6<t_5\). For \(j=6,7\) choose \(H_j\) as the largest of the inherited \(H_{j-1}\) and the following candidates. Pick any nonempty subset of the first \(j-1\) positions together with position \(j\). Let \(A\) be the sum of the selected exponents and \(b_1,\ldots,b_m\) the others in decreasing order. Permit
\[
 T(A)=\min((1+A)/2,1-3A/2)
 \quad\text{if}\quad
 A+\sum_{i<k} b_i +2b_k<T(A)\quad (1\le k\le m).
\]
An empty complement needs no tests.

For the sixth term we always have \(\sigma_5+2t_6<H_5\), so the square-prefix inequality holds and the upper-sieve argument exceeds 1. For a seventh lower term we need a positive estimate only if \(H_7>\sigma_6+3t_7\), which implies the square-prefix inequality. If the inherited lower term vanishes, positivity suffices at the inherited level. At either step the other square conditions hold by the earlier steps, and the ordered tail satisfies them by the construction in the [distribution supplement](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/supplement.md). The inherited factorization uses the new positions as additional tail primes.

For completeness, on a compact box where a new candidate is used, choose a slightly smaller \(\theta<T(A)\) and a frozen level \(J_0\le\theta-2\delta\) retaining strict margins in the subset tests at \(J_0\). Then \(2\theta-1\le A\le (2-2\theta)/3\). Put the selected factors in \(d_2\). For each scale \(X^{2\delta}\le N\le X^{1/3+\delta}\), the capacities of groups one and three may be taken as \(NX^{-\delta}\) and \(\max(1,X^{\theta-\delta}/(Nd_2))\). Their product times \(d_2\) is at least \(X^{J_0}\). The remaining prefix primes in order, followed by the ordered tail, fit greedily. At each step the product of unused capacities is at least the square of the next prime, so one capacity accommodates it. [Pascadi, Lemma 5.7](https://arxiv.org/pdf/2505.00653v2) gives the required inequalities. The subdivision, convolution separation and small-divisor attachment in the supplement apply unchanged with at most seven prescribed positions.

Buchstab's identity gives
\[
 -S_5(t_5)=-S_5(h)+\sum_{h\le t_6<t_5} S_6(t_6),\qquad
 S_6(t_6)=S_6(h)-\sum_{h\le t_7<t_6} S_7(t_7),
\]
where the sums run over prime factors with the specified exponents. The coefficient magnitude is \(g/7\). Repeated prime factors give the same negligible errors as in v1. With the parent's level held fixed, these expansions preserve the sieve integrals exactly by the two differential equations for \(F,f\). Raising the level only on the child terms then saves
\[
 G_j=\int
 \frac{g(t_1,t_2)\,D_j}{7t_1\cdots t_{j-1}t_j^2}\,dt_1\cdots dt_j,\quad j=6,7 ,
\]
where \(s_i^{(j)}=(H_i-\sigma_j)/t_j\) and
\[
 D_6=F(s_5^{(6)})-F(s_6^{(6)}),\qquad
 D_7=f(s_7^{(7)})-f(s_6^{(7)}).
\]
For \(G_6\) there is no seventh coordinate. Both integrands are nonnegative. These are separate increments with the sixth level in \(G_7\) defined everywhere as above, irrespective of which cells are actually credited in \(G_6\). No endpoint approximation at \(h\) is needed.

One first expands on compact fifth boxes where the positive lower-sieve margin is bounded away from zero, leaving all other fifth terms at their original estimates. On the selected boxes, subdivision of positive sixth terms across level transitions leaves uniformly small boundary strips, estimable at the inherited fifth level with its fixed margin. The negative seventh terms may be omitted on transition strips. All integrands are bounded since \(t_i\ge h>0\). Shrinking the strips and then exhausting the open regions gives the stated inequalities. Hyperplanes of equality are null sets.

## Integer lower sums

Both programs use the sieve-function table construction in v1, with \(M=200000\) subdivisions per unit, scale \(Q=10^{13}\), error at most \(2000/Q\), and endpoint 12. Let \(N\) now denote the grid denominator. The programs use cells \([k_i/N,(k_i+1)/N]\), with nonincreasing indices, retaining the decreasing order within each run of equal indices. The volume is \(1/(N^j p)\), with \(p\) the product of factorials of the run lengths. The lower cutoff \(k_i\ge N/50\) merely discards nonnegative savings. The weight and the cuts \(1/4,1/8\) are constant or aligned with the mesh. Additional cell omissions for speed cost no validity.

All levels are in units of \(1/(8N)\). The scaled value of \(T\) at an index sum \(x\) is \(\min(4(N+x),8N-12x)\). A selected group of size \(n\) and index sum \(x\) has scaled argument \(NA\in[x,x+n]\). For each mask the program stores \(x,n\) and the maximum of the complementary tests \(\sum_{i<k}Nb_i+2Nb_k\) at each corner, excluding \(NA\). Appending an unselected index adds one further test, with the preceding complementary sum obtained by subtracting the selected sum. Appending a selected index leaves the complementary tests unchanged. For the fourth level only the five masks used in v1 are allowed. At each later level use all the nonempty earlier masks with the newest position selected.

In deeper.cpp the interval upper bound for each candidate takes the minimum of the two affine maxima. The lower bound takes the minimum of the two endpoint values. Include a conditional candidate in the parent upper bound whenever its upper bound exceeds the lower bound on the tests. For a lower bound require that the lower candidate bound exceed the upper tests. Verify both odd-prefix conditions on the entire cell before taking any credit.

Let \(r=k_j\), \(s=\sum_{i<j} k_i\), and let \(H\) bound the parent level above in scaled units. In the seventh term clip the parent argument below at 2, equivalently replacing its level by \(\max(H_6,\sigma_6+3t_7)\) for comparison. Write \(e=H\) at depth six, \(e=\max(H,8(s+6+3(r+1)))\) at depth seven. For any certified child lower level \(V\), the nonnegative level increment in scaled units is bounded below by \(d=(V-e)_+\). The original function argument is at most
\[
 a_0=\frac{H-8s}{8r}-1
\]
with the same clipping at 2 for depth seven. Hence the argument increment is at least \(d/(8(r+1))\). At a fixed initial argument \(a\), set
\[
 L_6(v)=F(a)-F(a+v/(8(r+1))),\qquad
 L_7(v)=f(a+v/(8(r+1)))-f(a).
\]
Both are increasing concave functions on \(v\ge0\) and decrease with increasing initial argument, by convexity of decreasing \(F\) on \([1,\infty)\) and concavity of increasing \(f\) on \([2,\infty)\). Therefore one may use the upper argument \(a_0\), rounded up on the table mesh, and round the increment down. Cap the terminal argument at 12, omitting cells where the initial argument already reaches 12. Subtract twice the table error, replacing negative lower bounds by zero.

## Reflected cells

The second verifier, reflect.cpp, also observes that the predicate \(T(A)>A+c\), where \(c\) is any complementary square test, weakens as each coordinate is decreased. Thus failure at the all-low corner excludes the candidate, and success at the all-high corner guarantees validity throughout. The same holds for the conditional candidates of \(H_3\). To check \(H_j>\sigma_j+2t_j\) for \(j=3,5\), it suffices that one eligible candidate, including an inherited one, witnesses it at the all-high corner. In fact \(T\) has slope at most \(1/2\) and the additional minimum in \(H_3\) is nonincreasing. This explains the corner field. It is used only for these tests. A mask with empty complement can be subjected to the extra test \(T(A)>A\) in the program. Requiring this in a child lower bound or corner witness only discards credit. For the upper envelope a discarded all-selected candidate at depth five or six satisfies \(T(A)\le A=\sigma_j\) throughout the box. On the certified region \(H_5>\sigma_5+2t_5>\sigma_6\), so such a candidate cannot supply a relevant maximum. The full mask is not used at depth four.

When all indices are distinct the cell is preserved by central reflection. For a quantity \(Y\) write \(Y'\) for its value at the reflected point. If an upper envelope is the maximum of eligible candidates \(Y_i\), each with upper bound \(h_i\), then
\[
 Y+Y'\le \max\left(\max_i 2Y_i(\mathrm{center}),\
                    \max_{i\ne k}(h_i+h_k)\right).
\]
Use the unconditioned expression for each potentially eligible candidate when evaluating its center. If the same candidate attains both maxima use its concavity. If two different candidates attain them use the two corresponding upper bounds. The recurrence in Bound.add implements this formula. Include the affine clipping threshold as one additional candidate for the seventh term, yielding a bound \(P\) for the clipped parent pair.

For a uniformly eligible child candidate the sum of the two values is at least
\[
 T(x/N)+T((x+n)/N)
\]
in ordinary units, by concavity and reflection. Take the maximum of the resulting scaled lower bounds, denoting it by \(R\). If the two nonnegative increments are \(v,v'\) in scaled level units then \(v,v'\ge d\) and \(v+v'\ge R-P\). Put \(d'=\max(d,R-P-d)\). Concavity and monotonicity give
\[
 L_j(v)+L_j(v')\ge L_j(d)+L_j(d').
\]
Indeed first reduce the two increments to sum \(d+d'\) while retaining both lower bounds \(d\), then minimize a concave function on the resulting interval at an endpoint. This use of concavity precedes all table rounding. For tied cells use \(d'=d\) and the pointwise estimate alone.

If \(D,D'\) are the resulting lower numerators for \(L_j(d),L_j(d')\) at scale \(Q\), the credited integer in units of \(10^{-18}\) is
\[
 \left\lfloor
 \frac{(10^{18}/Q) N g\,(D+D')}
 {14\,p\,(r+1)^2\prod_{i<j}(k_i+1)}
 \right\rfloor .
\]
The common denominator bound works at both reflected points. Here \(g=g(t_1,t_2)\). The first verifier uses the same expression with \(D'=D\). The two programs estimate the same integrals, so only one bound at each depth is used.

For the recorded grids \(N\le 1200\), every reciprocal denominator index is at most 300. Products through four coordinates with their multiplicities are at most \(7\cdot24\cdot300^4\). The final denominators are at most \(14\cdot7!\cdot300^8\), and the numerators at most \(10^5\cdot1200\cdot7\cdot4Q\), within signed 128-bit range. The table uses 64-bit or wider arithmetic. The accumulator fits in signed 64 bits since all increments are nonnegative and \(G_6+G_7\le C<0.049\). For this last bound compare all child levels with \(5/8\), which only improves their estimates. Collapsing these comparison levels through the expansions as in the v1 argument leaves at most the original three-factor loss \(C\).

## Reproduction

These comparisons use the v1 analytic hypotheses. All finite sums use integer arithmetic. Build with assertions enabled and run from this directory.

~~~sh
g++ -std=c++17 -O3 -fopenmp deeper.cpp -o deep
g++ -std=c++17 -O3 -fopenmp reflect.cpp -o reflected
export OMP_NUM_THREADS=2
./deep 6 1000
./deep 7 800
./reflected 6 1000
./reflected 6 1200
./reflected 7 800
~~~


The independent implementation coarse.cpp enumerates the depth-four through depth-seven gains at grid 200 directly from the sublists of each prefix. It recomputes the two-point upper envelope by all candidate pairs and does not use the fast mask-update recurrence or its interval filters. Running **python3 replay_deeper.py** builds and checks the stored coarse outputs. The **--fine** option repeats the five longer runs as well.

| Depth | Grid | Direct lower numerator | Reflected lower numerator |
|---:|---:|---:|---:|
| 6 | 200 | 6489090091900 | 41480505945931 |
| 6 | 400 | 300954101197672 | 692053310356517 |
| 6 | 1000 | 1675196420086232 | 2506679578060739 |
| 6 | 1200 | — | 2833594108899603 |
| 7 | 200 | 601736325487 | 1259920189679 |
| 7 | 400 | 46692605905333 | 98245432916098 |
| 7 | 800 | 325887927159336 | 579852634135676 |

The units in this table are \(10^{-18}\). With the direct checker alone,
\[
 G_6+G_7\ge0.002001084347245568 .
\]
Using the reflected certificates at 1200 and 800 yields
\[
 G_6+G_7\ge 0.003413446743035279 .
\]
This last value is the total additional saving. It replaces the preceding direct total.

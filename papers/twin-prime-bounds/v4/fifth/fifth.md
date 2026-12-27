# Additional lower bounds at the fifth term

We keep the seven-unit weight, the original levels \(H_3,H_4,H_5\) and the placement lemma from [version 3](https://github.com/zeykmz/research-factory-papers/tree/ad07d0357900bbfe7df64da505ab91bfb9b091c1/papers/twin-prime-bounds/v3). Here \(t,u,v,w,z\) are decreasing exponents, \(\sigma_j\) is their partial sum, and \(T(a)=\min((1+a)/2,1-3a/2)\). Use only the region
\[
 .001<z<w<v<u<t<.2,\quad v<1/8,\quad t+4u<.98,
\]
\[
 H_3>\sigma_3+2v,\qquad H_5\le \sigma_5+2z.
\]
The third lower term is active. The positive fourth term is evaluated using its original level. The original fifth lower term is zero, so the original gains at depth five and later vanish here. The two third-term improvements in v3 are excluded by the activity test and the cut on \(t+4u\).

## Levels and signs

For a selection of at least two positions among the first five, let \(m\) be its last position. Put \(A\) equal to the selected sum. Form the list \(b_1,\ldots,b_k\) of unselected exponents through position \(m\), in order. The placement lemma gives the limiting level
\[
 V=\min\left(T(A),1-\max_{1\le i\le k}
       (b_1+\cdots+b_{i-1}+2b_i)\right),
\]
taking the empty maximum as zero. Positions after \(m\) are part of the ordered suffix in the lemma. In particular a selection ending at position three may be used with the fourth and fifth positions in the suffix. We only need this candidate where \(V>\sigma_5+2z\). In that case it exceeds \(H_5\ge H_4\ge H_3\). The first three ordinary square tests are inherited, the fourth follows from \(\sigma_3+2w<\sigma_3+2v<H_3\), and the fifth follows from the new activity condition. The sieve support after the fifth position satisfies the remaining square tests. As usual use interior boxes and a slightly smaller level before taking limits. Missing strips of the negative fifth term can be omitted.

The deduction on the retained region therefore integrates
\[
 \frac{g(t,u)}{7tuv\,wz^2}\max_V f\left(\frac{V-\sigma_5}{z}\right).
\]
Here \(f\) vanishes up to 2. A subset of the candidates suffices. There is no change to the level used in the original fourth term. If instead one stops the whole branch at a stronger third estimate on a set of triples, remove this deduction on those triples along with the other descendant gains.

## Checking a cell

Use decreasing grid indices \(i,j,k,l,r\), allowing ties, on the mesh \(1/N\). Test \(H_3>\sigma_3+2v\) at the high corner and \(H_5\le\sigma_5+2z\) at the low corner. Each candidate minus the appropriate threshold is coordinatewise nonincreasing, since the positive slopes of \(T\) are at most \(1/2\). Previously conditional candidates can disappear but cannot become eligible when a coordinate increases. Thus the tests hold throughout the box. A low corner already inactive for a new candidate permits that candidate to be skipped. The old fourth test uses the earlier masks 1, 2, 3, 5, 6 with the newest position appended. At the fifth step all fifteen nonempty earlier masks are tested. The code stores selected sums and maxima of the complementary square tests recursively. A new unselected exponent adds a test using the previous total minus the selected sum. A selected exponent leaves the previous complementary maximum unchanged. Pruning the loops only omits possible credit. In particular the low-corner inactivity inequality requires
\[
 4l\ge N H_3-(i+j+k),\qquad
 3r\ge N H_4-(i+j+k+l)
\]
when the levels on the right are evaluated at that corner in ordinary exponent units.

For strictly decreasing indices replace the first four reciprocal weights by their lower bounds before estimating the nonnegative integrand. The remaining probability law is uniform in the first four coordinates and in \(1/z\) independently. For each fixed selection the argument \((V-\sigma_5)/z\) is the minimum of expressions affine in each of these five variables separately. Use the increasing concave minorant of \(f\) given by extending with \(s-2\) below 2 and clipping the argument above 4. Its mean is bounded below by the average at the 32 corners by repeated use of chords. Take the largest such average over the selections, or zero. This step never puts unrelated maximizing masks at different corners in the same average.

At each corner truncate the argument above at 4. For \(2<s\le4\) use
\[
 f(s)\ge 4(x+x^3/3)/s,\qquad x=1-2/s,
\]
from the series for the inverse hyperbolic tangent. Below 2 use the linear extension. In the program \(d=8Nz\) and \(D=8N(V-\sigma_4-3z)\) at the corner. For \(D>0\) first replace \(D\) by \(\min(D,2d)\), then with \(b=2d+D\) use \(4dD(3b^2+D^2)/(3b^4)\). Otherwise use \(D/d\). Round each value down at scale \(Q=10^{13}\). If \(L\) is the best nonnegative sum over all corners, credit the floor of
\[
 \frac{10^{18}Ng L}{7Q\cdot32(i+1)(j+1)(k+1)(l+1)r(r+1)} .
\]
For tied coordinates use only the high corner with positive margin. This bounds the argument below since both the positive numerator \(V-\sigma_4-3z\) and \(1/z\) are minimized there. Use a single lower value in place of \(L\), and replace \(32r(r+1)\) in the denominator by \((r+1)^2\) times the product of the factorials of the tied run lengths.

All scales above are integral. On these grids \(d\le3200\). A retained candidate starts with positive low-corner margin and loses at most \(12\cdot5+56=116\) units in the scaled margin across the box, within the lookup padding. All table numerators are below \(10^{31}\). The cell denominator is bounded by \(7\cdot120\cdot640^6\) for \(N\le3200\). The program uses signed 128-bit intermediates. Nonnegative partial totals are bounded by the original three-factor correction since the level \(5/8\) dominates every candidate.

## Reproduction and aggregation

Each line of the data files gives three zero-based indices for \(t,u,v\) and a positive integer contribution in units of \(10^{-18}\). The default output grid is 200. The optional second argument 800 refines the aggregation only. Summing its contributions back onto grid 200 gives the same integers. The files for different integration grids or output resolutions are alternative calculations of the same deduction. When using several integration grids one may take the largest lower bound per common triple cell.

| Integration grid | Credited five-dimensional cells | Total lower numerator |
|---:|---:|---:|
| 600 | 3917 | 5434689583812 |
| 1000 | 144960 | 20108691367888 |
| 1600 | 2492713 | 36430993429787 |
| 3200 | 115573893 | 56281921720999 |

The second program enumerates the old and new subsets as explicit lists at grid 600. It uses a separate corner evaluation and compares every output row. Run the following in this directory.

~~~sh
g++ -O3 -std=c++17 -fopenmp fifth.cpp -o fifth
g++ -O3 -std=c++17 -ftrapv check.cpp -o check
export OMP_NUM_THREADS=2
./check | diff - cells600.txt
for n in 600 1000 1600 3200; do ./fifth "$n" | diff - cells$n.txt; done
for n in 1600 3200; do ./fifth "$n" 800 | diff - fine$n.txt; done
python3 verify.py
~~~

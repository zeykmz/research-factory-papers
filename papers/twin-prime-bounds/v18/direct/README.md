# A direct calculation of the paired prices

This program starts from the v15 direct traversal. It stores losses from the level ceiling, carries an explicit list of viable partial selections and assigns terminal masks to integer intervals. The companion program in paired/lift.cpp traverses by leading index and retention masks. Here the outer loop runs over the second index and the innermost loop runs in descending terminal order. The two calculations have the same analytical inputs and estimate the same integral. Comparing them can reveal implementation errors. It supplies no independent proof of the distribution theorem.

## Direction of the estimates

Write \(B=5N,\ C=N/4\) and \(l(q)=\max(4q,-12q)\). If the low selected sum is \(x\) and it has \(n\) members, its largest possible loss on the box is \(\max(l(C-x),l(C-x-n))\). Only candidates valid at the upper corner can supply this guarantee. For the special third formula the maximum loss occurs at that upper corner. The field worst stores the minimum of all these individual maximum losses. Thus \(B-\mathrm{worst}\) is a lower witness on the whole box. The earlier upper-corner witness yields the alternative loss \(\mathrm{corner}+4K\), where \(K=D-1\). Both go through the signed ordinate table with the left endpoint rounded down and the gap rounded up. Keep the smaller resulting cap.

Let \(r\) denote the terminal index. In the earlier formulas first is the pointwise lower ordinate \(I\), pair is the sum of the two reflected lower ordinates, and average and aligned denote the two lower means for the reciprocal terminal law. The old v15 surplus and the paired lower mass are
\[
 m=\max\{u,2(r+1)(\max(\mathrm{average},\mathrm{aligned})-I)\},
 \qquad u=r(\mathrm{pair}-2I),\qquad p=\left\lfloor\frac{(2r+2)u}{2r+1}\right\rfloor .
\]
The multiplication for \(p\) uses signed 128 bits. If \(m=0\), then \(u=p=0\) and the ordinary estimate needs no change. Otherwise put \(h_*=\max(m,p)\) and let \(R_0=10^8\). The original scaled density numerator cost already contains \(R_0m\). Consequently the replacement adds
\[
 R_0(h_*-m)+\max\{R_0G(h_*),\,R_0G(h_*-p)+p(\widehat T-R_0)\}
\]
to cost. The separate v15 comparison uses its own original parent allowance and simplex price. Keep the larger whole-cell integer after the final scaling. The formula above is used only when all indices are distinct.

On a tied terminal run of length \(g\), including the last coordinate, the tilted factor is computed by a single division of \(R(g+1)(r+1)\) by \((g+1)r+1\). Here \(R\) includes one single-power density step for every position. This is the same downward rounding as adding \(\lfloor Rg/((g+1)r+1)\rfloor\) to \(R\). The multiplicity factorial is retained. Earlier ties with an untied final coordinate receive their previous price.

## Fixed-point identities

For integer \(b>0\) and denominator \(a>0\) the program uses \(\lceil b/a\rceil=1+\lfloor(b-1)/a\rfloor\). The downward linear wall fraction at precision \(2^{24}\) is computed as one minus the upward missing fraction. Its power is evaluated by successive downward products. The coefficient left after subtracting this lower power is rounded up. The logarithmic trials independently start at the unreduced penalty and use the upper logarithmic wall. The upper geometric factor is formed as one plus the upward quotient of the remaining term.

For the convex estimate, set \(D_0=2^{60}\). The first fixed-point factor is
\[
 \left\lfloor\frac{D_0Kh}{Kh-e}\right\rfloor
 =D_0+\left\lfloor\frac{D_0e}{Kh-e}\right\rfloor .
\]
Repeated floor multiplication by the entire factor gives exactly the same iterates as adding the downward fractional part at each step. The final price also tests the quadratic expression. The powers in the monomial table are evaluated using squares. The search for the largest maximizing threshold uses the successive differences of this table.

The improved product estimate dominates the old one already at integer precision. For \(d_i=2k_i+1\) the new upper square root uses ceilings of \(R_0^2/(4d_i^2)\), each at most its counterpart for \(3d_i^2\). Subtracting nonnegative curvature terms further reduces the argument to \(g\). The extra cubic correction \(g^2(3R_0-g)/(6R_0^2)\) is nonnegative. The resulting lower factor uses the same rounded product as before. This allows removal of the old square-root branch.

The size bounds in the paired calculation apply here as well. In particular the full convex factor is below \(2D_0\) and its square is below \(2^{122}\). The unreduced numerator \(D_0Kh\) fits signed 128 bits since \(K\le6,\ h<2^{55}\). Products involving the final tilted multiplier stay below \(230000000\cdot8\cdot576\) before division. The previous terminal arrays have 600 entries and the upper index is at most 575. For either traversal each row is a nonnegative sum. Its partial sums fit by the ordinary and short bounds. The script verifies the footer against the sum of rows in unbounded integers and checks that these totals fit signed 64 bits.

## Reproduction

Use GCC with OpenMP and C++17, Bash and Python 3.11 or newer. The files direct.cpp and verify.py are standalone for the traversal and accounting respectively. Building from the v15 source is optional. In a fresh directory run the following to compile the ordinary and short controls.

~~~sh
g++ -std=c++17 -O3 -fopenmp direct.cpp -o direct
g++ -std=c++17 -O3 -fopenmp -DSHORT_FINAL direct.cpp -o short
OMP_NUM_THREADS=3 ./direct 4 200 < ../../v6/third/selected.txt
OMP_NUM_THREADS=3 ./short 5 200 < ../../v6/third/selected.txt
~~~

From the saved calculation directory, use

~~~sh
bash replay.sh --test
python3 -B stress.py
bash replay.sh
~~~

The first command recomputes the eight denominator-200 tests in a temporary subdirectory. The second uses the Python reference from adversary/replay.py to test deterministic synthetic inputs with undefined-behaviour checks enabled. The third also regenerates all production tables, compares the saved rows and evaluates the joint floor. Set V6, V15 and OTHER to absolute paths for a different layout. The default alternate traversal is in ../paired. Use bash run.sh in a new directory with direct.cpp to start a resumable run. It checks existing tables and promotes a new file only upon successful exit. Keep at most one such run per directory.

The 200 controls match the alternate traversal byte for byte over 1541 ordinary rows and 288 short rows, excluding footers. The weighted excesses have numerators 7927093573939735482 and 174545295742104 at denominator 100000. Production and test grids are never combined. The production comparison uses all four ordinary and three short tables, the eight production side files from v15 and both previous ledger terms. The reduced comparison replaces only the full ordinary price while keeping the previous side sum.

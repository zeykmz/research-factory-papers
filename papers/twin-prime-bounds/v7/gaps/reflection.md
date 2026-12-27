# Reflected gaps for repeated large tail factors

This is an exact criterion for the three prescribed factors and the specific tests of v6, Part IV. It makes no claim that these tests exhaust the possible ways of packing an actual tail.

## Hypotheses

Suppose \(0<v<u<t<1/4,\ v<1/8,\ t+4u<1\). Write
\[
 T(h)=\min((1+h)/2,1-3h/2),\qquad \sigma=t+u+v,
\]
\[
 H=\max\{T(t),T(t+u),T(\sigma),\min((5-3v)/8,1-2u),
          \min(T(t+v),1-2u),\min(T(u+v),1-2t)\}.
\]
Take \(J>\max(H,\sigma+2v)\). With \(\epsilon\ge0\) put
\[
 L=2J-1+\epsilon,\quad U=(2-2J)/3-\epsilon,\quad
 S=J-L,\quad R=J-U,\quad w=U-L.
\]
At scale \(a\) the three factors are partitioned into loads \(x,y,z\). Require
\[
 x\le a,\quad y\le U,\quad z\le S-a,\quad a+y+z\le J.
\]
For some \(0\le p\le P\) at least one of
\[
 A=a-x,\qquad B=U-y,\qquad C=S-a-z
\]
must lie in \(I_p=[pv,(p+1)w]\). This includes the immediate tests at \(p=0\). We ask whether all real \(a\in[0,1/3]\) succeed.

## Removing the asymmetric constraint

Reject unless \(w\ge0\) and \(S\ge2u\). The first condition is necessary for a test, and implies \(J\le5/8\) and
\(1/3<(1+2J)/6\le S<1/2\). We have \(S-U=(1-J)/3>0\). If \(S<2u\), just below \(a=u\) neither of \(t,u\) fits into group one or three, and together they exceed \(U\). Under the two necessary conditions,
\[
 L>t,\qquad R-t>R-L=(1-J)/3\ge1/8>v,\qquad
 w<v,\qquad J>T(t+v).
\]
The last two follow from \(J>H\) and \(J\le1-2u\). Membership of \(y\) in \([L,U]\) implies \(T(y)\ge J\), so the only possible such subset is \(u+v\).

**Lemma.** Deleting \(a+y+z\le J\) does not change the set of successful scales. Indeed if the deleted condition fails, then \(a+z\le S\) implies \(y>L\), whence \(y=u+v\). Also
\[
 a-x>J-\sigma>2v,\qquad 0\le S-a-z<y-L\le w .
\]
Move \(v\) from group two to group one. Then \(y'=u<L\) makes the deleted condition automatic, and \(C\in I_0\) gives an immediate closing test. This repair uses permission to choose a different test at the same scale.

After deletion the tests are invariant under \(a\mapsto S-a,\ x\leftrightarrow z\). Moreover if \(p\ge1\), the tested group can always be assumed to contain \(v\). Move \(v\) into that group if necessary. Its new residual belongs to
\[
 [ (p-1)v,(p+1)w-v]\subseteq I_{p-1},
\]
and all other separate capacities still suffice. If needed, repair the deleted condition at the end. This argument applies equally to all three tested groups.

## At most 4(P+2) forward starts

Let \(b\) run over the four labelled subsets of \(\{t,u\}\), writing also \(b\) for the sum. Form the following forward intervals, allowing an interval with right endpoint below its start to be empty.

1. At each \(b\) include \([b,\min(b+w,S)]\).
2. At \(b+n v\), for \(1\le n\le P+1\), include
\[
 [b+n v,\ \min(b+v+n w,S-z_*)],
 \qquad
 z_*=
 \begin{cases}u & b=0,\ t+u>U,\\0&\text{otherwise}.\end{cases}
\]
3. For every partition into \(x=b,y,z\) with \(v\) assigned to \(y\), extend the right endpoint at \(b\) to at least \(S-z\) if for any \(0\le p\le P\),
\[
 y+p v\le U,\qquad y\ge L-pw .
\]

The successful set in \([0,S]\) equals the union of these intervals and their reflections about \(S/2\). For the first row the test is \(A\in I_0\). Put the largest remaining factor in group two. For \(b=0,u,t\), this gives \(b+z\le t+v<R\), and for \(b=t+u\) we have \(z=0\). The second row is exactly the test \(A\in I_{n-1}\) at \(x=b+v\), choosing the smallest remaining \(z\) compatible with \(y\le U\). When \(b=0\) the remaining factors are \(t,u\), and otherwise at most one factor remains. The reflected rows give all tests on \(C\). The last row gives the test on \(B\). Its restriction to \(v\) in group two is justified above for \(p>0\), and follows at \(p=0\) from the sole possibility \(y=u+v\). Its reflection exchanges \(x,z\). This proves both inclusions.

## Gap formula and level monotonicity

Discard starts at least 1, sort the remaining starts \(\ell_0=0\le\cdots\le\ell_{m-1}\), and append \(\ell_m=1\). Write \(e_i\) for the maximum forward right endpoint through index \(i\). No tie convention or deletion of empty intervals is needed. The uncovered forward set in \([0,S]\) is the union there of
\[
 (e_i,\ell_{i+1}),\quad 0\le i<m .
\]
Indeed no interval reaches into such a gap. Conversely, at an uncovered point take the last start at or below it. All right endpoints through this index lie strictly below the point, including those of empty intervals.

Since \(1/3<S<1/2\), reflection makes coverage through \(1/3\) equivalent to coverage through \(S\). Thus success is equivalent to the following condition for every \(0\le i\le j<m\):
\[
 e_i\ge\ell_{i+1}
 \quad\text{or}\quad e_j\ge\ell_{j+1}
 \quad\text{or}\quad e_i+e_j\ge S
 \quad\text{or}\quad \ell_{i+1}+\ell_{j+1}\le S .
\]
Failure means the two open gaps intersect after reflecting the second one. Such an intersection lies in \((0,S)\) because every \(e_i\ge0\). There are at most 36 pairs for \(P=0\) and 210 for \(P=3\).

For fixed factors, \(P\) and \(\epsilon\), the starts are independent of \(J\). Every forward right endpoint decreases by at least the increase in \(J\), since \(S\) has slope \(-1\), \(w\) has slope \(-8/3\), \(z_*\) can only increase, and the third-row eligibility inequalities can only be lost. A prefix maximum preserves this property. Every disjunct in the gap formula therefore persists at lower admissible levels. In particular the passing levels above the strict lower threshold form an initial interval. Weak comparisons in the construction include its upper endpoint when the interval is nonempty. For rational inputs a rational threshold can alternatively be found by intersecting affine inequalities on each of the finitely many pieces.

If a higher level \(J+\delta\) passes with zero narrowing, \(J\) passes with any \(0<\epsilon\le2\delta/3\) while still above the strict lower threshold. Indeed \(S\) increases, \(L\) decreases, \(U\) does not decrease, and \(w\) increases by at least the increase in \(S\). Thus each higher-level forward interval and its reflection are contained in the corresponding lower-level intervals. This supplies power margins without an assumption that an individual original assignment persists. For unrestricted \(p\) one may use a fixed \(P=\lfloor 1/(2v)\rfloor\), since no separate residual exceeds \(S<1/2\). At a tested level one may also omit \(p>w/(v-w)\).

## Uniform cells

On a box of exponent triples with the hypotheses above on its ordered interior, use subscripts \(-,+\) for lower and upper load bounds. Test \(S\ge2u_+\). In the first row use \([b_+,\min(b_-+w,S)]\). In the second row use
\[
 [b_++n v_+,\ \min(b_-+v_-+n w,S-z_+^*)],
\]
where \(z_+^*=u_+\) if \(b\) is empty and \(t_++u_+>U\), and zero otherwise. In the last row use \([b_+,S-z_+]\) when \(y_++pv_+\le U\) and \(y_-\ge L-pw\). These are common subintervals at every point, so the same gap test suffices. This assertion is one-way on boxes. Boundary faces of measure zero can be removed in integration. Monotonicity persists for this test with fixed box endpoints.

## Large values of p can be essential

For any integer \(h\ge2\) choose
\[
 v=\frac{1}{16h},\quad w=\left(1-\frac{1}{4h}\right)v,\quad
 J=\frac{5-3w}{8},\quad U=\frac{1+w}{4},\quad
 t=U-(h+5/4)v,\qquad u=1/8-v/2
\]
at zero narrowing. These give \(0<v<u<t<1/4\) and \(t+4u<1\). Indeed \(v\le1/32\), \(t=3/16+w/4-5v/4\) and \(u<1/8\). Also \(t+v=U-(h+1/4)v<L\), whereas \(t+u-U=1/16-7v/4>0\). Every subset sum lies outside \([L,U]\). Consequently \(J>H\) by \(w<v\), and \(J>\sigma+2v\) since \(\sigma=U+1/16-3v/4\).

The minimum passing cap is exactly \(P=h\). For sufficiency take \(y=t+v\), so
\[
 hv<U-y=(h+1/4)v<(h+1)w .
\]
Placing \(u\) in group three or one gives \([0,S-u]\) and \([u,S]\), and \(2u<S\). For necessity take any \(w<a<v\). The first group is empty and its residual is in no test interval. Since \(t+u>U\), one has \(y\le t+v\) and \(U-y>hv\). The third residual satisfies
\[
 S-a-z>S-v-\sigma=h w+w/8 .
\]
Thus neither group can pass for \(p\le h-1\). The residual test and the overlap of the two intervals have strict slack, and failure for the smaller cap is strict at the midpoint of \((w,v)\). The distinction persists on open sets and with small narrowing. There is no universal finite cap as \(v\) tends to zero. With a strict cutoff \(v>.001\) this family includes every \(2\le h\le62\).

There is also a strict example inside the active integration ranges of v6. At \((t,u,v)=(.175,.131,.043)\) and \(J=.6105\), \(H=.609\) and \(\sigma+2v=.435\). The cap 3 fails at \(a=.04275\) without narrowing. The cap 4 succeeds with \(\epsilon=.00005\). The diagnostic below checks the original assignments directly. Neither example supplies an integrated deduction without accounting for all competing earlier terms.

## Reproduction

From this directory run

~~~sh
g++ -O3 -std=c++17 -Wall -Wextra -pedantic check.cpp -o check
./check 160
~~~

The exponents range over integer multiples of \(1/N\) under the hypotheses above. The levels are multiples of \(1/(8N)\) through \(5/8\), with narrowing 0 or \(1/(24N)\). For each cap 0, 1, 2, 3 and unrestricted, the program forms the original intervals of every labelled assignment, including the asymmetric constraint. Sorting and merging checks every real scale. It compares the result with the gap decision and, when the two necessary conditions pass, with the whole reflected union on \([0,S]\). It also checks decision monotonicity in the level and the cap. The output in check.log counts level decisions, not distinct triples.

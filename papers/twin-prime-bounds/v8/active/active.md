# Active third terms with an exact first-tail test

We keep the 3,490 selected cubes and all earlier withdrawals of v7. We improve the direct third estimates on a finer partition and then use the actual first exponent of the tail on part of that partition. The second change has a separate positive value after the first has been fully paid for.

| Direct third terms in the original seven-unit weights | Numerator at scale \(10^{18}\) |
|---|---:|
| Previous direct sum | 601799878617553 |
| Gain from refinement with earlier levels | 9752956502181 |
| Additional gain from the first tail exponent | 423208764352 |
| Revised direct sum | **611976043884086** |

The revised sum replaces the previous one. These are direct amounts before reweighting and subtracting competing descendants. No other term is included in this table.

## The decision after seeing one factor

Let \(0<v<u<t<1/4\) be three prescribed exponents, \(\sigma=t+u+v\), and let \(J>\sigma+2v\) be the total level. The remaining tail is nonincreasing, its exponents are at most \(v\), and the unused total before each factor is at least twice its exponent. At scale \(0\le a\le1/3\) the three group capacities are \((a,B,J-a-B)\), with
\[
 L=2J-1+\epsilon,\quad U=(2-2J)/3-\epsilon,\quad
 L\le B\le U,\quad S=J-L,\quad w=U-L>0 .
\]
For a partition of the three prescribed factors into loads \(x,y,z\), require
\[
 x\le a,\qquad y\le U,\qquad a+z\le S,\qquad a+y+z\le J .
\]
These inequalities are equivalent to the existence of a compatible \(B\). The separate upper residuals are
\[
 d_1=a-x,\quad d_2=U-y,\quad d_3=S-a-z .
\]
We have an immediate packing rule if some \(d_i\le w\). If \(d_2\le w\) or \(d_3\le w\), close that group at its load. The other two groups fit each subsequent factor by the ordered square tests. Otherwise the last two separate residuals each exceed \(w\), and their joint residual is \(d_2+d_3-w\). When \(d_1\le w\), the sum \(d_2+d_3\) is at least the unused total, so one of the last two groups takes the next factor. Joint feasibility is preserved and the procedure repeats.

Write \(q\) for the first exponent in a nonempty tail. If \(q\le w\), any feasible partition suffices. Unless the immediate rule already applies, put successive factors into group two until its load reaches \(L\) or the tail ends. Before each insertion its separate and joint allowances exceed \(w\), and the step that reaches \(L\) cannot overshoot \(U\). Feasibility also suffices for an empty tail.

**Proposition.** For \(q>w\), there is a feasible assignment of the four factors followed by the immediate rule if and only if some feasible assignment of the three prescribed factors has a residual in
\[
 [0,w]\ \cup\ [q,q+w].
\]
The assignment may depend on \(q\) and \(a\).

Indeed, remove the fourth factor from an immediate assignment. The tested residual either stays unchanged or increases by \(q\). Conversely an immediate assignment of the triple can take \(q\) by the preceding proof, preserving at least one immediate condition. In the other case all three residuals exceed \(w\). Put \(q\) in a group with residual in \([q,q+w]\). The last two groups have joint residual greater than either separate allowance, so this step is feasible. The tested residual is now at most \(w\). This proves the proposition. The equivalence is for the specified rule and does not assert an optimal packing theorem for all tails.

More generally, if after inserting \(q\) one allows a residual in \([p q,(p+1)w]\) for some \(0\le p\le P\), the corresponding intervals on the triple are \([0,w]\) and \([nq,q+nw]\) for \(1\le n\le P+1\). Removing \(q\) from the tested group gives \(n=p+1\). If it is removed from a different group, a positive \(p\) gives \(n=p\) since \(q>w\). In reverse, put \(q\) in the tested group and use \(p=n-1\), or apply the immediate rule. The numerical addition here uses only \(n=1\). It supplements the earlier uniform choices with \(p\le14\), which remain available on their original cells.

## A strict example inside an active cube

Set \((t,u,v)=(.1965,.1225,.0925)\). Then \(D=\sigma+2v=.5965\), the original level \(H_0=.59825\) is active, and the two flexible pair choices give a maximum of \(.607\). At any unshifted level \(.608\le J\le5/8\), put \(a=S/2\). We have \(S/2<t\), \(U<t+v\) and \(S/2<u+v\). Thus \(t\) must occupy group two alone, and \(u,v\) must split across groups one and three. The residuals in some order are
\[
 S/2-u,\quad U-t,\quad S/2-v.
\]
The first two lie strictly between \(w\) and \(v\), the third strictly between \(2w\) and \(2v\). At \(J=.608\) their values are \(.0735,.064833\ldots,.1035\), with \(w=.045333\ldots\). The residuals decrease more slowly than the respective lower bounds as \(J\) increases. No residual belongs to any \([pv,(p+1)w]\). Narrowing the capacities cannot help, since it decreases the residuals by at most \(\epsilon\) and the upper endpoint by \(2(p+1)\epsilon\).

At \(J=.610\) the new rule passes even on the full cell of denominator 16000 with lower indices \((3144,1960,1480)\), using \(\epsilon=1/(24\cdot16000)\). Both exact algorithms below check this in example.cpp. The v7 routine on this cell returns \(77680/128000=.606875\). The strict failure at \(.608\) persists on an open portion of the cell. This example is part of the same selected cube as a numerical gain and carries no extra credit.

## Finite verification for the whole continuum

Use subscripts \(-,+\) for lower and upper bounds on each subset load over one exponent cell. For each of the 27 labelled partitions discard \(y_+>U\) and clip the scale to
\[
 [A,B_0]=[x_+,\min(S-z_+,J-y_+-z_+)] .
\]
For \(q\in[w,v_+]\), use any one of the following rows, always clipped to that scale interval.

| Residual | Immediate case | After inserting the first factor |
|---|---|---|
| First | \(a\le x_-+w\) | \(x_++q\le a\le x_-+w+q\) |
| Second | \(U-y_-\le w\) | \(U-y_--w\le q\le U-y_+\) |
| Third | \(a\ge S-z_--w\) | \(S-z_--w-q\le a\le S-z_+-q\) |

The rows suffice uniformly over the cell. Requiring the union to cover the rectangle \([0,1/3]\times[w,v_+]\) allows different rows at different \((a,q)\). Coverage in particular gives a feasible assignment at every scale for smaller or absent tail factors. If \(v_+\le w\), check feasibility alone. Using adverse endpoints may drop possible successes. The tests of this rectangle itself are exact.

**Horizontal sweep.** The code in exact.hpp maintains the highest remaining tail coordinate \(t_0\), initially \(v_+\). Each row has a closed eligibility interval in \(q\), an effective left endpoint equal to a maximum of two affine functions, and an effective right endpoint equal to a minimum of two affine functions. Slopes are \(-1,0,1\). Just to the left of \(t_0\), evaluate affine functions by ordering their values at \(t_0\) and using negative slope to break ties. Starting at zero, take the eligible interval reaching farthest among those with left endpoint already reached. If the interval chain cannot reach \(1/3\), there is a genuine gap immediately below \(t_0\).

For each chosen row require the previous effective right endpoint to be at least its effective left endpoint. This gives the four comparisons of the previous two right functions with the next two left functions. Also enforce that the final right endpoint reaches \(1/3\). Keep the largest lower threshold on \(q\) arising from these comparisons, row eligibility and \(q\ge w\). An inequality \(c+s q\ge d+r q\) contributes \((d-c)/(s-r)\) if \(s>r\), and otherwise already persists for decreasing \(q\). The chain certifies the whole band down to this maximum threshold. A row whose right endpoint drops below its own left endpoint within the band does not invalidate this induction, since the preceding covered segment then already reaches past that row's right endpoint. Restart at the threshold if it exceeds \(w\). Each threshold is strictly smaller than the preceding one and belongs to a finite set of crossings and eligibility endpoints. Closed intervals give the boundary scales and tail coordinates by continuity.

**Independent vertical check.** For every proposed first-factor level increasing a fine-cell credit, orthogonal.hpp enumerates all assignments in base three. It partitions the scale at feasibility and immediate-case endpoints. Within each resulting open interval the feasible set is fixed. Unless an immediate rule applies, each feasible assignment supplies these intervals in \(q\):
\[
 [a-x_--w,a-x_+],\quad [U-y_--w,U-y_+],\quad
 [S-z_--w-a,S-z_+-a] .
\]
First try their common subintervals over the scale interval. If these do not cover \([w,v_+]\), split the scale at all crossings of a lower endpoint with an upper endpoint and with the fixed boundaries, including comparisons of upper endpoints with those boundaries. Between successive crossings the truth of every overlap and boundary comparison is constant. One midpoint per resulting open interval therefore suffices. With the stated integer units all crossings have denominator at most two, and the midpoint coordinates at most four. The finite union of closed strips also covers the omitted boundaries. This second check uses neither the horizontal sweep nor its choice of chains.

## Refinement and charges

Retain the selection in v7/active/revised.txt, copied as prior.txt. Each chosen cube has side \(1/800\) and contains \(20^3\) parent cells of denominator \(N=16000\). On each parent recompute the previous direct numerator \(C\) exactly using the v7 routines. If \(C>0\), record the level \(b_0\) giving that credit, in units \(1/(8N)\). If \(C=0\) put \(b_0=0\). The program checks the sum of all parent numerators against every recorded cube amount.

Use only the ordered interior with \(t+4u<.98\) and \(H_0>D\). Here \(T(s)=\min((1+s)/2,1-3s/2)\) and \(H_0\) is the maximum of
\[
 T(t),\quad T(t+u),\quad T(\sigma),\quad \min((5-3v)/8,1-2u)
\]
and the two conditional values \(T(t+v),T(u+v)\) when they exceed \(t+v+2u,u+v+2t\), respectively. The difference \(H_0-D\) is coordinatewise nonincreasing. Each affine piece has this property and conditional eligibility can only disappear as the coordinates increase. Discard a parent inactive at its lower corner. Subdivide each remaining parent by a factor \(h=2\) per coordinate when active at the upper corner, and \(h=4\) otherwise. Write \(n=hN\). Keep children where the upper corner satisfies the strict activity test and \(t+4u\le.98\), with the equality face removed.

Every newly used child stays within a previously selected cube. The old fourth through seventh terms touching any such cube were already withdrawn in full, and the additional fifth terms were dropped throughout these cubes. The other deeper or short-factor terms require \(t\ge.2\). The inactive corrections require \(H_0\le D\), and the separate placement deduction with \(t+4u\ge.98\) is outside the support. Thus a previously uncredited active child can receive a new direct estimate without competing credit. No decision outside the selected cubes changes.

On a child with lower indices \(i,j,k\), use level units \(1/(8n)\). Take \(P\) to be the v7 upper bound on \(8nH_0\) from base. For the first computation, let \(b\) be the maximum of \(P,h b_0\) and the earlier lower bounds from the two flexible pair placements, the v5 bridge and the v6 gap criterion. These are the same formulas as in v7, evaluated on the child. A positive \(h b_0\) remains a guaranteed level on the child because the parent guarantee was uniform. When a bound is attained only in the limit, use the interior exhaustion of v7.

For the second computation, only in cubes with third lower index at least 68 on the grid of denominator 800, try a higher integer level \(b'>b\) with \(J=b'/(8n)\) and narrowing \(\epsilon=1/(24n)\). The search initially tests \(b+1\) and after success bisects toward \(\min(5n,8n-16(j+1))\). Only successes are used. No monotonicity of this search is required. In units \(1/(24n)\) the capacities have total \(3b'\) and endpoints \(6b'-24n+1,16n-2b'-1\). The quantities used to compare the affine functions and their crossings fit signed 32-bit integers for \(n\le64000\). All endpoint constants have absolute value below \(100n\), and such comparisons have multipliers at most four.

The strict threshold \(J>H_0>D\) and the support inequality give the prescribed square tests. Take the sieve level for the tail slightly below the total minus the largest prescribed sum on smaller compact boxes, as in v7. The two tail supports satisfy the requisite square tests there. The narrowed capacities give \(2J-B\le1-\epsilon\) and \(2J+3B\le2-3\epsilon\). As in the earlier signed convolution argument, use \(a=\log_X N_{\rm scale}-\delta\), \(0<\delta<\epsilon/4\). At fixed scale choose the partition on a representative tuple including its tail and freeze the slot sets on the relative box. No condition on how the partition would be chosen at other tuples remains in the convolution. The strict margins absorb product variation and the small divisor. The same interior limits as in v7 give the integral estimate.

## Directed numerators

As in v7 let \(M=200000\), and let \(f_j\) denote the table for the normalized lower sieve function at argument \(j/M\) scaled by \(10^{13}\). For \(l>P\) take
\[
 A=\left\lceil\frac{M(P-8(i+j+k))}{8k}\right\rceil,\qquad
 d=\left\lfloor\frac{M(l-P)}{8(k+1)}\right\rfloor .
\]
The starting argument is at most \(A/M\) and the increment at least \(d/M\). Activity ensures \(A\ge2M\). With the earlier concavity and table error bounds the child numerator is
\[
 c(l)=\left\lfloor\frac{10^5 n g\max(0,f_{\min(12M,A+d)}-f_A-4000)}
 {7(i+1)(j+1)k(k+1)(1+1_{i=j})}\right\rfloor ,
\]
using zero for \(l\le P\) or \(A\ge12M\). Here \(g\) is the original pair weight. This integrates \(1/v^2\) exactly and uses adverse endpoints for \(1/t,1/u\). We have \(j>k\), leaving only the \(i=j\) ordering triangle. The division uses signed 128-bit arithmetic, with numerator below \(10^{24}\).

For each parent form
\[
 C_1=\max(C,\sum c(b)),\qquad
 C_2=\max(C_1,\sum\max(c(b),c(b'))) ,
\]
using zero for the second option if no success was found. These are comparisons of complete lower sums on a common parent. No separate credit from the previous sum is added to the refined sum. In particular \(C_1-C\) measures the gain available without the new first-factor placement and \(C_2-C_1\) its further contribution. All 3,490 cube sums increased, with a further first-factor contribution on 56 cubes. The second algorithm verified 578,616 improved child levels. Grouping the total gain by the previous parent credit gives 3190704401195 on parents with \(C>0\) and 6985460865338 on parents with \(C=0\).

The pair-weight boundaries are aligned with the cubes. To change weights, multiply each revised cube amount by the exact ratio of new to previous normalized pair weight on that cube, as in v7. Existing fifth terms and withdrawals stay separate.

## Reproduction

The files prior.txt and revised.txt list three cube indices and the corresponding direct numerator. Each row in gains.txt contains the same indices, the sums of \(C_1-C\) and \(C_2-C_1\), the total gain on previously credited and previously uncredited parents respectively, and the number of improved child levels checked independently. The two decompositions of the gain agree on every row.

From this directory run

~~~sh
g++ -std=c++17 -O3 -Wall -Wextra -fopenmp active.cpp -o active
./active > repeated.txt 2> repeated.log
cmp repeated.txt gains.txt
cmp repeated.log active.log
g++ -std=c++17 -O3 -Wall -Wextra example.cpp -o example
./example
python3 -B verify.py
~~~

The active calculation requests two OpenMP threads. The optional command \(\texttt{python3 -B verify.py /path/to/v7}\) also compares prior.txt and the two inherited headers with the v7 source tree.

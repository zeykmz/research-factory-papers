# Choosing where to stop the expansion

Use the notation of [version 3, Parts I–III](https://github.com/zeykmz/research-factory-papers/tree/ad07d0357900bbfe7df64da505ab91bfb9b091c1/papers/twin-prime-bounds/v3). Order the prime exponents \(t>u>v\), put \(\sigma=t+u+v\) and write \(H=H_3\). Consider the region
\[
 .160\le t<.200,\quad .100\le u<t,\quad .035\le v<\min(u,.110),
 \quad t+4u<.980,\quad H>\sigma+2v.
\]
In contrast with the first region of v3, the old third lower bound is already positive. Here an improvement at the third term can destroy part of the improvement obtained by expanding that term further. We compare the two estimates on a common partition and account for the old credit explicitly.

## The direct choice

Set \(T(a)=\min((1+a)/2,1-3a/2)\). The two candidates from the placement lemma of v3 give the level
\[
 V=\max(\min(T(t+v),1-2u),\ \min(T(u+v),1-2t)).
\]
The first two square conditions follow from \(2t<T(t)\) and \(t+4u<1\). The third follows from activity. On the part where \(V>H\), the new deduction in comparison with stopping at the original third level is the integral of
\[
 \frac{g(t,u)}{7tuv^2}\left(f((V-\sigma)/v)-f((H-\sigma)/v)\right).
\]
On the rest use the old third estimate. Each fixed choice can be made on a finite union of boxes. Strict margins on compact subregions suffice as in v3. Omitted strips of the negative third term cost a vanishing amount in the limiting comparison.

For the computation use mesh \(1/N\), with \(N=16000\) and lower indices \(i\ge j>k\). Weight breaks are aligned. Work in level units of \(1/(8N)\). Require old activity at the upper corner. Indeed each candidate minus the activity threshold is nonincreasing in every coordinate, and the older conditional tests can only lose eligibility as the coordinates increase.

Let \(P\) bound the old level above. The routine base in moments.cpp takes the maximum of the separate upper bounds. For a candidate \(T\) applied to a sum with scaled range \([x,x+n]\) use the minimum of \(5N,4(N+x+n),8N-12x\). Include conditional candidates if they pass at the lower corner. For the special third minimum use \(\min(5N-3k,8N-16j)\). To get a lower bound \(L\) on the new level, instead take the minimum of the two endpoint values of each \(T\), and take the adverse endpoint of each other affine function before forming the minima and maximum.

Retain \(L>P\). At scale \(M=200000\) use
\[
 a=\left\lceil\frac{M(P-8(i+j+k))}{8k}\right\rceil,\qquad
 d=\left\lfloor\frac{M(L-P)}{8(k+1)}\right\rfloor .
\]
The old argument is at most \(a/M\) and the increment at least \(d/M\). Since \(f\) is increasing and concave above 2, a lower bound follows by using these two arguments and capping the endpoint at 12. Drop starting arguments at or above 12. At scale \(Q=10^{13}\) subtract 4000 units for the two table errors, as in the [quadrature proof](https://github.com/zeykmz/research-factory-papers/blob/c1c629edccb59cdb436278769708dd84cd66c770/papers/twin-prime-bounds/v2/quadrature/proof.md). Let \(D\) denote the remaining nonnegative numerator, clipped below at zero.

Integrate \(1/v^2\) exactly and bound the first two densities at their upper endpoints. The contribution in units of \(10^{-18}\) is at least
\[
 \left\lfloor\frac{10^5 N g D}{7(i+1)(j+1)k(k+1)(1+1_{i=j})}\right\rfloor .
\]
The last factor accounts for the triangle when the first two indices coincide. The numerator is below \(2\cdot10^{23}\) in signed 128-bit arithmetic. The sum fits in signed 64 bits by comparison with the original third correction. A rational interval implementation at denominator 1000 gives the same 135 grouped numerators as the compiled program on that grid.

## Paying for each displaced cell once

Partition the first three coordinates into cubes with mesh \(1/800\), indexed by a triple \(b\). Let \(A_b\) be the new direct deduction in that cube, zero outside the credited cells. Let \(Z_b\) be the deduction proved in Part III from fifth terms with old lower bound zero. Both calculations use meshes divisible by 800. A cube need not be wholly eligible. The direct choice applies only on eligible finer cells inside the cube.

Let \(c_e\) be a credited v3 moment cell at any depth from four through seven. It can use averages or reflections, so we must be willing to give up its **entire** contribution when any part is replaced. Define \(I_e\) to be the set of cubes intersecting its first three coordinate intervals off the boundaries, allowing ordered ties. For any chosen set \(S\) of cubes the additional deduction over v3 is at least
\[
 B(S)=\sum_{b\notin S} Z_b+\sum_{b\in S} A_b
         -\sum_{e:\ I_e\cap S\ne\varnothing} c_e .
\]
Indeed, stop on the credited active third cells in the selected cubes. Elsewhere the old expansion remains available. Every retained moment cell lies entirely outside the changed set. At an unselected cube we add only the Part III gain, since the original fifth and later improvements there vanish on its support. The first v3 placement deduction requires inactivity at the third step. The second requires \(t+4u\ge.98\). Both are untouched. The remaining v3 terms with smaller last factors or depth beyond seven require \(t\ge.2\). This also separates the terms of Part IV below. Removing additional positive moment cells where the direct choice is unused merely weakens the bound.

For one old index \(i\) of denominator \(n\), the indices met are exactly the integers from
\[
 \left\lfloor 800i/n\right\rfloor
 \quad\text{through}\quad
 \left\lfloor(800i+799)/n\right\rfloor .
\]
There are at most two since \(n\in\{4800,2000,1000,800\}\). For the three positions use the Cartesian product and keep weakly decreasing triples. All met cubes are inside a single cube of denominator 200. Hence we can compute the bill independently in each such block. The regrouping script instruments the v3 kernel at the loop over the first three primes, before aggregating the separately rounded terms. The file for each depth begins with the 178 four-column block sums. The remaining two-column rows give a code and the sum of the charges with that code. For lowest fine indices \(a,b,c\) pack the code as
\[
 8(100(160a+b)+c)+4e_1+2e_2+e_3,
\]
where \(e_i\) indicates that two indices are met at that coordinate. This encoding is only used on the production grids. Replacing the original upper limit on the first index by .2 loses no relevant charges. On mesh \(1/200\) an independent enumeration checks all 712 block sums on that smaller test grid.

## The finite decision

Start with the fifth-term estimate everywhere. Each cube with \(A_b>Z_b\) has a possible profit \(A_b-Z_b\). Choosing it requires paying for every old cell it touches. Use one node for each profit and one for each group of cells with the same intersection set. Send an arc of the profit from the source to its node, one of each charge from that node of charges to the sink, and arcs from profit nodes to their required charges of capacity greater than the sum of all profits. A minimum cut never breaks such an arc, since excluding every profit costs less. Its source side therefore describes a feasible decision, and the cut cost is the omitted profit plus the required charges. The file selected.txt specifies the actual decision. Its value can be checked without trusting optimality or running a flow algorithm.

| Component | Integer at scale \(10^{18}\) |
|---|---:|
| Direct on 1,897 selected cubes | 262764613349702 |
| New fifth retained elsewhere | 48935406545376 |
| Withdrawn at depth 4 | 181495777514618 |
| Withdrawn at depth 5 | 22068990859270 |
| Withdrawn at depth 6 | 4601467765964 |
| Withdrawn at depth 7 | 320386058943 |
| Net additional deduction | **103213397696283** |

The direct check in certificate.py reads the chosen indices and charges the old cells by endpoint membership, independently of the optimization in closure.py. The four withdrawals total 208486622198795. At no point is the gain of the stronger third estimate added to the full old descendant sum.

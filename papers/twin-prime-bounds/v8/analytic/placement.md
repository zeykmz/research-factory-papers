# An exact placement criterion for ordered square support

The construction below reduces the modulus placements used in the signed estimate to a single condition on the large prime exponents. It gives direct proofs of the two placement inputs at the required levels. The analytic convolution estimate remains an input.

## Independent capacities

Let \(b_1\ge\cdots\ge b_s>0\) satisfy
\[
 \sum_{i<j}b_i+2b_j\le J\qquad (1\le j\le s).
\]
Take \(0\le L\le U\le J\), \(S=J-L\), \(w=U-L\) and \(0\le a\le S\).

**Proposition.** The following conditions are equivalent.

1. The list fits in three groups of capacities \((a,B,J-a-B)\) for some \(B\in[L,U]\).
2. The sublist of entries strictly greater than \(w\) fits in three groups with independent upper bounds \((a,U,S-a)\).

In particular, if \((x,y,z)\) runs over the loads of all partitions of the sublist, the set of successful scales is exactly
\[
 \bigcup_{y\le U}[x,S-z],
\]
with reversed intervals omitted. This set is invariant under reflection about \(S/2\).

**Proof.** Necessity follows from the three upper bounds. For sufficiency, replay an assignment of the sublist in the original order. Write \(x,y,z\) for the current loads. Stop as soon as \(y\ge L\) or \(z\ge J-U-a\), testing also the initial state. At an initial tie give priority to the third group.

If the second group reaches its threshold first, set \(B=y\). Then \(B\le U\) and \(z\le J-U-a\le J-B-a\). If the third group reaches its threshold first, set \(B=J-a-z\). Then \(L\le B\le U\) and \(y\le L\le B\). One group is now full. The unused capacities in the other two sum to at least twice the next entry by the square inequality. Place that entry in either group with sufficient room and repeat.

If neither threshold has been reached by the end of the sublist, put successive remaining entries into group two until its threshold is reached or the list ends. Each such entry is at most \(w\) and the previous load is below \(L\), so the load never exceeds \(U\). If the list ends without a threshold being reached, any \(B\in[L,U]\) works. This proves sufficiency. The interval formula follows by solving \(x\le a\) and \(z\le S-a\). Interchanging the outer groups proves the symmetry. \(\square\)

This equivalence is about the existence of an assignment. A proposed assignment to the independent upper bounds may have \(a+y+z>J\). The chronological construction is essential because it can change all entries after the first threshold.

Two useful consequences concern a prescribed initial segment. Once it fits the independent upper bounds with one residual at most \(w\), **every** continuation satisfying the square inequalities fits. Indeed, the two other residuals sum to at least the remaining total at level \(J\), because the three upper bounds sum to \(J+w\). Finish the assignment to those bounds by the two-group argument and apply the proposition. More generally, if every subsequent entry is at most \(v\), one residual in \([pv,(p+1)w]\) for an integer \(p\ge0\) suffices. Insert up to \(p\) subsequent entries greater than \(w\) there. Either the sublist ends, or the residual is now at most \(w\).

## Direct placement for the upper sieve

Let \(J<3/5\) approach \(3/5\) from below and take
\[
 L=J/3,\quad U=4J/9,\quad S=2J/3,\quad w=J/9.
\]
For the upper support suppose \(\sum_{i<j} b_i+3b_j\le J\) at each odd position. This implies all square inequalities by order. It also implies \(b_7\le w\), so the proposition needs only the first six entries. Extend short lists by zeros. The following proof uses the pair choices of [Pascadi, Lemma 5.3](https://arxiv.org/pdf/2505.00653v2) with the smaller sublist above.

Set \(A=(b_1,b_4)\), \(D=(b_2,b_3)\). Either pair \((r,s)\) followed by \(b_6\) fits in the two outer groups, whose total capacity is \(S\). Indeed,
\[
 2r\le S,\qquad r+2s\le S,\qquad r+s+2b_6\le S.
\]
For the last two bounds average \(r\le J/3\) with \(r+4s\le J\) and \(r+2s+4b_6\le J\), respectively. These latter inequalities follow by order from the cubic tests at positions three and five.

If \(b_5\le w\), place \(D\) in group two. It fits since
\[
 3(b_2+b_3)\le b_1+b_2+3b_3+b_1\le4J/3.
\]
The outer groups take \(A\). If \(b_5>w\), then
\[
 b_1+b_2+b_3+b_4+2b_5\le J-b_5<8J/9=2U .
\]
Hence one pair together with \(b_5\) fits in group two. The other pair followed by \(b_6\) goes to the outer groups. Restrict to entries exceeding \(w\) and apply the proposition. This works for every \(0\le a\le 2J/3\). Uniformly in the resulting second capacity,
\[
 2J-B\le 5J/3<1,\qquad 2J+3B\le10J/3<2.
\]
This proves the needed upper placement without invoking a distribution theorem for linear sieve weights.

## Prescribed factors

For \(1/2<J<5/8\) set
\[
 L=2J-1+\eta,\qquad U=(2-2J)/3-\eta,
\]
with \(\eta>0\) sufficiently small. Then \(S>1/3\), \(2J-B\le1-\eta\) and \(2J+3B\le2-3\eta\). Write \(T(A)=\min((1+A)/2,1-3A/2)\).

Select a subset of an initial segment of the list, of total \(A\). Let \(M\) be the maximum of the square-test left sides on the ordered complement within that segment, taking zero for the empty complement. The inequalities
\[
 J<\min(T(A),1-M)
\]
give \(L<A<U\) and \(M<S\) after narrowing. Place the selection in group two and split the complement between the outer groups by the two-group argument at level \(S\). The second residual is below \(w\), so the rest of the list fits. This includes every older test \(A+M<T(A)\) at a level approaching \(T(A)\), since \(2T(A)\le1+A\).

In particular this treats the initial sums \(t,t+u,t+u+v\) and the two eligible pairs \(t+v,u+v\) in the third level. For its other entry, suppose
\[
 0<v\le u\le t\le1/4,\qquad
 (1+t)/2<J<\min((5-3v)/8,1-2u).
\]
Then \(t<L\), \(2u<S\) and \(v<w\) for sufficiently small \(\eta\). Put \(t\) in group two and \(u\) in the larger outer group. Every later factor is at most \(w\), so the proposition applies. If this entry fails to improve on \(T(t)\), the first selection already suffices.

## Strict scales and signs

Freeze the total level on a compact interior cell with fixed positive margins. For \(X^{2\delta}\le N\le X^{1/3+\delta}\) use \(a=\log_X N-\delta\). With capacities \((a,B,C)\) of sum \(J\), the left exponents in the last two tests of [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2) are
\[
 2\log_X N+B+2C=2J-B+2\delta,\qquad
 2\log_X N+5B+2C=2J+3B+2\delta .
\]
Take \(\delta\) first small compared with the strict margins, then \(\sqrt\nu<\delta/100\), and finally \(\epsilon=\delta/200\). The first group saves \(\delta\) and attaching the small divisor to group three costs at most \(2\sqrt\nu\) in either displayed exponent. Fixed dyadic factors, relative boxes and a change of height from \(X\) to \(X/\log^K X\le Y\le X\) cost \(o(1)\) in the exponents.

Choose the final assignment at a representative tuple and fixed \(N\). Keep its positions across the relative box, with no extra restrictions recording the placement process. On a box where ordering, cutoffs and the two sieve supports have already been separated, the sign of each large-divisor term depends only on the length. The small coefficient belongs to group three alone. Consequently the three modulus sums separate, with bounded multiplicities by unique factorization for fixed \(\nu\). This gives the signed sum required by Proposition 4.4. The argument gives no estimate for a sum of absolute discrepancies over individual prescribed tuples.

## Finite check

The standard-library script check.py enumerates every nonincreasing list of positive integers satisfying the square tests for integer levels \(1\le J\le13\). For a partition of the **entire** list with loads \((x,y,z)\) and \(y\le U\), the least possible second capacity is \(\max(L,y)\). Thus its exact interval of successful real scales is \([x,J-z-\max(L,y)]\). The script compares the union of these intervals with the proposition for every integral \(0\le L\le U\le J\). It checks 53,046 equalities on 662 lists including empty lists. On the 397 lists also satisfying the upper cubic support, it checks the full interval \([0,2J/3]\) at \((L,U)=(J/3,4J/9)\) by the first method alone. These tests supplement the proof for arbitrary real exponents.

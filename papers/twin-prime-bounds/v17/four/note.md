# Reverse traversal and independent checks on the four-factor sum

The two columns concern disjoint parts of the original third domain in the compact proof. The first column after the bin indices requires original third activity and pays only for the fourth change. The second requires original inactivity and pays only for a new third activation. The two sums can be combined in this shortened route. Neither is an additional payment on top of a continuation already using those third or fourth terms.

## Independent enumeration

The implementation fixes the middle index \(u\) in decreasing order, then descends through \(t\ge u\) and the third index \(v\le u\). It keeps every subset of the positions already inspected. A state records the selected sum and cardinality, the omitted sum and cardinality, and the two limiting complement maxima at the low and high corners. Omitting a coordinate \(k\) updates the maxima by comparing the old values with
\[
 s+2k,\qquad s+j+2(k+1),
\]
where \(s,j\) are the omitted sum and count before this step. A candidate is evaluated immediately after its last selected position. This fixes exactly the initial segment for the complement test. In particular a selection consisting of only the second position does not have to pay for the third or fourth position in that test. The later positions remain subject to the full ordered square tests.

For a selected integer sum \(x\), write \(d=N-4x\). Its level is \(5N-\max(d,-3d)\), so the maximum on a sum interval is at the closest point to \(N/4\). The original conditional tests are evaluated directly in the rearranged form
\[
 x+2m<N,\qquad 5x+2m<2N.
\]
These tests are coordinatewise decreasing in availability, so a candidate unavailable at the low corner is unavailable everywhere. If eligible at a point, its value there is below \(1-m\) in unscaled units by \(x+m<T(x)\) and \(2T(x)\le1+x\). The implemented upper cap on conditional choices is therefore valid. Three original unconditional choices are kept as additional candidates for the lower price. They cannot exceed the parent upper bound.

The activity difference decreases as any prefix coordinate increases. Every selected level grows at most four scaled units per step and the threshold increases by at least eight. The high corner is therefore a sufficient witness of activity. The old level upper bound at or below the low activity threshold is sufficient for inactivity. These criteria are disjoint and may leave some boxes unused.

For the fourth choice the program constructs an entire range of terminal indices for each of the eight selections in the preceding triple, including the empty subset before taking the terminal prime. Let \(p\) be the larger of the parent upper bound and the best lower level already found in the first three positions. Write \(a\) for the earlier selected sum and \(d\) for its cardinality. The lower level of the new selection can beat \(p\) only if \(8(N-m_{\rm hi})>p\) and
\[
 \lfloor p/4\rfloor-N-a+1\le z
 \le\lfloor(8N-p-1)/12\rfloor-a-d-1 .
\]
The code intersects these ranges with the actual terminal range, fills their maxima and scans in reverse. This computation differs from a per-terminal enumeration of the masks. Whenever the preceding lower level already beats the parent, the entire allowed terminal range remains in consideration.

## Bounds and signs

The general placement condition is the one in the prescribed-factors section of v14/compact/base/placement.md. When a candidate beats the inherited level it is above \(1/2\). Take interior levels below \(\min(T(a),1-m)\), satisfy the complement tests through the last selected position and then use the full square tests for the remaining entries. The original triple activity ensures the next ordered square test. A new triple activation is used only if the new level passes its own third test. The lower estimate on a third term needs both split supports. The fourth contribution has the upper sign after a single least-prime extraction on a negative term and uses the upper support.

The signed arrays contain \(-F,f\). They are reconstructed from the two endpoints and twice the strict interior sum in the delay integrals. A positive fourth contribution has start index
\[
 \left\lceil \frac{(P-8s)M}{8z}\right\rceil-M,
 \quad M=200000,
\]
strictly above \(M\) by activity and \(z<v\). When \(104z\le P-8s\) this is at least \(12M\), justifying the initial skip. For the newly active third contribution the start index is exactly \(2M\), since the preceding lower ordinate is zero throughout. The increment is rounded down in each case. Concavity and monotonicity give the correct lower direction for an increase in the signed ordinate. The terminal prime lies in a strictly lower index bin than its predecessor. Tied earlier coordinates use the product of reciprocal integrals divided by the run factorials. Reversing the roles or treating a terminal tie as an independent variable is unsafe.

For \(N\le8000\) the denominator before applying the terminal factor is less than \(6\cdot4000^3\), and \(z(z+1)<960^2\). The stored denominator therefore fits signed 64 bits. Products of the scaled weights and ordinate increments use signed 128 bits. For a block of the first two bins, each leading reciprocal sum is below 1 by midpoint convexity, the third reciprocal sum is below \(\log 24<4\) when present, and the terminal sum telescopes to at most 200. Even dropping order constraints and factorials, either subtotal at the internal scale is bounded by \(2^{30}10^{18}\cdot2\cdot4\cdot200<2^{101}\). This bounds partial sums before the range assertions.

## Reproduction

Here the threshold is the deduction required to reach 3.176883 starting with the 20000 mesh third charge and the v16 single extraction. The 60000 mesh would give a lower starting charge. It plays no role here.

Use verify.py for the saved rows and replay.py with --weights pointing to the compact weight file for the 400-grid sample. To recompute the full four-factor calculation, run isolated.py --full. Both programs use the same source weights.

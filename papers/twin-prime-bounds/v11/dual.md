# How much can the weights alone achieve?

Use twenty small intervals starting at \((120+i)/1000\), \(0\le i<20\), of length .001, with the v9 heights unchanged. The other intervals start at .140 and follow v9. Allow arbitrary real coefficients \(c_t\ge0\) on all 1,540 unordered triples of small labels, in units of \(1/D\), \(D=100000\). Write \(I_t\) for the ordered integral of Part V. Its value is zero except for 468 triples.

For a complete profile \(p\) let \(H_{pt}\) count the three-element subsets of its small positions having labels \(t\). Repetitions of a label are permitted, repetitions of a position are excluded. Put \(q_p=\max(0,R_D(p))\) as in Part IV. Let \(b_p\) be the upper price per unit of the additional integer payment in Part IV, **without** the density correction of Part II. It includes \(10/3\) and \(1/D\). Before final rounding the net deduction in this model is
\[
 G(c)=\sum_t I_t c_t/D-\sum_p b_p\left(\sum_t H_{pt}c_t-q_p\right)_+ .
\]
We upper bound this objective for all such arrays, including those outside the search constraints.

## A finite witness

Choose numbers \(0\le\lambda_p\le b_p\) satisfying
\[
 \sum_p H_{pt}\lambda_p\ge I_t/D\qquad\text{for every }t .
\]
For any real \(u\), \(b_p u_+\ge\lambda_p u\). Multiply out this inequality for all profiles. Nonnegativity of every \(c_t\) gives
\[
 G(c)\le\sum_p\lambda_p q_p .
\]
Only profiles with nonzero multiplier need be enumerated. Integrals with zero volume have the required dominance for free. This uses weak duality and needs no claim about the solution of a numerical optimization problem.

## Encoding and verification

Each row of multipliers.txt lists three to five small indices in decreasing order with ties allowed. In some rows of length three there is also an exterior endpoint \(e\) between 255 and 281. The final integer is \(10^{24}\lambda_p\). Every row implicitly ends its **profile** with one more factor in the zero-height interval \([.282,1]\).

All coordinates other than this last factor range over unit intervals in thousandths. Their lower endpoints are \(120+i\) for each small label and \(e\) when present. Include 282 as the last lower endpoint. Denote the list of endpoints by \(A\) and its length by \(r\). The check \(\sum A+r-1<1000\) guarantees that the last factor stays in its interval for every point of the first \(r-1\) unit intervals. The projected section is the whole unit cube. Consequently
\[
 b_p=\frac{10000}{3D\,M\prod_{x\in A} x},
\]
with \(M\) the product of the multiplicity factorials of the small labels. The single exterior endpoint, if present, is different from the final one. Different rows must encode different profiles. The check also recomputes \(q_p\) from all single and pair heights.

With upper integral numerators at scale \(10^{24}\) the certificate verifies all 468 nontrivial inequalities and all 4,644 multiplier caps. The result is
\[
 10^{24}\sum_p\lambda_p q_p=37706093423478400950.
\]
Rounding up gives the stated ceiling. The grid-only deduction after the density change exceeds this rounded ceiling by 208350544912 units of \(10^{-18}\). Part V improves the margin to 208489568397 units.

The exploratory search retained a subset of profiles, solved a floating-point linear program, and rounded proposed weights down. We used only exact recomputation of the full payment for the resulting array. For the dual we clipped tentative multipliers to their caps and covered residual shortfalls by the corresponding three-small-label profiles. The certificate uses the final integers alone.

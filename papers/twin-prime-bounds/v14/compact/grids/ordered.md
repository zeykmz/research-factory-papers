# The reciprocal product in a whole-cell calculation

This calculation has two uses. The shorter proof combines the whole-cell values with the upper estimates for \(B\) and \(C\) and the directed mass upper bound charged at \(10/3\). It does not use the selected cubes, stopping conventions, regional or terminal savings, negative triples, or the v13 withdrawal calculation. The extension of v13 uses only the extra improvement on cells that are disjoint from every selected cube. The two final estimates cannot be combined additively.

## Recovering a product of one-dimensional means

For the first \(K=D-1\) positions write \(k_i=\lfloor Nt_i\rfloor\) and \(x_i=Nt_i-k_i\), and put \(w=Nt_D\), \(z=\lfloor w\rfloor\). Relative to the reciprocal minima, the density multiplier is
\[
 R_K U,\qquad R_m=\prod_{i=1}^m\frac{k_i+1}{k_i+x_i},\quad
 U=\frac{(z+1)^2}{w^2}.
\]
A product over complete tied runs is symmetric under each permutation within a run. Therefore its average on the ordered region is the cube average, with the factorial divisor retained separately for the volume. This does not require the integrand of the sieve difference itself to have any symmetry.

If \(k_K>z\), the terminal coordinate is independent of the preceding ordered offsets and \(\mathbb E U=1+1/z\). Let \(\Delta\) be the nonnegative difference of the two sieve ordinates, \(I\) a pointwise lower bound, \(P\) a lower bound for its uniform mean and \(M\) a lower bound for its mean with the terminal reciprocal-square probability density. Use \(P=I,\ M=0\) for tied earlier coordinates. Then
\[
 \begin{aligned}
 \mathbb E(R_KU\Delta)
 &\ge\max\{P+I/z,(1+1/z)M\}\\
 &\quad+I(1+1/z)(\mathbb E R_K-1).
 \end{aligned}
\]
Indeed \(U-1\) and \(R_K-1\) are nonnegative, and only the last summand factors by independence. If \(k_K=z\), drop one terminal multiplier and retain \(I\,\mathbb E R_D\). The latter product is symmetric even on the final tied run.

For \(d=2k+1\) one has, by integrating the geometric series of \(1/(1-t^2)\) on \([0,1/d]\),
\[
 L(k)=(k+1)\log(1+1/k)
 \ \ge\ (k+1)\left(\frac2d+\frac2{3d^3}\right)
 =1+\frac{3d^2+d+1}{3d^3}.
\]
Consequently \(\mathbb E R_m=\prod_{i\le m}L(k_i)\). Starting at \(A=10^8\), \(a_0=A\), set
\[
 a_{i+1}=a_i+\left\lfloor a_i\,\frac{3d^2+d+1}{3d^3}\right\rfloor
 \quad(d=2k_{i+1}+1).
\]
Induction gives the lower bound \(a_m/A\) for the full mean. We also retain the earlier comparison \(1+m^2/(2\sum k_i+m)\) from convexity and Cauchy–Schwarz. Indeed the cube mean of one factor is at least its value at \(x_i=1/2\) by convexity. Hence
\[
 \mathbb E R_m\ge \prod_{i\le m}(1+1/(2k_i+1))
 \ge 1+\sum_{i\le m}\frac1{2k_i+1}
 \ge 1+\frac{m^2}{2\sum_{i\le m} k_i+m}.
\]
Both choices retain the same baseline estimate and improve only the amount proportional to the pointwise minimum \(I\).

Compare the two resulting whole-cell payments after downward rounding, retaining the larger. The increment used to update the strong proof is a difference of **rounded enclosures of the same cell**. It is legitimate only where the old enclosure has been credited.

## Bounds for arithmetic

Here \(4\le k_i<1200\), with \(m\le7\). Each exact mean lies between 1 and \(5\log(5/4)<1.12\) by monotonicity in \(k\). The rational lower factor is decreasing since it is \(1+1/d+1/(3d^2)+1/(3d^3)\). Its value at 4 is \(1+1/9+10/2187\). Seven such factors give less than 2.16. The sharper bound \(a_i<2.10 A\) at the checked uses follows as well. It is immediate for at most six factors, and at depth seven if any index is at least 6 it follows by bounding the other six at 4 and this one at 6. The only remaining case has \(D=7,\ N=200\) and all seven indices at most 5. Then every candidate selected sum is at most \(42/200\), giving level at most .605, while the third level is at least \(\min((5-3\cdot.03)/8,1-.06)=.61375\). No improvement is possible. The update numerator \(a_i(3d^2+d+1)\) is below \(4\cdot10^{15}\) even with the universal bound 2.16 and \(3d^3\) is below \(5\cdot10^{10}\). Both fit signed 64 bits.

The new numerator before division is bounded by \(2.16 A\cdot 4Q(z+1)\cdot10^5 N\) with \(Q=10^{13}\), since \(I,P,M\le2\) in unscaled units. For the denominator take
\[
 14A\cdot D!\cdot (N/4)^2
 \left\lceil .120N\right\rceil^{D-2}\cdot
 \left\lceil .120N\right\rceil^2 .
\]
Here the two extra powers are the extra terminal coordinate and the comparison factor \(z\). All these bounds fit signed 128 bits at the stated four grid sizes. For the addition bound per leading pair below, one can replace the old multiplier \(16/9\) by \(2.16\), giving less than \(2.81\cdot10^{18}\). Sum nonnegative rows again with unbounded integers and check the signed footer separately.

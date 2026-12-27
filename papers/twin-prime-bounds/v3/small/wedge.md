# Recovering small last factors at depths four through seven

The moment sums omit the whole range \(t_D<.020\). Here we bound the gains in this range for \(D=4,5,6,7\), with \(t_1\ge.200\). This is a lower sum for part of the *same* integral at each depth. Later gains are separate even when their projections overlap.

## A range with a simple bound on the parent

Use only \(t_1<.25,\ t_2<.18,\ t_3<.125\). For the levels of v2 and the decrease of the coordinates, put
\[
 L=\max((1+t_1)/2,5/8-3t_3/8),\qquad
 U=\max(L,1-3(t_1+t_{D-1})/2).
\]
Then \(L\le H_j\le U\) for \(3\le j<D\). Indeed \(1-2t_2>.64\), so both lower witnesses occur already in \(H_3\). A candidate containing \(t_1\) and at least one other position is bounded by the last term of \(U\). Any available conditional candidate omitting \(t_1\) satisfies \(A+2t_1<T(A)\), which implies \(A<1-4t_1\le t_1\). Its value is at most \(T(t_1)\). The unconditional third candidates all obey the stated envelope. We use just \(A=t_1+t_D\) for the child witness. It is among the allowed choices even at depth four.

## Grouping the middle coordinates

Indices \(i,r\) are the lower indices of the first and last coordinates on denominator \(C=BN\). Middle indices \(a_2,\ldots,a_{D-1}\) are the **upper** indices on denominator \(N\). Write \(k=a_3,\ v=a_{D-1}\), \(S=\sum_{j=2}^{D-1}a_j\), and \(Z=\min(v,N/50)\). Take \(r\ge B k_0,\ r+1\le\min(B(v-1),C/50)\). For \(2\le j<D\) record the maximum \(P\) of the following integers
\[
 \sum_{\ell=2}^{j-1} a_\ell + 2a_j+
 \begin{cases} a_j & j\ \mathrm{odd},\\ Z & j\ \mathrm{even}.\end{cases}
\]
Require \(8(i+1+BP)<\max(4(C+i+1),5C-3Bk)\). This verifies every odd activity inequality using \(L\), since \(L-t_1\) decreases with \(t_1\). It also ensures that the candidate \(A=t_1+t_D\) passes the complementary square tests whenever its lower level exceeds \(U\). The extra \(a_j\) at odd positions covers \(t_D\) as well. Other loop restrictions only omit nonnegative gains.

For fixed \(k,v,S\), group the weights by \(P\). Each tuple contributes the downward-rounded integer
\[
 \left\lfloor\frac{2^{60}g}{p\prod_{j=2}^{D-1}a_j}\right\rfloor ,
\]
where \(p\) is the product of factorials of multiplicities of the middle indices. Repeated integer divisions have the same effect as one downward rounding. The factor \(g\) takes values \(3,2,1\) according to the second coordinate. The density from the middle coordinates is at least this weight divided by \(2^{60}\), including the ordered volume of tied cells. Cumulative sums in \(P\) supply the whole admissible mass at each \(i\).

## The last two coordinates

Use scaled upper parent \(H=\max(4(C+i+1),5C-3B(k-1),8C-12(i+B(v-1)))\), and lower candidate \(V=\min(T_*(i+r),T_*(i+r+2))\), where \(T_*(x)=\min(4(C+x),8C-12x)\). Set \(u=i+B(S-D+2),\ u'=i+1+BS\). For even \(D\) put \(E=H\), and for odd \(D\) put \(E=\max(H,8(u'+3(r+1)))\). Retain \(V>E\). Use upper initial argument \((H-8u)/(8r)-1\), clipped below at 2 for odd depth. The available increment is at least \((V-E)/(8(r+1))\). Apply the ordinary v2 concave increment bound, rounding the initial argument up and increment down on the table mesh. Truncate at 12. If \(d_r\) is the nonnegative lower numerator for the resulting function difference in units of \(10^{-13}\), the integer used before multiplying by the grouped mass is
\[
 \left\lfloor\frac{C}{7(i+1)}
 \sum_r\left\lfloor \frac{10^5 d_r}{(r+1)^2}\right\rfloor\right\rfloor .
\]
The final product is divided by \(2^{60}\), rounded down. The scale is \(10^{-18}\). The denominator factors in the inner sum are positive. In production \(r\ge9\), and the inner total is below \(2\cdot10^{18}/9\) by telescoping the upper bound \(1/(r(r+1))\). Even the check with \(r\ge2\) fits signed 64-bit arithmetic. The grouped weight before scaling is bounded by the program check \(100\cdot 2^{60}\), and the product fits signed 128-bit arithmetic. Before that check, even \(1600^5\) tuples of individual weight at most \(3\cdot2^{60}\) fit signed 128-bit arithmetic. The accumulated positive gains are bounded by the original correction.

The independent code check.cpp instead lists the ordered tuples and verifies the upper parent bound against every admissible subset for positive rows. At \(N=200,B=2,k_0=1\) its four outputs agree exactly with the grouped calculation. At \(N=1600,B=3,k_0=3\) the retained last coordinates satisfy \(.001875\le t_D<.020\). All remaining small-coordinate contributions are discarded.

## Correction to the density bound

The function difference in this section is bounded uniformly on each accepted cell. We can therefore improve the *raw* integer by integrating the reciprocal weights. For the first factor Jensen gives \((i+1)/(i+1/2)\ge C/(C-2)\). For the last factor the integral of the inverse square gains \((r+1)/r>1+50/C\) since \(r<C/50\). The middle factor density is symmetric within each tied run, so the ratio to the endpoint estimate is the same on the ordered part as on the full box. The arithmetic in the program gives \(S+2v\le17N/40\) on the retained tuples. For \(D=4\) this is the third activity test with \(v=k\), and for larger depths it follows from the last loop bound. Thus \(S\le670\) at \(N=1600,k_0=3\). The function \(\log(y/(y-1/2))\) is decreasing and convex. Jensen on the intervals and then over the \(D-2\) indices gives the additional factor \((1340/(1340-D+2))^{D-2}\). Multiplication by
\[
 \frac{4850}{4798}\left(\frac{1340}{1340-D+2}\right)^{D-2}
\]
and flooring once gives the final numerator. The grouped sums only introduced downward rounding, so this uniform correction is valid on their sum as well. The moment estimator on the other range does not receive this correction.

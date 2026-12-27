# A second lower bound within each cell

Use the same \(G_4,G_5,G_6,G_7\) as in [v2, Part I](https://github.com/zeykmz/research-factory-papers/blob/c1c629edccb59cdb436278769708dd84cd66c770/papers/twin-prime-bounds/v2/main.md). Their domains and levels are unchanged here. On cells with distinct ordered indices also use the following bound. We take the larger of this and the v2 estimate **after** integration over the same cell. This permits different changes of measure in the two arguments.

## Coordinates

Let \(j=K+1\) be the depth. Use width \(1/N\), earlier indices \(k_i\) with sum \(s\), and final index \(r\). We take \(t_i=(k_i+x_i)/N\) for \(i\le K\) and \(t_j=w/N,\ r<w<r+1\). Let \(Y=\sum_{i\le K}(k_i+x_i)\). The argument for a level \(D\) in units of \(1/(8N)\) is
\[
 a(D)=\frac{D-8Y}{8w}-1.
\]
For odd \(j\) clip the arguments below at 2 and use the increasing concave function \(\phi=f\). For even \(j\) the arguments are at least 1 by the activity test at the last odd parent. Use \(\phi=-F\), again increasing and concave. If the clipped parent and child arguments are \(p,c\), the target is the nonnegative difference \(\phi(c)-\phi(p)\).

Bound the first \(K\) reciprocal weights from below by their minima. The remaining probability law is uniform in the \(x_i\) and, independently, uniform in \(q=1/w\) on \([1/(r+1),1/r]\). This is exact for the last coordinate because of the inverse square density. Writing \(g=g(t_1,t_2)\), a lower bound \(D_*\ge0\) on the mean difference contributes at least
\[
 \frac{NgD_*}{7r(r+1)\prod_{i\le K}(k_i+1)}.
\]
For ties use the original pointwise bound with the factorial for each tied run.

## Parent mean

Let \(H\) bound the parent level above, and \(P\) bound the sum of that level at \(x\) and at \(1-x\) in the earlier coordinates. Both precede clipping. As in [v2, Part III](https://github.com/zeykmz/research-factory-papers/blob/c1c629edccb59cdb436278769708dd84cd66c770/papers/twin-prime-bounds/v2/levels/deeper.md), each potentially eligible candidate gives a concave expression before imposing its tests. If the same candidate is taken at both points use twice its midpoint value. For distinct candidates use the sum of their upper bounds. Take the maximum over both cases. The earlier sum of coordinates and its reflected value add to \(2s+K\).

At fixed \(w\), the mean of the two parent arguments before clipping is at most
\[
 \frac{P-16s-8K}{16w}-1.
\]
For odd \(j\), if one argument clips, use \((H-8s)/(16w)+1/2\) for this case. If both clip use 2. Thus put
\[
 U(w)=
 \begin{cases}
 P-16s-8K& j\ \mathrm{even},\\
 \max(P-16s-8K,H-8s+24w,48w)&j\ \mathrm{odd}.
 \end{cases}
\]
The upper envelope \(U(w)/(16w)-1\) is convex in \(q\), being the maximum of affine functions. Integration of its chord and Jensen's inequality give
\[
 \mathbb E\phi(p)\le \phi(\mathbb E p)\le
 \phi\left(\frac{(r+1)U(r)+rU(r+1)}{32r(r+1)}-1\right).
\]

## Child mean

For each new mask passing all complementary square tests throughout the box, let \(b,e\) be the values of its level at the all-low and all-high corners. The level is the minimum of two affine functions of the selected sum. A subset of these masks may be used. Put
\[
 m=\max\min(b,e),\qquad R=\max(b+e).
\]
For the mask attaining \(R\), take the secant of its level as a function of the selected sum. The maximum of this secant and the constant \(m\) is a lower level for the child. Use this level to form an argument \(z\), clipped from below at 1 or 2 according to parity. Then \(z\le c\). The floor at 1 is valid since the actual even child is active.

For the secant alone the unclipped argument is affine in each earlier coordinate and in \(1/w\) separately. Hence its expectation is exactly its value at \(x_i=1/2\) and
\[
 \widehat w=\frac{2r(r+1)}{2r+1}=r+\frac12-\frac1{2(2r+1)}.
\]
At the ordinary midpoint the secant equals \(R/2\). Its slope with respect to \(w\) is at most 4, because the last factor belongs to the selected mask. Moving to \(\widehat w\) therefore loses at most \(2/(2r+1)\) in level units. We conclude
\[
 \mathbb E z \ge \frac{(R-16s-8K)(2r+1)-4}{32r(r+1)}-1 .
\]
Let \(L_0\) be the argument floor and \(V=\min(5N,m+12j)\). Every retained secant is bounded above by \(V\), since each slope is between \(-12\) and 4 and at most \(j\) coordinates move one unit. This gives the range
\[
 \max\left(L_0,\frac{m-8(s+K)}{8(r+1)}-1\right)
 \le z\le
 \max\left(L_0,\frac{V-8s}{8r}-1\right).
\]
When a numerator is nonpositive the floor suffices. Round the lower endpoint down, the upper endpoint up and the mean lower estimate down on the \(1/200000\) mesh. Raise the last estimate to at least the rounded lower endpoint. Evaluate the chord of \(\phi\) on the rounded interval at this mean lower estimate. It bounds \(\mathbb E\phi(z)\) below by concavity and monotonicity. Skip the new method when the upper endpoint exceeds 12. Round the parent mean bound up and use the difference of the two estimates. Subtract 4001 units at scale \(10^{13}\) for two table errors and division. Take the positive part.

## Implementation and checks

The program moments.cpp uses only new masks eligible at the upper corner. Their margin \(T(A)-A-M\) cannot decrease when a coordinate decreases, so they are eligible everywhere. It is safe to skip further masks. The fourth step uses just the five subsets of earlier positions specified in v1. The older reflected bound uses the clipped pair envelope where needed. The new mean argument starts again from the unclipped envelope. The code omits a cell if neither reflected increment is positive. Such a choice merely discards possible gain.

For the compiled limits, \(N\le6400\) and every index plus one is at most 1600. The product with multiplicities through the fourth coordinate is at most \(7\cdot24\cdot1600^4\), below \(2^{63}\). Longer denominator products including the extra comparison factor are at most \(14\cdot7!\cdot1600^9<2^{127}\). Each compared numerator before division is below \(10^5\cdot6400\cdot7\cdot4\cdot10^{13}\cdot1600\) in signed 128-bit arithmetic. Intermediate mean products use signed 64-bit arithmetic or wider. The positive sums are bounded by the original triple correction. Index arrays of length 820 suffice since \(r<N/8\).

The independent program coarse.cpp builds subsets explicitly, tests ordered lists directly and calculates means as fractions. At \(N=200\) it duplicates all four numerators. For the negative function \(-F\), integer division of a negative chord numerator must round down. The cross-check subtracts the denominator minus one before division in that case. An earlier diagnostic used truncation toward zero and differed by 15056 units at depth four and one unit at depth six. The main code uses an integer endpoint plus a chord increment with a one-unit allowance. It was unchanged by the correction to the diagnostic.

# Independent check of the aligned lower sum

The calculation concerns the same difference of sieve ordinates on the same retained cells as v10, Part VIII (the reflected moment grids). It changes no analytic level. Let \(D=4,5,6,7\), \(K=D-1\), \(s=\sum_{i\le K} k_i\), \(z=k_D\), \(x_i=Nt_i-k_i\), \(w=Nt_D\) and \(Y=s+\sum_{i\le K}x_i\). Use scaled levels \(8NH_i\). The argument for scaled level \(B\) is
\[
        A(B)=\frac{B-8Y}{8w}-1 .
\]
The gain integrand, before the reciprocal weights, is \(\Delta=\phi(c)-\phi(p)\). At even depth \(\phi=-F\) and both arguments exceed 1 by activity at the previous odd depth. At odd depth \(\phi=f\) and both arguments are raised to at least 2, giving the original ordinates even for inactive lower terms. Always \(c\ge p\) because the child retains the inherited level.

The all-high activity tests at depth three, and also depth five for \(D=6,7\), must hold as in v10. They suffice since the witnessing margin is coordinatewise nonincreasing and eligibility persists when decreasing a coordinate. A terminal candidate uses the newest position and each required complementary test at the high corner. Lowering the selected sum by one unit costs at most four in the level and saves eight in the test, and lowering any complementary position weakens the test. Thus one retained candidate supplies a lower level on the full ordered cell. No gain at an inactive odd terminal is needed. A branch that continues past an odd index requires actual activity there.

## A raw argument at every node

Write \(b=1\) at even depth and \(b=2\) at odd depth. Extend \(\phi\) to a function \(\psi\) by the affine line of slope 2 to the left of \(b\), and by a constant to the right of 12. This is concave and nondecreasing. Indeed the right derivatives at \(b\) are 2 and 1 respectively. The delay equations give \(sF''=f'(s-1)-2F'\ge0\) above 3 and \(sf''=F'(s-1)-2f'\le0\) above 2 on smooth pieces. The join of \(F\) at 3 preserves its first derivative.

Fix a single admissible terminal mask throughout a distinct-index cell. Its scaled level is \(T(u)=\min(4(N+u),8N-12u)\), where \(u\) is the selected sum including \(w\). Then
\[
 \Delta\ge \psi(c)-\psi(p)\ge \psi(A(T(u)))-\psi(p).
\]
The first inequality holds because \(c\ge p\ge b\) and flattening both ordinates above 12 can only decrease their difference. The second follows from the inherited maximum and monotonicity. Hence the lower nodes take the raw argument, even below \(b\). Raising each raw node to \(b\) would lose concavity at the join. For example, the values of \(f\) at \(2-\epsilon,2,2+\epsilon\) with the ordinary zero extension violate the midpoint concavity inequality. The parent uses its actual clipping and the v3 upper mean argument. Jensen gives an upper ordinate there.

## Two changes of variables

After replacing the first \(K\) reciprocal weights by their minima, use independent uniform \(x_i\in[0,1]\) and \(q=1/w\in[1/(z+1),1/z]\). At fixed \(x\), the raw argument is the minimum of two affine functions of \(q\), since \(u=u_0+w\). Composing with \(\psi\) preserves concavity. The chord bounds its \(q\)-mean below by the mean of the two values for \(w=z,z+1\).

At either endpoint, write \(a(x)=A(T(u))\) and \(g(x)=\psi(a(x))\). Each coordinate increment of \(a\) is nonpositive since every positive slope of \(T\) is at most 4 and the linear subtraction has slope 8. Its increment for a fixed step decreases weakly when other coordinates increase, by concavity of \(T\) in the selected sum. More explicitly, for \(x\le y\) and one step in coordinate \(i\), let \(d_x,d_y\) be the respective changes in \(a\). Then \(a(x)\ge a(y)\) and \(0\ge d_x\ge d_y\), so
\[
 \psi(a(x)+d_x)-\psi(a(x))
 \ge\psi(a(y)+d_x)-\psi(a(y))
 \ge\psi(a(y)+d_y)-\psi(a(y)).
\]
The first inequality uses concavity for a negative step, the second monotonicity. Telescoping the coordinate steps gives
\[
 g(x)+g(y)\ge g(x\wedge y)+g(x\vee y).
\]
This remains valid across all kinks.

For a direct proof of the rearrangement, use the full product midpoint grid of any order. Treat each sample as a row and replace incomparable rows by their coordinatewise minimum and maximum. The sum of \(g\) does not increase, each column multiset is preserved, and the sum of squared row sums strictly increases. Indeed if the sums of the positive and negative coordinate differences in absolute value are \(a_+,a_->0\), this increase is \(2a_+a_-\). Finitely many arrangements are possible, so the procedure ends on a chain. All columns now have the same sorted multiset and the rows lie on the diagonal. Passing to the limit by continuity gives
\[
        {\mathbb E}g(x)\ge\int_0^1 g(y,\ldots,y)\,dy.
\]
The diagonal function is concave, hence the trapezoidal lower sum uses weights \(1,2,1\) divided by 4 at \(0,1/2,1\). Combining with the two reciprocal endpoints gives six nodes of total weight 8. Selecting a mask by any score before this evaluation is valid. Switching to unrelated masks at individual nodes need not preserve the lower bound.

## Recovering part of the density

Take the reciprocal minima as a common baseline and write \(I\ge0\) for the pointwise first lower increment from the reflected rule. On an ordered cell, let \(R_m=\prod_{i\le m}(k_i+1)/(k_i+x_i)\) where \(m\) includes only whole runs of tied indices. This product is invariant under permutations in each tied run. The ordered average equals the cube average since each order has the same volume and integral. Jensen for the log-convex product, followed by the product expansion and Cauchy–Schwarz, gives
\[
 \mathbb E R_m\ge\prod_{i\le m}\left(1+\frac1{2k_i+1}\right)
 \ge 1+\frac{m^2}{2\sum_{i\le m}k_i+m}.
\]
Tied-run factorials still enter the absolute cell volume.

If \(z<k_K\), the final factor \(U=(z+1)^2/w^2\) is independent of the earlier offsets under uniform volume and has mean \(1+1/z\). Let \(P\) be the reflected lower mean for \(\Delta\) under uniform volume, using \(P=I\) for tied earlier positions. Let \(M\) be the better of the two reciprocal-coordinate lower means, taken as zero for ties. Both are nonnegative. In baseline units the full weighted mean is at least
\[
 \max\left(P+I/z,(1+1/z)M\right)
 + I(1+1/z)\frac{K^2}{2s+K}.
\]
Indeed \(\mathbb E(U\Delta)\ge P+I\mathbb E(U-1)\) and also \(\mathbb E(U\Delta)\ge(1+1/z)M\). The remaining density is \((R_K-1)U\ge0\), and its contribution uses only the pointwise bound \(I\). No independence of \(\Delta\) from the density is required.

If \(z=k_K\), keep one copy of each reciprocal including the last and bound the extra terminal reciprocal by its minimum. Then \(R_D\) is symmetric on each run. The resulting bound is
\[
 I\left(1+\frac{D^2}{2(s+z)+D}\right).
\]
There is no independent terminal factor in this formula. Neither a reflected mean nor a product of independent uniforms can be assumed on the ordered part of a tied cell.

## Integer comparison and exclusions

In aligned.cpp, at \(x_i=y/2,\ w=z+e\), the doubled cusp distance is \(2(d-e)-(n-1)y\) where \(d=N/4-u_{\mathrm{low}}\) and \(n\) includes the terminal position. Thus the numerator before division by \(16w\) is
\[
   10N-\max(4h,-12h)-16s-8Ky,\qquad h=2(d-e)-(n-1)y .
\]
The subtraction of 1 comes after division. Negative arguments and the signed weighted sum use downward integer division. The slope 2 extension is exact on the discrete argument mesh since \(200000\mid 2\cdot10^{13}\). A weighted average of node errors bounded by 2000 has error at most 2000. Taking a further 2000 for the parent and one for division is sufficient.

The two mean bounds are compared after converting to the common density. In the notation of the code the common multiplier is \(2z\), so \(2zP=z\,\mathrm{pair}\), \(2zI/z=2I\) and \(2z(1+1/z)M=2(z+1)M\). This yields the expression for the revised numerator. The output is the difference of two downward-rounded whole-cell estimates. These differences may replace old entries at their exact previously credited rounded values. They do not assert a lower bound on an independently defined integral of pointwise differences.

Use only \(k_3<.120N\) and exclude at least every leading pair block hit by a selected v6 cube. All production grids refine the pair blocks of width \(1/200\). Thus in a retained pair block the v10 old sum equals the complete retained v7 moment sum less the v9 strip and has no selected-cube withdrawal. Multiply by the unchanged nonnegative pair weight \(7G\) before the final downward rounding. The additional v4 fifth estimates require old fifth inactivity, where the ordinary fifth integrand vanishes and the ordinary deeper expansion is absent. The short terminal terms at the same depth have \(t_D<.020\), while the ordinary cells have \(t_D\ge.020\). Earlier inactive third replacements are disjoint by the third activity condition. The argument credits stronger lower enclosures of the original moments only.

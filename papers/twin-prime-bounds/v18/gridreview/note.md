# Review of the reflected integral and the exclusions

I found no invalid deduction in the two production rules. A positive-volume part of an actual production cell does defeat a tempting stronger interpretation. The argument below relies on the previous signed localization theorem and the validity of its inherited levels.

## A production case where the conditional surplus is zero

At depth four take \(N=4800\) and indices \((785,442,406,353)\). The second exponent is below .100, so no selected v6 cube intersects it. The coefficient \(G=77814/100000\) is positive. Use grid coordinates and let \(T(x)=\min(4(N+x),8N-12x)\). The first three offsets are \(x_1,x_2,x_3\), the last coordinate is \(w\in[353,354]\).

The selection \(\{1,3\}\) is admissible and dominates the other parent choices on the whole cell. Its level lies between 23964 and 23972, and its sum at opposite points is 47936. Third activity holds throughout. The admissible child \(\{2,3,4\}\) has endpoint levels 23988 and 23952, summing to 47940. Every other new mask gives at most 23760. The pointwise lower increment is therefore zero while the opposite-pair level increment is at least four. At mesh 200000, the rounded start and increment indices are 572522 and 282. Both arguments lie below three, so \(F(s)=2/s\) gives the directed lower ordinate sum 3439619265 after the 4000 allowance. The reserved amount is \(p=1215902977632\).

Now restrict \(0<x_1<.02\), \(.98<x_2,x_3<1\). The parent is at least \(T(1191.98)=23967.92\). For **every** terminal value the best new mask is at most \(T(1202.96)=23964.48\), so the child retains the parent. Consequently the conditional surplus \(z(x)\) is zero on this open box. The inequality \(z(x)\ge p\) fails. The code uses the paired bound only.

## Why the implemented split survives

Let \(I\) be the scaled pointwise lower value, \(W=10^{13}\Delta-I\), \(r\) the last index and \(U(w)=(r+1)^2/w^2\). On distinct indices, reflection preserves the full box. Every terminal mask used for the paired lower level passes at the upper corner, hence throughout. The parent's opposite-point upper bound accounts both for distinct maximizing masks and for one common winner by concavity. At odd depth it also takes the maximum over zero, one and two clips. These give a lower bound \(d_0\) for \(W+W'\) for each pair. The rounded lower differences used for \(d_0\) remain valid after the concave increment comparison.

For \(z(x)=2r\int UW\,dw\), reflection in \(w\) gives
\[
 z(x)+z(1-x)\ge 2r d_0\int\min(U,U')\,dw
 =2r d_0(1+1/(2r+1))\ge2p.
\]
Reserve \(2p z(x)/(z(x)+z(1-x))\), or zero when \(p=0\). This leaves a nonnegative function bounded by the old cap and with mean at least \(\max(m,p)-p\), where \(m\) is the old surplus lower bound. The reserved part gives at least \(p(\mathbb E\min(R,R')-1)\) for the earlier product excess \(R-1\). Both the linear two-branch proof and the nonlinear calculation respect this mass budget.

Scaling a remainder down to the claimed mass preserves its cap. Jensen then applies with that remainder as density. In logarithmic coordinates the lost translated orthant has a minus sign, requiring an upper logarithmic wall and the original unreduced penalty. Both programs implement those directions. In the product bound the layer identity for the symmetric unimodal convolution gives \((\mathbb E|Z|)^2\le 3\mathbb E Z^2/4\) by Cauchy–Schwarz. The upward square root and downward curvature correction enlarge the exponent loss. Ties disable the reflected calculation. For a terminal tie, replacing the ordinate gain first by \(I\) allows the symmetric single powers and the factor at the run minimum to be integrated with the full multiplicity factorial. The tilted minimum has mean at most \(1/(g+1)\) for a run of length \(g\).

## Historical and geometric checks

The test compiled the two production exclusion routines, ran one production prefix and reconstructed the forbidden sets independently by subdividing each v6 interval at denominator \(\operatorname{lcm}(800,N)\). All ordered triples coincide. The six mesh sizes 4800, 2000, 1000, 800, 1600, 600 respectively exclude 737280, 57674, 8620, 3490, 27552, 2172 distinct triples. The ordinary and short runs share the same set at 800. At 600 there are 11558 projected incidences before merging.

The v6 edge data reproduce the recorded v13 withdrawals, including the unused excess \(6905292246559/300000\). The ordinary full columns trace from v10 plus v12 to the old column of v14, then through v15 to v18. The v13 removed amounts enter only the eligible v12 change. In the short calculation both columns already exclude all selected intersections. The short domain has terminal exponent below .020 and first exponent below .200, separating it from the ordinary and later side tables at the same depth. The v16 eighth replacement preserves the earlier levels, and v17 changed the product side. No earlier withdrawal is released.

The two sets of 3433 production rows agree bytewise. The previous and revised joint numerators at denominator 100000 are 133238150553062137016 and 134819473669093005590. Their floor difference is 15813231160309 in units of \(10^{-18}\). Taking the full ordinary change on the extended route would overpay by 75478340346. The separate route replaces only the ordinary full floor, decreasing it by 15039786861876. These figures apply to different ledgers.

Run verify.py with --v18 pointing to the v18 directory when outside the release. It uses Python 3.11 and GCC with C++17. It checks the saved tables, old file digests against their version manifests, one live production prefix and all geometrical exclusions. It omits full sieve grid regeneration.

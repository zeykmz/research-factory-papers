# Comparing the whole product estimates before rounding

The ledger uses the mixed calculation of version 13 and the terminal estimates of versions 16 and 17. We apply a change to the stopping rule at the first extracted prime, followed by a comparison on each full labelled product section. The second comparison uses the actual saving on that section. Replacing it by the same lower increment for all possible earlier winners loses information.

## Which estimates refer to the same prime

Let \(W\) be the product of four or five primes on a fixed labelled section. The target on the switched side is the primality of \(W-2\). For the present calculation use the **original** deficit weight. The additional excess allowed for the separate negative triple coefficient of version 11 is unchanged. Normalize by the common gross price \(K_*=3.231367129212\) of version 13. All credits below are lower estimates of savings against this price in units of \(10^{-12}\), before the section multiplier. The common cap, reference, and negligible boundary costs are those of [version 13](https://github.com/zeykmz/research-factory-papers/blob/23d76b4f77780d197f03049835b8c9492e25dbf6/papers/twin-prime-bounds/v13/switch/note.md).

Write \(t\) for the exponent of the least prime extracted from \(W-2\). For \(t<.200\) use the same hundredth bands \(I\), each split into thousandth intervals indexed by \(z\). Write \(Q_I\) for the old residual charge before the improvements on this band, \(b_I\) for the full lower credit obtained through pair and later estimates and \(a_z\) for the least upper charge for stopping at the first term. The first-term charge at constant level \(J\) is the integral over that interval of
\[
 \big[f((5/8)/t-1)-f(J/t-1)\big]\frac{dt}{t^2}.
\]
It is evaluated by the endpoint formula for \(F\), with the same directed rounding as the original constant-level array. Keep all original candidates. For \(40\le z<200\), allow also \(J\in\{.604,.609,.614,.619\}\) passing the cover test of the previous part. These are above \(3t\) on every included interval. Use the greatest successful level as one more candidate and minimize the directed integer charge with the earlier one. This defines \(a'_z\le a_z\). In particular **.599 is omitted from the mixed calculation**. It is used only by the separate first-extraction calculation.

The resulting regional credit is
\[
 P'=\sum_I\max\{b_I,\lfloor Q_I\rfloor_{12}-\sum_{z\in I}a'_z\}\ge P ,
\]
where \(P\) uses \(a_z\) instead. The notation \(\lfloor Q_I\rfloor_{12}\) means the lower integer in the common price units. A first stop replaces the full pair continuation under its band. Only one member of the maximum enters the price. The new candidate has a fixed numerical level for the entire interval and section, even though the assignment that supplies it may depend on the tail.

## Terminal comparison

Let \(B\) be the old terminal subtraction for composite shifts with least exponent from .200 through \(5/24\). These shifts are disjoint from the first-extraction range just changed. Let \(T\) be the separate uniform terminal lower estimate of version 17, \(C\) the nonnegative direct credit, and \(L\) the largest integrated chord credit. A direct bound and a chord are alternatives to the **whole** regional estimate. From the [terminal argument](https://github.com/zeykmz/research-factory-papers/blob/0f3c9e8a1479d0b1fab80e63c7eb14ffb0d6b8b6/papers/twin-prime-bounds/v17/prices/robust.md), let \(G\) be the uniform improvement available to the regional and direct comparisons. For the chord let \(G_*\) be its lower improvement after raising the left level to cover the maximum along the chord, so \(0\le G_*\le G\). Only an integrated credit is claimed for \(L\). In particular using \(L+G\) in general would be unjustified.

The old separate integers were
\[
 q=\max(P+B,C,L),\qquad e=\max\{G_*,G-(L-\max(T,C))_+\}.
\]
The same proof on the revised regions gives a valid new lower credit
\[
 q_{\mathrm{joint}}=\max\{\max(P'+B,T,C)+G,\ L+G_*\}.
\]
If \(L\le\max(T,C)\), the chord term is dominated even when one substitutes \(G\) for \(G_*\) there. This is the only shortcut needed. When \(C=0\) the zero option can simply be deleted since \(P'+B\ge0\).

Put \(q'=\max(P'+B,C,L)\). We have \(q_{\mathrm{joint}}\ge q'+e\). If the regional or direct term wins \(q'\), this follows from \(e\le G\). Otherwise \(q'=L\), and
\[
 L+G-(L-\max(T,C))_+\le \max(T,C)+G.
\]
In the latter case both alternatives for \(L+e\) are covered. Thus this argument does not assume that the updated first stop is the winner. In particular the gain \(P'-P\) alone cannot be added unconditionally to the old optimum.

## Section floor

For \(r\) labels of lower thousandth indices \(k_i\), let \(j=1000-\sum_i k_i\) and let \(m_l\) be the multiplicities of the indices. Let \(\Delta\) be the integer deficit in units of \(10^{-5}\). Write \(V_j\) for the entries of \((1,4,1)\) at length four or \((1,11,11,1)\) at length five. The multiplier used here is
\[
 A=\frac{10^9\Delta V_j r^r}{10^5(r-1)!\prod_i(rk_i+j)\prod_l m_l!}.
\]
This is the centroid lower estimate for the reciprocal density, including section volume and conversion to \(10^{-18}\) units. The varying excess in a chord or split slot already includes the price reduction for nonuniform density in version 13. It must not be scaled up again. All competing bounds are valid on the whole labelled section, including ties of bin indices. The factorial division is made after taking the estimate. No choice is made after inspecting individual primes.

Restore \(\lfloor Aq\rfloor+\lfloor Ae\rfloor\) and subtract \(\lfloor Aq_{\mathrm{joint}}\rfloor\). The net decrease is the sum of three nonnegative integers on each section,
\[
\begin{aligned}
 &\lfloor Aq'\rfloor-\lfloor Aq\rfloor,\\
 &\lfloor A q_{\mathrm{joint}}\rfloor-\lfloor A(q'+e)\rfloor,\\
 &\lfloor A(q'+e)\rfloor-\lfloor Aq'\rfloor-\lfloor Ae\rfloor .
\end{aligned}
\]
The last is at most one. All rounding is within a single section. The joint price is bounded by the gross cap, checked before multiplication. Even the crude bound \(10^9\cdot400000\cdot11\cdot3125\cdot4\cdot10^{12}<10^{32}\) fits signed 128-bit arithmetic. The inherited terminal and regional kernels have their original size estimates. All buckets sum nonnegative integers and the reverse calculation uses wide accumulators.

| Length | Sections | Old regional maximum | Old terminal increment | New joint credit |
|---:|---:|---:|---:|---:|
| 4 | 1567829 | 330061483622115 | 27150890103836 | 357493283415230 |
| 5 | 7083081 | 21503580428289 | 628957205967 | 22176451035432 |

The three changes total 55594842243, 269224933042 and 3315170 units respectively. The entire decrease from the product side is **324823090455**. The shorter first-extraction calculation replaces a different baseline and supplies no additional deduction to this result.

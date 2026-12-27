# Audit of the inherited substitutions

This audit concerns compatibility of the extended upper estimate. The units below are \(10^{-18}\) times the normalization \(2C_2 X/\log^2 X\). The count could be finite. The continuing analytic assumptions include the signed distribution and limiting sieve statements of the compact v14 proof. The checks here do not verify an external theorem or certify priority.

## Findings

The v9 through v15 endpoints are reproduced from their constituent rows. A second calculation evaluates the retained supports directly. It is smaller than the v15 ledger by \(5986377/2000000\) units after retaining the entire old excess withdrawal. There is no need to spend that allowance.

A real failure would result from retaining both triple arrays. Take four distinct factors in small neighborhoods of \((.1201,.1202,.1203,.6394)\) on the limiting section. In units \(1/100000\) their old quadratic value is \(72508\), and the v9 and v11 triple sums are \(46254\) and \(64656\). Their individual additional payments are both zero. Using both deductions with those payments would give **−38402** on a set of positive measure. The v11 account restores the entire old net amount \(31346427829518\) and takes just \(37914582991876\) instead. This passes the test.

## Three distinct appearances of triples

1. On sifted integers the constant, single and pair terms \(R\) are expanded by the least prime below \(a=.120\). The resulting signed third term is negative with coefficient \(G=(w(t)+w(u)-1)_+\), and \(v<a\). The delay correction in \(B\) reverses the comparison functions, so it remains part of \(B\) even when its auxiliary variables exceed \(a\). Its varying support requires \(t+u+3v<.625\) with all three at least .120. Hence \(t,u<.145\), where the old and new weights agree.
2. The optional negative term \(P\) concerns triples on the original survivors with every exponent in \([.120,.140)\). Ordering counts each three-element set of positions once. Its cofactor cutoff is \(a\). The pointwise excess payment after the original deficit is \((P-\max(R,0))_+\). This formula includes **all** triples on the input before taking a positive part. It does not rely on disjoint slices for different triples on the same product.
3. The product-side expansion of the deficit counts the prime indicator of the product shifted by minus two. Its unit-weight third term is a different sum, with first cutoff .200 and the original third range extending through .125. Deleting the principal-side strip from that sum would have no justification. All product bounds are multiplied by their nonnegative exterior weights. When an exterior weight exceeds one it can be restored outside the estimate after taking a profile with unit coefficient.

### Independent triple checks

The script profiles.py enumerates sorted profiles of lengths three through eight and tests positive-volume intersection with the exact section. Starting at integer \(R_D=D=100000\), appending position \(j\) adds \(-W_j+\sum_{i<j}(W_i+W_j-D)_+\). Appending a small position also adds every triple ending there. The end test for the last label is exactly \(\sum \ell_i<1000<\sum(\ell_i+b_i)\). A profile at either extreme has zero slice volume. At fixed bins, the bounded reciprocal density and limiting product localization dispose of the shrinking strips. Missing labels or fewer than three small positions cannot give a triple payment.

The old weights have 323044 positive-volume ordered profiles over lengths three through eight. Negative values occur in 29560 four-label and 45796 five-label profiles. The sorted-offset counts on the fine grid are 1567829 and 7083081. The largest old deficit in the original integer scale is 150000. Its presence is why normalization of an exterior coefficient matters.

In the v11 triple calculation, 3918989 fine positive-volume profiles have at least three small positions. For widths \(b_i\) and \(h=1000-\sum\ell_i\), form the coefficients of \(\prod_i(1-z^{b_i})\). Their convolution with the positive part of \(h^{r-1}\) gives the inclusion-exclusion volume numerator, by translation of the simplex. Projection deletes one coordinate and the scale of the reciprocal measure contributes a single factor 1000. Divide by \((r-1)!\) and the repeated-label factorials. For the ratio price let \(L=\max\ell_i\). As \(\prod(1+y_i/\ell_i)\ge 1+h/L\), only one copy of \(L\) in the reciprocal denominator is replaced by \(L+h\). There are 88085 positive fine payments. Every rational mass by length agrees exactly at both versions, including zero lengths. The v9 payment is 3917366231 and the v11 payment is 525458586698. The script also checks the gross sums from the archived bin bounds.

The independent program tetra.py recomputes the v11 gross sum in three dimensions. It uses only the coefficient file before the final comparison. In thousandths write the ordered coordinates as \(120+x_i\), with \(x_i=k_i+y_i, 0\le y_i\le1\), and let \(S=\sum x_i\). For the pair omitting \(i\) the score \(V=2000(J-\sigma-2a)\) is the minimum of \(40-S-x_i\) and \(80-5S+3x_i\). The pair sums \(S-x_i\) are increasing, switching arms at 10. Fixing the number on the first arm leaves at most two competitors, the last on the first arm and the first on the other. Split by their linear comparison, then by \(V>0\). Before the last split each ordered cube has volume \(1/\prod m_i!\), checked by summing both sides of the split. At an inactive low corner the entire cube is inactive by monotonicity. Ties between distinct coordinates are null.

The winning pair gives all ordinary prefix square tests, since \(J>\sigma+2a\ge.600\) and those tests are at most .560. The omitted factor has twice its exponent below \(1-J\). The placement therefore works on compact interiors at slightly smaller levels. The first lower-tail square test uses the margin over \(2a\), and both split supports satisfy the remaining tests by the cubic conditions and order. Thus the integrand to be bounded below on each retained polytope is
\[
 \frac{4000\log(1+V/240)}{(480+V)\prod(120+x_i)}.
\]
Each polytope is triangulated by a cone from one vertex over each opposite facet, itself triangulated by a fan. Vertices solve triples of boundary equations in rational arithmetic. On a tetrahedron put \(u=(\max V+\min V)/2\). The oscillation is at most 12 since the two possible slopes have sums of absolute coefficients 4 and 12. In the logarithm expand about \(u\), leaving \((V-u)/(240+u)\) of size at most \(q=1/40\). The constant logarithm uses 14 terms of twice the atanh series at \(u/(480+u)\le1/13\). Expand the four reciprocals about \(480+u\) and \(120.5+k_i\), with relative perturbations at most \(q/2\). After removing those constant reciprocals and the factor 4000 the error through total degree 13 is at most
\[
 \frac{16q^{14}}{1-q}+\frac{2}{29\cdot13^{29}(1-13^{-2})(1-1/80)^4}.
\]
Indeed the absolute log coefficients are bounded by \(q^n\), and convolution with the four reciprocal series adds at most \((1-1/2)^{-4}\) to that coefficient multiplier. The second term covers the constant log approximation. The 210-point rational rule is verified on every monomial of degree at most 13 using the reference tetrahedron means \(6i!j!k!/(i+j+k+3)!\). The rule evaluates only the polynomial and the uniform remainder is charged separately by volume. This avoids multiplying that error by the absolute quadrature weights.

The 2636 tetrahedra produce 468 positive bin enclosures. All 468 lie inside the original intervals. The weighted integral has lower floor 38440041578574 and upper ceiling 38440041578575. Subtracting the independently recomputed excess cost gives exactly the v11 net deduction.

## Principal regions and the withdrawal

The original third test is \(H_3>\sigma_3+2t_3\). It is the common test throughout the v7, v10, v12, v14 and v15 ordinary grids. At depth four the earlier masks are 1, 2, 3, 5 and 6 before appending position four. Later masks use any nonempty earlier subset with the newest position. No upgrade of an earlier integration rule changes those inherited levels.

* At original third inactivity the v7 zero term uses the better flexible pair \(V\). The two incremental rules pay the clipped value at \(V\) first and split at \(u=.150\). The v7 first-tail term pays an upper bound on the entire earlier repeated-placement level. The v8 and v9 fourth terms here start only after a positive replacement. Both include the upper bound on prior placements. Their fourth amounts are alternatives on each leading pair of bins. The larger replaces the smaller, with the new grid winning in 81 blocks. This is a comparison of integrals, with no comparison of unrelated corner means at individual points.
* At original third activity the 3490 selected cubes can stop the original chain. All old ordinary cells meeting those cubes have their entire payment withdrawn. The selected active table replaces the earlier direct estimate, and only unselected fifth additions remain. An additional fifth term requires original fifth inactivity. Its original fifth integrand vanishes pointwise there since the inherited lower ordinate vanishes as well. No original sixth or later branch exists on that part. This remains true on a fifth cell crossing the activity boundary.
* At \(v\ge.120\) an active descendant or a nonzero reference correction requires \(t+u+3v<.625\), hence \(t<.145\). This excludes the first-tail, inactive and later high-first-factor terms. Every selected cube has third index at most 83 on mesh 800, far below 96. The stored v7 totals on each pair equal the v9 discarded strip plus the retained v10 row, for the third charge and all four ordinary depths. Exactly 39 unselected fifth rows are in that strip. The net strip deletion is \(975778442350618529/120000\) before flooring. Deleting the strip cost alone without restoring the deductions would overclaim 660729252771 integer units.
* The v10 moving-face recovery of 10389754885433 concerns only the surviving charge. The v14 replacement is applied to \(49928730965881709-10389754885433\). Taking the v14 cost and keeping a second copy of the face recovery would be invalid.

Write \(A\) for the v10 unit-numerator payment on an ordinary cell, \(P\) for v12, \(V\) for v14 and \(Y\) for v15. All are lower estimates of the same integral and \(A\le P\le V\le Y\). On the four meshes the v6 selected cubes hit respectively 737280, 57674, 8620 and 3490 distinct ordered first triples. The projection computation uses all common-refinement intervals and removes duplicates before pricing. The script reprice.py restricts the archived v7 unit kernel to those projected triples, with no change to its pricing formula. Its totals by leading pair reproduce each v13 unit withdrawal. This is an independent projection and a replay of the inherited kernel.

Let \(x=\lfloor b\rfloor\) and \(y=\lfloor g_0 b\rfloor\) be the unit and legacy floors on an intersecting cell. Older accounts withdrew \(7G y/g_0\) against a credit of \(7Gx\). Thus the excess debit \(7G(y/g_0-x)\) is nonnegative. Recomputing it from the v6 edge file, v13 orig tables and v7 restricted traversal gives \(6905292246559/300000\) units. The historical calculation retains this excess throughout. If the actual unit withdrawal is used directly, the debit is exactly \(7Gx\), so the integer part 23017640 of the excess could also be released. This latter option is separate from the historical replay.

In each leading block the direct disjoint sum at v15 is the full \(Y\) minus the following four amounts on the intersecting cells only.

1. The v13 orig unit column \(A\).
2. The v13 removed increment \(P-A\).
3. The v14 full change less the disjoint change, \(V-P\) on intersections.
4. The v15 full change less the disjoint change, \(Y-V\) on intersections.

Multiply each block by \(7G\). The resulting disjoint amount is \(376703093316816599879/12500\) before the excess debit. This bypasses all intermediate floors and prevents both retaining the v12 conservative block exclusion and crediting the same disjoint cells twice. In the historical reconstruction, each prior joint floor is first restored. The v15 joint fraction is \(133238150553062137016/100000\).

## Full products and terminal regions

The v9 switch uses one of the rival fourth amounts in each of 29 inactive regions. The new choice wins in 13. The old active depths four through seven and the chosen inactive region totals are subtracted once in their own hundredth-pair accounts. Those accounts remain nonnegative and yield a common cap of \(3231367129212/10^{12}\). A competing slot first pays for the entire corresponding regional estimate. A pair stop replaces all estimates under that pair. A first stop replaces the complete collection under that first interval. The disjoint least-prime range starting at .200 survives the early stops below .200. The direct price and the chord are alternatives to the whole regional calculation including its terminal subtraction. The v13 negative control shows that adding rival whole-section credits would overclaim 133277318077192 units. The revised mass affects only the gross cap multiple. Neither the v9 switch nor a separate price for v11's triple excess remains inside that replacement. The latter payment is retained independently.

At a fixed depth the ordinary grid has terminal coordinate at least .020. Earlier short sums use first exponent at least .200 and second below .180. The v15 short sums at five through seven use first exponent below .200 with earlier coordinates at least .020 and final coordinate below .020. They remove selected-cube intersections and use only the second complete price. The v15 side rows use first exponent at least .200 and second at least .180, with terminal below .020 through seven. At eight and later the previously credited numerical sums still require first exponent at least .200. Distinct depths are successive signed differences, each starting at the full preceding level.

For the new eighth rule, split at the seventh prefix before integrating the eighth prime. On the new eligible region use original activity at three, five and seven, first exponent below .200, seventh at least .020 and no selected cube. Stop there after taking the new eighth difference. Keep the old eighth through eleventh integrals only on the complement. All previously credited later numerical rows lie in that complement. The mesh-600 and mesh-800 rectangles overlap on precisely 4320 common leading cells of denominator 2400. All 270 corresponding mesh-600 rows must be deleted before the 480 finer rows are inserted.

## Reproduction and remaining assumptions

Run the scripts in this directory with assertions enabled. They accept an optional path to the v15 archive root or the parent of the sibling version directories.

~~~sh
python3 -B profiles.py
python3 -B tetra.py
python3 -B reprice.py
python3 -B ledger.py
python3 -B guards.py
~~~

Only reprice.py requires a C++17 compiler. No OpenMP flag is used. The eighth rectangular audit in guards.py is optional when the newer tables are absent. The logs accompany the scripts.

The triple integral, both excess payments, signs of profile deficits, section counts and edge projection have independent calculations here. Ordinary cell floors on the overlap were replayed using the v7 kernel. The remaining baseline integrals, third quadrature, old active and inactive kernels, full switch credits, mass moments, ordinary density changes and later tail sums were checked at the level of their stored rows, region rules and replacement logic. This audit did not independently regenerate all those production cells. The Boolean tests in guards.py check the stated enlarged supports. They cannot establish that every production program implements every stated inequality. No conclusion of external review or worldwide priority follows.

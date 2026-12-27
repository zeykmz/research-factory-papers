# Retaining only two further terms

This proof starts from Part II with the same weight and the same crude estimate for the deficit. The correction \(C\) there bounds a continuous integral at the actual level \(H_0\). The two improvements here are estimated on their own grids, independently of the one used to price \(C\).

## Where the savings arise

Write \(\Phi_\pm(d,y)\) for the two ordinates of Part II and \(\sigma_j\) for the sum of the first \(j\) prescribed exponents. On a third prefix \(t>u>v\) with \(v<.120\), retain \(H_0\) as the parent level. Where \(H_0>\sigma_3+2v\), expand the lower bound through the least prime, with the boundary term evaluated at the same level. In the model this uses
\[
 \Phi_-(d,v)=\Phi_-(d,h)-\int_h^v\Phi_+(d-z,z)\frac{dz}{z},
 \qquad d=H_0-\sigma_3.
\]
For the fourth factor \(z\), let \(H_4\) be the maximum of the parent and the eligible levels of the ordinary v3 calculation. The gain at four is
\[
 \Phi_+(H_0-\sigma_4,z)-\Phi_+(H_4-\sigma_4,z).
\]
This difference is nonnegative. For the actual fourth term use \(H_4\), and expand by the same identity with the signs interchanged. Its fifth lower term at exponent \(b<z\) can be raised to the largest eligible \(H_5\) including \(H_4\). The additional gain is
\[
 \Phi_-(H_5-\sigma_5,b)-\Phi_-(H_4-\sigma_5,b).
\]
A zero lower bound can be improved directly. It is never expanded on this branch. Integrate each difference against \(G(t,u)\prod_i dt_i/t_i\) through its respective depth. The identities show why both gains apply even when their projected domains overlap.

For specificity, the new subsets used at depth four or five contain the last exponent and at least one earlier exponent. At four omit the pair of the two smallest exponents and the full set. For a sum \(A\) of the selected subset test the complementary sequence \(c_1,\ldots,c_m\) in decreasing order by
\[
 A+\sum_{i<j}c_i+2c_j<T(A),\qquad 1\le j\le m .
\]
Use the level \(T(A)\) for each successful choice. These are the ordinary prescribed-subset placements of v8 Part IV. The full prefix square tests follow at the inherited level through the third position and at four from third activity. At five with a positive lower ordinate the fifth square test holds at the new level. Tails satisfy the remaining square tests as in v7 Part III. For a terminal argument with no positive lower ordinate take zero. Use the same exhaustion and signed distribution as in v9 Part IV. We do not use the separate active replacements or the inactive deductions of v9.

## Two grids

Restrict every exponent at each of these depths to at least .020 and keep the third below .120. On each grid both the weight bins and these cuts are exact. Apply the reflected-cell lower estimates of v3 Part III and the preceding moment bound, detailed in Part VIII. The saved sums on disjoint leading blocks use weight \(1/7\), so multiply each by \(7G\), aggregate, and round down separately at each depth. The two implementations give identical integer rows.

| Depth | Denominator | Nonzero blocks | Deduction in units of \(10^{-18}\) |
|---:|---:|---:|---:|
| 4 | 1000 | 557 | 12072166929151437 |
| 5 | 800 | 652 | 10219020885423917 |

With just these changes the Part II numerator becomes
\[
 3198723542785995875-12072166929151437
 -10219020885423917=3176432354971420521 .
\]
This estimate does not use a production-grid extrapolation. The rows are integrated lower bounds on the same continuous increments as in the full argument.

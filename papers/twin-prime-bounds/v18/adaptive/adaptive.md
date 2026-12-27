# A label subset chosen after the tail

The switched estimate has more flexibility than the sufficient hypothesis of v14/compact/sieve/note.md, lines 21–41. This note proves a change of quantifiers, exhibits a region of positive measure where it is strict, and gives a simpler extra placement that still uses the earlier quantifiers. All statements retain the same external distribution estimate and the same positive power margins. No numerical saving in the combined counting ledger is asserted here.

## Extension of localization

Retain the hypotheses and conclusion of that theorem, replacing just the product placement condition on line 27 by the following.

> For each point and each required finite tail, including the empty tail, some nonempty proper subset of the product labels and some assignment of the large modulus factors satisfy all three inequalities with margin \(2\delta\). Compute the label sum using the projected last exponent. For the lower sign impose this condition on both supports.

This permits the subset to depend on the tail. It does not introduce an arithmetic weight depending jointly on primes in the inner and outer sums.

**Proof.** Use \(y\) for the sifting cutoff and \(d\) for the residual level. In a free-coordinate grid box take a limit along points in the region with \(y\) tending to its supremum \(y_*\), and with levels tending to \(d_*\). For each strict positive tail admissible at the limiting point, shrink its entries by \(1-\alpha\) for \(0<\alpha<1\). The cube tests are then strict, and eventually the shrunken list is allowed along the sequence. At this fixed length pass to a subsequence on which the subset **and** assignment are constant. The inequalities on the large loads are closed, so they persist in the limit. Let \(\alpha\) tend to zero on another subsequence with these finite choices constant. For the empty tail use just the first subsequence. Each tail admits its own pair of choices. None is used in the original arithmetic weight.

Freeze the weight and cutoff by the upper or lower comparison of the original theorem, before inserting the signed sieve, and use \(d_*\). With the clipped lower cutoff every resulting tail has first exponent strictly below \(y_*\). The same is true of an upper estimate using the infimum cutoff. On a crossing box the only upper support needed has \(d=y=h\), which is contained in that at the limiting point. The prescribed factors need not retain their values at the limit. Their variation within the free-coordinate box is accounted for below.

Fix the split parameter \(\nu\), a branch of the expansion, and a length \(\ell\) of the large tail. By the square inequalities \(\ell\le1/\nu\). Before invoking the signed transfer lemma, subdivide just the tail exponents into disjoint boxes of side at most
\[
 \omega_\ell=\frac{\delta}{100(1+\ell)}.
\]
There are at most \((1+1/\omega_\ell)^\ell\) boxes, a constant at fixed \(\delta,\nu\). Within any nonempty such box choose one tail occurring on the support and use a pair of choices for that tail at the limiting point. Use this same pair on the entire box, regardless of any other available choices. Each large load changes by at most \(j\eta+\ell\omega_\ell\) for \(j\) prescribed entries and free-coordinate mesh \(\eta\). The actual designated exponent at any relevant dyadic scale changes from its projected value by at most \(2(r-1)\eta+O(\log\log X/\log X)\), for \(r\) product labels. Hence the largest change in the three tests is at most
\[
 (7j+4r)\eta+7\ell\omega_\ell+o(1)<\delta
\]
for sufficiently small \(\eta\) and sufficiently large \(X\). This preserves the required transfer margin.

The new intersections impose only half-space cuts on the large modulus coordinates. The product intervals, the original restriction on total input, and the separate small-divisor coefficient remain unchanged. The signed transfer lemma of v14/compact/signed.md, lines 37–56, now applies on each box with one fixed subset. Its further relative subdivision and passage to dyadic scales are unchanged. A zero length requires just one box. Since the new number of boxes depends only on fixed parameters, summing the discrepancies preserves every required logarithmic saving.

Reunite the main terms before using the product mass estimate. The main term in the discrepancy kernel has no reference to how the labels were divided. All the added boxes are disjoint and cover the original list support, with no multiplicity of competing successful choices. Thus the model integral, the summable mass error and the original order of limits are unchanged. This proves the assertion.

## A fixed choice available even without the extension

Use \(1/2<J<5/8\) and put \(L_0=2J-1,\ U_0=(2-2J)/3,\ w_0=(5-8J)/3\). The independent capacities of v14/compact/base/placement.md are
\[
 (a,U,S-a),\qquad
 a=n-\tau,\quad L=L_0+\eta,\quad U=U_0-\eta,\quad S=J-L,\quad w=U-L,
\]
where \(0<\tau\ll\eta\) are small. Here \(\eta\) denotes a capacity loss, separate from the localization mesh. If a prefix fits these capacities with one residual in \([0,w]\), then the other two residuals sum to at least the unused level. They can take every continuation by placing each successive entry in a group with room, using the square tests. Conversion to capacities of sum \(J\) follows from the ordered placement lemma, also proved in saturation.md.

For the first prescribed factor \(t\), take a designated sum \(n>t\). In addition to the older choices one may use levels strictly below
\[
 \min\{1-n,\ (5-3(n-t))/8\}
\]
when \(J>3t\). Indeed put \(t\) in group one. Its residual is less than \(w\) for sufficiently small losses, and \(n<1-J\) leaves the third capacity positive. The same rule uses the sum \(p\) of selected prescribed entries in place of \(t\), provided all other prescribed entries are already assignable to the two remaining independent capacities and all square tests hold. For the pair \(t,u\) with \(t,u<1/4\) a singleton complement fits in group two as \(U_0>1/4\). A bound on a numerical cell can use the low endpoint of \(n\) against the high endpoint of \(p\) for the first-capacity test, and the high endpoint of \(n\) against the low endpoint of \(p\) in the expression for the level. Equality \(n=p\) does not supply the strict first-capacity margin.

## A strict separation on positive measure

Here and in the rest of the example all exponents are displayed in **thousandths**. Use four labels summing to 1000. Require each label to be within 0.1 of the corresponding coordinate of
\[
 (148,\ 250.2,\ 277.2,\ 324.6)
\]
and take \(148.9\le t\le149.1\). The relative interior on the label simplex has positive measure. The weight heights are \(81350,34083,9164,0\) in units of \(10^{-5}\), so the exterior deficit after the pair surcharge is \(9164/100000\). A label of weight zero can still occur in this product.

Use \(J=613,\ b=t,\ d=J-t>2t\), so the lower estimate is active. Set
\[
 L=226.25,\quad U=257.75,\quad w=31.5,\quad
 a=n-.05,\quad S-a=386.8-n.
\]
For a successful independent assignment the conversion to capacities \((a,B,J-a-B)\) with \(L\le B\le U\) gives the three margins at least \(.05,.15,.65\) in the displayed units. For example \(2J-B+.10\le999.85\). After division by 1000 these margins allow any \(0<\delta<10^{-5}\) in the localization hypothesis.

If the tail is empty or all its entries are at most \(w\), choose the first label and put \(t\) in group two. The independent capacity criterion needs only entries larger than \(w\). Otherwise let \(s\) be the first tail entry. The following intervals hold **uniformly** throughout the indicated box. A row with \(s\) alone puts \(t\) in group two. A row with \(t+s\) puts both factors into the indicated group.

| Range of \(s\) | Label | Group | Occupied amount |
|---:|---:|---:|:---|
| 30.80 to 62.10 | 4 | 3 | \(s\) |
| 58.50 to 89.60 | 1 | 3 | \(t+s\) |
| 69.85 to 100.95 | 2 | 1 | \(t+s\) |
| 77.35 to 108.65 | 1 | 2 | \(t+s\) |
| 96.85 to 127.95 | 3 | 1 | \(t+s\) |
| 116.55 to 147.85 | 1 | 1 | \(s\) |
| 144.25 to 175.35 | 4 | 1 | \(t+s\) |

For each row write \(C\) for the independent capacity and \(p\) for 0 or \(t\) according to the last column. The displayed endpoints are the largest \(C-p-w\) and the smallest \(C-p\) over the allowed ranges. Thus the indicated residual lies between 0 and \(w\). The intervals overlap and cover the entire required \(w<s<t\). Every continuation is possible by the square inequalities. This proves admissibility on both supports, with the designation allowed to depend on the tail.

### Obstruction to every fixed choice

Consider any total level \(J'\ge612\), even under the relaxed inequalities (B) of saturation.md at zero margin. Append the completion in that proof with step .01, leaving \(r<.04\) unused. These are finite valid upper tails. The original requirement allows arbitrarily small positive entries and the split cutoff used in the application is also below .01 in these units. Equation (1) of that proof forces the loads on the uncompleted entries to satisfy
\[
 x\le n,\qquad y\le258.71,\qquad z\le388.04-n.
\]
Any subset with at least two labels has \(n\ge398\), already impossible by completing the empty tail.

For any of the first three singletons use the upper tail \((148.8,148.6)\) before completion. Its first cubic test has left side \(446.4<462.9\). For the first singleton group one cannot hold any of the three entries including \(t\). For the next two singletons group three cannot hold any. Each other group holds at most one, since the smallest pair exceeds 297 and every remaining capacity is below 278.

For the last singleton take the upper tail \((66.2,66.1,66.0,65.9,65.8,65.7)\). Its largest cubic test has left side \(461.6<462.9\). Group three has capacity below 64. Group one can hold at most four tail entries, or at most two with \(t\). Group two holds at most three, or one with \(t\). At most five of the six tail entries can be placed along with \(t\). Hence no fixed designation serves even all upper tails. The strict separation persists on the entire positive-measure region.

### Quantifying the local difference

Return to unscaled exponents. On this region compare the single lower term with cutoff \(t\), with no additional extraction on either side. Under the requirement that one designated subset serve all tails, even a choice varying with the point cannot give a total level above .612 through the stated placement tests. In contrast the extended condition gives .613. For \(s\) between \((.612-t)/t\) and \((.613-t)/t\) one has \(3<s<13/4\). The delay equations give
\[
 f'(s)=\frac{2}{s^2}\left(\frac{s}{s-1}-\log(s-1)\right)
 >\frac{128}{1521}>\frac2{25},
\]
using \(s/(s-1)>13/9\) and \(\log(9/4)<1\). The change in \(s\) is greater than \(1/150\). Allow the first three labels to vary independently within \(1/30000\) of their centers, leaving the fourth within \(1/10000\) by the sum constraint. The section density is at least \(4^4\) by the arithmetic-geometric mean inequality, and the four label intervals are disjoint, so there is no multiplicity divisor on this ordered patch. The gain in this local lower integral, including \(dt/t\) from the prescribed prime, \(1/t\) from the ordinate and the deficit, exceeds
\[
 \frac{9164}{10^5}\,256\left(\frac1{15000}\right)^3
 \frac1{5000}\left(\frac{20}3\right)^2
 \frac2{25}\frac1{150}
 =\frac{2291}{69522857666015625000}.
\]
The comparison is against the fixed-subset rule for this single term. The existing global coefficients are unchanged by this comparison.

The certificate is checked by certificate.py using integer endpoints of scale \(10^{-5}\) in unscaled exponents. It recomputes the weights and interval cover and enumerates 2,298 assignments for the 14 fixed subsets after enlarging their capacities and decreasing the prescribed exponent. From the original workspace root use

~~~sh
python3 -B audit18/sieve/certificate.py --weights v14/compact/base/weights.txt
~~~

A strict improvement in a placement criterion alone gives no new global coefficient. A first-term replacement must be compared against all competing charges on the same product section, including the already credited descendants of that term.

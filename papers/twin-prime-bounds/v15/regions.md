# Which parts of the expansion can be extended

Let \(\pi_2(X)\) count primes \(p\le X\) with \(p+2\) prime. Use the normalization
\(\Pi_2(X)=2C_2X/\log^2 X\), where \(C_2=\prod_{p>2}(1-(p-1)^{-2})\) over primes.
The inputs from [v14](https://github.com/zeykmz/research-factory-papers/tree/de1eef4cdaca9a3e0bcffe449882201091321821/papers/twin-prime-bounds/v14/compact) are the signed distribution lemma, split sieve and localization theorem, prescribed-factor placement, the three-factor calculation of \(B,C\), and the two-sided estimate of the deficit mass \(M_*\). We give a single continuation of the three-factor argument. No changes to the weights or to the price of a sifted product are required.

Use exponents to base \(X\). Take \(h=.001,\ b=.020,\ a=.120\), and let \(w\) be the same step function as in the three-factor calculation, extended by one below \(a\). Write \(t=t_1,\ u=t_2,\ v=t_3\), \(G=(w(t)+w(u)-1)_+\), \(\sigma_j=\sum_{i\le j}t_i\), and \(T(s)=\min((1+s)/2,1-3s/2)\).
The three-factor calculation uses the majorant \(R+(-R)_+\), where on survivors of the sift to \(a\)
\[
 R=1-\sum_i w(t_i)+\sum_{i<l}(w(t_i)+w(t_l)-1)_+ .
\]
The part from \((-R)_+\) costs at most \((10/3)M_*\) by the empty-prefix upper estimate at total level approaching .600 and cutoff .300. The new argument affects only the negative third term from \(R\).

## Levels and domains

On \(h\le v<u<t<.250,\ v<a,\ G>0\), take \(H_3\) to be the largest of
\[
 T(t),\quad T(t+u),\quad T(t+u+v),\quad \min((5-3v)/8,1-2u),
\]
also allowing \(T(t+v)\) if \(t+v+2u<T(t+v)\) and \(T(u+v)\) if \(u+v+2t<T(u+v)\).
This is exactly the level used in \(C\). At an odd position \(i\), call the prefix active if
\(H_i>\sigma_i+2t_i\).

Continue only from active third terms. At each depth \(4\le j\le11\) append \(h\le t_j<t_{j-1}\). Require activity at every preceding odd position starting at three. Denote this domain by \(\Omega_j\). The new level \(H_j\) is the maximum of \(H_{j-1}\) and the following candidates.

* Select position \(j\) and a nonempty subset of the earlier positions. At four exclude \(\{3,4\}\) and \(\{1,2,3,4\}\).
* Let \(A\) be the selected sum and \(c_1,\ldots,c_l\) the remaining exponents in their original order. Put \(M=\max_i(\sum_{k<i}c_k+2c_i)\), or zero if the list is empty.
* Include \(T(A)\) if \(A+M<T(A)\).

Let \(\phi_j=-F\) at even positions and \(\phi_j=f\) at odd positions, with \(f(s)=0\) through 2. Define
\[
 I_j=\int_{\Omega_j}
 \left[\phi_j\left(\frac{H_j-\sigma_j}{t_j}\right)
       -\phi_j\left(\frac{H_{j-1}-\sigma_j}{t_j}\right)\right]
 \frac{G}{t_j}\prod_{i=1}^j\frac{dt_i}{t_i}.
\]
We claim that
\[
 \limsup_{X\to\infty}\frac{\pi_2(X)}{\Pi_2(X)}
 \le B+C+10^{-18}+\frac{10}{3}M_*-\sum_{j=4}^{11} I_j.
\]
All earlier terms outside the indicated third region have their original estimates.

## Why every required placement exists

The leading pair satisfies \(2t<T(t)\) and \(t+2u<T(t)\) in the interior of its positive support, by the weight-bin checks. At depth three the remaining square test is exactly third activity. Each even child of an active odd parent satisfies
\(\sigma_{j-1}+2t_j<H_{j-1}\) by order. At an odd child we need that test only for a positive lower ordinate, possibly first obtained at the new level \(H_j\). It then holds by activity. Earlier tests persist since levels never fall. Thus every prefix actually requiring a sieve bound satisfies all ordinary square tests at its chosen level.

For a selected sum the placement criterion permits levels \(J\) just below \(T(A)\) because
\[
 M<T(A)-A\le1-T(A).
\]
Only levels above \(1/2\) can improve \(T(t)\). At depth three the initial selections use the first one, two or three positions, with the later positions covered by ordinary square tests. The two other pairs pass their explicit complementary tests. For the special third candidate use the width argument of the placement lemma when it exceeds \(T(t)\), and use the first selection at equality. In that width argument all entries from \(v\) onward are small enough.

A winning selection at an earlier position remains a witness for its original initial segment when more primes are prescribed. Every subsequent entry is covered by the ordinary square tests. Equivalently, the new complementary test with the old selected sum added is the ordinary square test on the extended list. At residual level \(d=J-\sigma_j\), the upper sieve support satisfies all remaining square tests for \(d\ge y\), where \(y\) is the cutoff. Both supports of the split lower estimate satisfy them for \(d\ge2y\). This follows from each tested cubic inequality and order at the following position, using \(2y\le d\) for the first lower entry. Consequently the witness works for every required tail at each scale. It need not be the same partition of the modulus for different tails.

## Buchstab expansion with signs

For a prescribed descending list of distinct prime divisors of \(p+2\), let \(S_j(y)\) indicate that its cofactor has no prime divisor below \(X^y\), with zero if the list does not divide \(p+2\). After discarding the negligible squares as in the three-factor calculation, the least remaining prime gives
\[
 S_j(t_j)=S_j(h)-\sum_{h\le z<t_j}S_{j+1}(z)
\]
where \(z\) indexes the appended prime. The identity is used inside the sum over prime inputs and prescribed lists. Its sign at position \(j\) is \(\epsilon_j=(-1)^j\), and the coefficient \(G\) remains unchanged. Thus the boundary term retains the parent sign and the child has the opposite sign.

Write \(\Phi_j(d,y)=F(d/y)/y\) at even positions and \(f(d/y)/y\) at odd ones. At each expanded parent freeze \(d=H_j-\sigma_j\) while integrating the next exponent. The delay identities give
\[
 \Phi_j(d,t_j)=\Phi_j(d,h)-\int_h^{t_j}\Phi_{j+1}(d-z,z)\,\frac{dz}{z}.
\]
For an odd parent \(d>2t_j\), so \(d-z>z\) throughout. For an even parent \(d>t_j\), and the lower integrand vanishes for \(d\le3z\). The arithmetic boundary at \(h\) is estimated at the **same** parent level. The displayed model identity is exact. In the earlier ordinary grids we could recombine \([h,b)\) at this level with the same result. No further replacement by a limiting constant at a small cutoff is made. The single \(10^{-18}\) charge already covers the original boundary estimates at \(h\).

The child in the model starts at \(H_j\). Replacing its estimate by the one at \(H_{j+1}\) changes the signed ordinate by
\[
 \epsilon_{j+1}\left[\Phi_{j+1}(H_{j+1}-\sigma_{j+1},z)
                   -\Phi_{j+1}(H_j-\sigma_{j+1},z)\right].
\]
With the reciprocal prime measure this contributes exactly \(-I_{j+1}\). For a new odd child whose lower ordinate is still zero, bound its negative arithmetic term by zero and stop there. If it becomes positive at the new level, the old zero can be improved directly and the new estimate may itself be expanded. At depth eleven stop after applying its lower estimate. This proves the claimed sum by finite substitution on the arithmetic counts, using the model identities to evaluate the result.

## Localization and independent discretizations

All applications above are to integrated sums. Split at the finitely many bin faces, ordering tests, candidate inequalities, winners and activity tests. On each piece the weights are constant and the levels are affine after splitting their two arms. Equal formulas on a piece can use one fixed witness. Work first on compact interiors with positive margins, approaching each winning level from below. Choose the first modulus capacity \(n-2\delta\) as in the placement proof, with \(6\delta\) below the two slack margins there. Freeze the modulus assignment on each arithmetic box at each scale. The lower sign uses both branches of the split sieve. A result for a signed sum is sufficient since each remaining exterior weight is nonnegative and the sign on each branch is fixed before invoking localization.

For clarity about discarded strips, negative arithmetic terms can be bounded above by zero there. Every positive child exposed by this continuation has \(\sigma_j< H_{j-1}\le5/8\) by activity of its odd parent. Its cutoff is at least \(h\). Hence the prefix strip estimate in the localization proof applies also to the positive boundary counts, and the cost of deleting thin strips tends to zero. Equalities of genuinely different affine functions lie on finitely many faces. The continuous integrands are bounded on the retained domains since \(t_i\ge h\). Take \(X\) to infinity at fixed margins and fixed small-prime exponent, then remove that exponent, and finally exhaust the interiors and let the level losses vanish. There is no assertion of a discrepancy bound for each individual list.

Monotonicity of \(f\) and \(-F\) gives \(I_j\ge0\) pointwise in the sense that their integrands are nonnegative. The level used to begin the fifth difference is the full \(H_4\), even when the fourth numerical grid assigned that prefix no credit. The same rule holds at all later depths. The lower sums can therefore use distinct meshes and discard different cells. Every such sum bounds a term in the single continuous inequality proved above.

## Comparison with the extended calculation

The inequality just proved gives a shorter route from the principal integrals. In the extension of the earlier work, retain each previous substitution and each adjustment for possible overlap. The only changes occur as follows.

1. The ordinary grids at positions four through seven keep \(t_j\ge b\). Only the increase in the integral floor on each cell outside the replacement cubes can be credited. As in v14 Part XV, the previous withdrawals and any losses from rounding them remain in place. Prefix levels are unchanged.
2. The new short final grids at positions five through seven take \(t_1<.200,\ t_{j-1}\ge b,\ h\le t_j<b\). Discard every cell meeting a selected cube in positive volume. All earlier indices obey the ordinary cutoff, but the last coordinate is new. The full lower estimate is available once. The old estimates for short final factors in [v5](https://github.com/zeykmz/research-factory-papers/blob/de1eef4cdaca9a3e0bcffe449882201091321821/papers/twin-prime-bounds/v5/tails/tails.md) and their reweightings require \(t_1\ge.200\).
3. The remaining added terms use \(.200\le t_1<.250,\ t_2\ge.180\). At positions four through seven require \(h\le t_j<b\). At eight through eleven permit \(t_j\ge h\). The [old short and later terms](https://github.com/zeykmz/research-factory-papers/blob/de1eef4cdaca9a3e0bcffe449882201091321821/papers/twin-prime-bounds/v8/tails/note.md) require \(t_2<.180\), as do the earlier tenth and eleventh terms retained separately in the extension. Every selected cube has \(t_1<.200\).

The v3 second replacement was removed in [v7](https://github.com/zeykmz/research-factory-papers/blob/de1eef4cdaca9a3e0bcffe449882201091321821/papers/twin-prime-bounds/v7/grid/integration.md). Even its original domain \(t_1<.200,\ t_1+4t_2\ge.980\) would have \(t_2>.195\), where both weights are \(1/2\) and \(G=0\). The other third-term replacements off the selected cubes require that the original third lower term be inactive. This also holds for the resulting fourth-term changes of v8 and v9. Every contributing cell here tests original third activity.

The [extra fifth placement of v4](https://github.com/zeykmz/research-factory-papers/blob/de1eef4cdaca9a3e0bcffe449882201091321821/papers/twin-prime-bounds/v4/fifth/fifth.md) requires original fifth inactivity. On that set the fifth difference vanishes because the inherited lower ordinate also vanishes. Descendants have been excluded there by the fifth activity test. A bound on a fifth cell that straddles the activity face remains valid since its original integrand is identically zero on the inactive part. A fifth replacement changes no fourth estimate.

Within a depth, shared boundary faces have measure zero. Across depths each integral is a difference starting from the full inherited level, even if the preceding difference was given zero numerical credit. The main three-factor charge, the correction on triples above the sifting threshold and all product-side estimates are unchanged.

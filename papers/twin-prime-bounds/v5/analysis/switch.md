# Localization and convolution estimates for the switched count

Let \(W=\prod_{i=1}^r p_i\le X\) be a labelled product of primes, \(4\le r\le7\). Set \(b_i=\log_X p_i\ge1/8\) and put \(h=.001\), \(c=1/5\). We count products for which \(W-2\) is prime. The quantities in this note are normalized by \(\Pi_2(X)=2C_2X/\log^2 X\), where \(C_2=\prod_{p>2}(1-(p-1)^{-2})\). We use the split linear sieve of the distribution supplement, §2, and the convolution estimate of [Pascadi, arXiv:2505.00653v2, Definition 4.3 and Proposition 4.4, pp. 20–21](https://arxiv.org/pdf/2505.00653v2). The letter \(n\) below is an exponent. The first integer variable in the convolution will be called \(U\).

## Fixed product rectangles

First take a fixed rectangle \(B\) in the coordinates \(b_i\), and write
\[
 \mu(B)=\int_{B\cap\{\sum b_i=1\}}
       \frac{db_1\cdots db_{r-1}}{\prod_i b_i}.
\]
All positive-volume rectangles may be subdivided at \(1/4\). On each resulting rectangle of positive volume a fixed coordinate is below \(1/4\), since \(r\ge4\). A coordinate below \(1/3\) with a fixed margin suffices even for the zero-volume boxes used below. Near the section we can obtain one by subdivision, since the smallest coordinate on the section is at most \(1/4\).

The unsifted count on \(B\) equals \((\mu(B)+o(1))X/\log X\). Indeed, for \(m'=\prod_{i<r}p_i\), put \(\xi=\log_X(X/m')\). In the interior of the last interval, away from its endpoints, the prime number theorem gives \((1+o(1))X/(m'\xi\log X)\) choices for the last prime. Below the interval there are none, and above the interval by a fixed distance there is a power saving. In the two transition strips the bound \(O(X/(m'\log X))\) suffices. The measures \(\sum_p p^{-1}\delta_{\log_X p}\) restricted to the compact range converge weakly to \(db/b\) by Mertens' theorem. The transition strips have arbitrarily small limiting measure. This proves the additive estimate including the case \(\mu(B)=0\).

Drop \(W\le X/(\log X)^A\) before any expansion, with fixed \(A>3\), since every integer has at most \(r!\) labelled representations. Then
\[
 0\le1-\sum b_i\le A\log\log X/\log X .
\]
Consequently inequalities valid on the closed section with a fixed positive margin persist at finite height. This also follows by compactness for a fixed closed rectangle. Small prime shifts give no endpoint term on this restricted range.

## The arithmetic discrepancy

Write \(P\) for the product of prescribed distinct prime divisors of \(W-2\) of size at least \(X^h\), \(e\) for an ordered large-prime sieve divisor and \(s\) for the small-prime divisor. Sieve primes in \(e\) are strictly smaller than the last prescribed prime, when present, and at least \(X^\nu\), with \(0<\nu<h\). Those in \(s\) are odd and smaller than \(X^\nu\). All three factors are pairwise coprime, so the conditions are precisely
\[
    q=Pes\mid W-2,\qquad W=UV=2+qk
\]
for an integer \(k\). Here \(U\) is any chosen proper nonempty subproduct of the labelled coordinates and \(V\) its complement. There is no coprimality restriction linking the two convolution coefficients. Prime repetitions can be retained in the product count throughout, then removed at a cost \(O_r(X^{1-1/8})\) in the original count. Squares of primes at least \(X^h\) in the shift cost \(O_h(X^{1-h})\) in any fixed Buchstab expansion of the actual sifted counts.

The required discrepancy for odd \(q\) is
\[
 E_q(W)=1_{W\equiv2\pmod q}-1_{(W,q)=1}/\varphi(q).
\]
The coprime indicator in the model may be removed after the discrepancy estimate. For a fixed \(W\), the absolute extra model weight is
\[
 \ll_{r,\nu}\sum_{p\mid W}\sum_{\substack{q\le X\\p\mid q}}\frac1{\varphi(q)}
 \ll_{r,\nu}\ X^{-1/8}(\log X)^2 ,
\]
since \(\varphi(pk)\ge(p-1)\varphi(k)\) and the number of representations of each modulus is bounded in terms of the fixed cutoffs by unique factorization. This gives \(o(\Pi_2(X))\) after summing over all \(W\).

On each shell \(W\asymp Y\), \(X/(\log X)^A\ll Y\le X\), use relative boxes of ratio \(1+\eta\), \(\eta=(\log X)^{-K}\), for the product primes as well as for the prescribed and large sieve primes. A product box crossing a shell endpoint lies in an interval of length \(O_r(\eta Y)\). Before splitting by moduli, the absolute cost at a fixed \(W\) is
\[
 \ll_{r,\nu}\tau(W-2)+(\log X)^2 .
\]
Cauchy–Schwarz and the second moment of the divisor function thus remove these boxes with arbitrary fixed logarithmic saving by taking \(K\) sufficiently large. Intersect individual prime intervals with their designated fixed coordinate ranges at the outset.

For a box crossing a nontrivial linear boundary in the logarithms of the modulus primes, fix all variables except one with nonzero coefficient. Its reciprocal sum is \(O(\eta+X^{-\nu})\) even over integers. The other large prime reciprocal sums are bounded in terms of \(\nu\), and the small divisor costs \(O(\log X)\). Progression and model counts at fixed \(q\le X^{5/8}\) are \(O_r(X\log X/q)\) by bounded multiplicity. Thus all such boundary boxes cost \(O_{r,\nu}(X(\log X)^2(\eta+X^{-\nu}))\) for each fixed set of cuts. The slack in the total level keeps even the enlarged boxes below \(X^{5/8}\). This argument covers the ordering of sieve primes and a moving final cutoff at a prescribed prime.

Put \(U\sim N, V\sim M\) by dyadic subdivision, so \(MN\asymp Y\). Both product coefficients have absolute value at most \(r!\). After normalization the first coefficient has the required Siegel–Walfisz property uniformly in the interval restrictions. To see this, let \(l\) be the test modulus. For \(l\le(\log N)^D\), fix every selected prime but one and call their product \(B'\), allowing \(B'=1\). Nonunits \(B'\) give zero discrepancy. Otherwise the last prime lies in an interval inside \((N/B',2N/B']\), and \(N/B'\gg X^{1/8}\) whenever the interval contains an admissible prime. Differencing Siegel–Walfisz endpoint bounds in residue \(a(B')^{-1}\bmod l\) gives arbitrary logarithmic saving at scale \(N/B'\). Summing over the fixed primes costs a bounded reciprocal sum. For larger \(l\), the bound \(O_r(N/l+1+N/\varphi(l))\) suffices by choosing \(D\) large. Imposing the extra condition \((U,d')=1\) changes either sum by \(O_r(\tau(d')N X^{-1/8})\) since every excluded integer is divisible by some prime \(p\mid d'\), \(p\ge X^{1/8}\). Roughness follows from the same lower prime bound.

For fixed \(N\), assign the prime positions of a representative modulus in each interior relative box to three groups, with fixed power savings in the scale inequalities below. Keep this assignment on the entire box. A product changes by a factor \(1+O_\nu(\eta)\), so no test depending on the individual group products is imposed after the assignment. Attach \(s\le X^{\sqrt\nu}\) to group three. The remaining restrictions are independent across groups. The sign of the large-prime sieve term is fixed by its depth and the small divisor coefficient depends on \(s\) alone. Collecting by group products gives three bounded sequences by unique factorization. Divide out their fixed bounds and split each group dyadically, using scale \(1/2\) for a singleton 1 in the convention \(Q<q\le2Q\).

With \(Q_i\) these scales, Pascadi's hypotheses are
\[
 Q_1\le NY^{-\epsilon},\quad
 N^2Q_2Q_3^2\le Y^{1-15\epsilon},\quad
 N^2Q_2^5Q_3^2\le Y^{2-40\epsilon}.
\]
The strict margins below allow first \(\sqrt\nu\) and then \(\epsilon\) sufficiently small to absorb all enlargements and the difference between \(X\) and \(Y\). All moduli are odd, as required for residue 2. The conclusion of Proposition 4.4 saves arbitrary fixed powers of \(\log Y\) for the signed discrepancy. Choose this saving last to cover the fixed power of \(\log X\) counting the boxes. Proposition 4.4 has no additional upper cutoff \(N\le X^{1/3+o(1)}\). We use the narrower range of Proposition 5.2 only for the universal empty-prefix estimate below.

After these steps the model factors as the unsifted product count times the independent divisibility model of the distribution supplement, §2, with probability \(1/(p-1)\) at odd primes. A prescribed prefix contributes \(1/\varphi(P)\). In particular on any fixed product rectangle the limiting sieve inequalities for the shift carry the same multiplicative factor \(\mu(B)\). In detail, let the prescribed exponents sum to \(\sigma\), let \(L\) be the total level and let \(y\) be the final sieve cutoff exponent. After normalization the upper and lower comparison integrands are
\[
 \mu(B)\frac{1}{y}\mathcal F\!\left(\frac{L-\sigma}{y}\right)
  \prod_{p\mid P}\frac{dt_p}{t_p},
 \qquad t_p=\log_X p,
\]
with \(\mathcal F=F\) above for \(L-\sigma>y\), and \(\mathcal F=f\) below for \(L-\sigma>2y\). A lower bound of zero suffices otherwise. Indeed the small-prime survival factor is asymptotic to \(2C_2e^{-\gamma}/(\nu\log X)\), and the large-prime comparison factor is \(e^\gamma\nu\mathcal F/y\), with the small-prime truncation error tending to zero after normalization. All model errors here are additive, so no positive lower bound on that mass is needed.

## Available placements

Let \(n=\log_X U\). In exponent notation the limiting tests for the three group capacities \(q_i\) are
\[
 q_1\le n,\qquad E_2=2n+q_2+2q_3\le1,\qquad
 E_5=2n+5q_2+2q_3\le2.
\]
Write \(d(z)=\min(1-z,(2+3z)/5)\) and \(T(z)=\min((1+z)/2,1-3z/2)\). The following table gives the limiting capacities and the left sides for three choices of total level \(L\). In the last two rows \(p\) is the sum of exponents of the prescribed primes assigned to one fixed group.

| Capacities | \(E_2\) | \(E_5\) | Sufficient upper limit for \(L\) |
|---|---|---|---|
| \((n,L-n,0)\) | \(L+n\) | \(5L-3n\) | \(d(n)\) |
| \((n,L-n-p,p)\) | \(L+n+p\) | \(5L-3(n+p)\) | \(d(n+p)\) |
| \((n,p,L-n-p)\) | \(2L-p\) | \(2L+3p\) | \(T(p)\) |

In the last two rows let \(\alpha,\beta\) be the remaining prescribed sums assigned to group one and to the other free group, respectively. Require \(\alpha<n\) and \(n+p+\beta<L\). For a lower sieve with last cutoff exponent \(v\), also require \(L>\alpha+\beta+p+2v\). After assigning the prescribed groups, the combined residual capacity equals the available tail level. At each tail prime of exponent \(w\), the remaining sum is at least \(2w\) by the ordered square conditions on the tail. One group accommodates it. This applies to both tail supports occurring in the split lower sieve. These two placements impose no cubic tests on the concatenation of prefix and tail.

For the first row we use \(d(n)>.6\), whence \(1/3<n<2/5\) and the second capacity is positive at the stated level. For the direct upper estimate take the sieve cutoff \(.21\), giving \(1<L/.21<3\) in the limit and hence cost \(2/L\). The whole upper support satisfies the ordered square conditions. For the terminal subtraction in the first row, the prescribed least prime of exponent \(y\) also meets the first square test by \(3y<L\). In the second row the terminal choice is \(p=y\), \(\alpha=\beta=0\), \(n<.2\). Then \(n+y<L\) follows from \(y\ge.2\) and \(3y<L\).

To realize strict inequalities on compact interior boxes, decrease \(L\) by \(\lambda>0\) and replace the first capacity by \(n-\lambda/4\), reducing the other free capacity by \(3\lambda/4\). Thus \(E_2,E_5\) each decrease by at least \(3\lambda/4\), and the first capacity gains a margin \(\lambda/4\). Take \(\lambda\) small enough to preserve strict fits. Freeze the total level below its box infimum with this loss and use a tail exponent no larger than that level minus the box supremum of the prescribed sum. The capacities can be evaluated at a representative tuple, while the tail square tests hold on the whole interior box. The distinction between \(n\) and \(\log_X N\) is \(O(1/\log X)\). These arguments leave the margins used in the discrepancy estimate.

For the ordinary empty-prefix bound take a single coordinate of exponent between \(1/8\) and, say, \(.30\), as provided by the initial subdivision. The upper support at exponent \(.6-50\delta\) satisfies [Pascadi, Proposition 5.2, p. 24](https://arxiv.org/pdf/2505.00653v2). This gives the required strict group estimates for \(0<\delta<10^{-5}\) sufficiently small. At cutoff \(c\) the limiting cost is \(2/.6=10/3\), since the argument tends to 3 from below. The same cost works at cutoff \(.21\). For the inherited nonempty prefixes one may use the same single coordinate, within the range of Proposition 5.5 or Lemma 5.7 when those results are invoked. At the first two prescribed exponents \(u<t<c\), the ordinary tests follow from \(2t<T(t)\) and \(t+4u<1\). At an active third term \(H_3>t+u+3v\) gives the third square test. At each subsequent expansion of a positive lower estimate the new prime is smaller than the parent's last prime, so the inherited square test holds. When replacing an upper estimate by a further expansion, a nonzero new lower bound is used only with its own strict threshold. In each case the ordering and selected-subset tests are those of the inherited proof and pertain to the modulus alone.

## Two separate boundary estimates

There are two localization questions. A bound on the number of shifts with given prescribed divisors does not by itself give smallness for a thin strip of the coordinates of \(W\).

**Product coordinates.** Before any Buchstab expansion, cover a strip about a fixed product boundary by finitely many disjoint half-open rectangles, enlarging the strip as needed by the mesh size. The empty-prefix estimate just proved gives
\[
 \limsup_{X\to\infty}
 \frac{\#\{W\text{ in the cover}: P^-(W-2)\ge X^c\}}{\Pi_2(X)}
 \le \frac{10}{3}\sum_{B\text{ in the cover}}\mu(B).
\]
Each cut at a proper nonempty subset sum is transverse to the unit-sum section, since moving one selected coordinate against one omitted coordinate changes that sum. The same holds for a fixed coordinate boundary or for equality of two coordinates. Thus the right side tends to zero as the strip width and mesh tend to zero. Sections consisting only of an extreme vertex have measure zero as well. Fixed power margins absorb displacement off the limiting section, or one can include an extra fixed neighborhood before taking the large-height limit. This proves localization for all the internal product cuts. The same argument permits increasingly fine fixed subdivisions for a continuous price.

**Prescribed divisors.** For transition strips in the exponents of divisors of \(W-2\), a different estimate suffices. Write \(W-2=Pm\), \(P\le X^{5/8}\), with all factors of \(P\) at least \(X^h\), \(h=.001\). At a positive sifted term, for each odd prime \(l<X^h\) the integer \(m\) avoids the two distinct residues \(0,-2P^{-1}\bmod l\). The two-residue upper sieve of v2, Part IV gives \(O_h(X/(P\log^2 X))\) possibilities, including the bounded multiplicity. Indeed the even cutoffs \(20+2i\) on the bands of exponents \([h/2^{i+1},h/2^i)\) have support below \(X^{.045}\). Their independent expectations are bounded by a constant times the full product \(\prod_{2<l<X^h}(1-2/l)\ll_h(\log X)^{-2}\) by the summable factorial truncation errors. Summing the progression rounding errors costs \(O(X^{.045}\log X)\), since the number of excluded residue tuples per squarefree divisor is at most its divisor count. This is negligible uniformly in \(P\). Summing \(1/P\) over the prescribed primes gives the desired bound by the limiting logarithmic volume. Negative terms on discarded strips can instead be bounded above by zero.

## Signs and the choice of prices

On each retained product rectangle let \(A_c\) count shifts sifted to \(X^c\), and let \(T_I\) count those whose least prime has exponent in \(I\subset(c,5/24)\). For disjoint terminal intervals,
\[
 \#\{W:W-2\text{ prime}\}\le A_c-\sum_I T_I.
\]
Indeed each such least divisor is strictly smaller than the retained shift and the events are disjoint. Endpoints can be dropped from the subtractions. For a fixed available level \(H\), restricting a terminal interval to \(3y<H\) yields the normalized lower estimate
\[
 \liminf_{X\to\infty}\frac{T_I}{\Pi_2(X)}
 \ge \mu(B)\int_{I\cap\{3y<H\}} f(H/y-1)\frac{dy}{y^2}.
\]
Here \(dy/y\) comes from the prescribed prime and the second \(1/y\) from sifting the cofactor. The endpoint \(3y=H\) has zero ordinate.

Within \(A_c\) the first three extractions have signs \(-,+,-\). Each regional alternative bounds the same negative third contribution from above, so on that region one may choose the larger guaranteed saving relative to the original third estimate. Its use withdraws the entire competing descendant saving there. Different regions may use different product subsets. All choices can be realized on a common finite refinement of the product rectangles before taking limits.

In particular, with universal first-stage cost \(K\), write \(q_R\ge0\) for the chosen extra credit on region \(R\), and \(b\) for a terminal credit. Let \(D\) be the maximum among \(.6\) and the guaranteed values of \(d(n)\) over the available subproducts. On a labelled section \(E\) two valid upper bounds are
\[
 K\mu(E)-\sum_R\int_E q_R\,d\mu-\int_E b\,d\mu,
 \qquad \int_E 2/D\,d\mu .
\]
An integrated lower bound on each credit may be optimized independently across regions because the sum is finite and each regional decision is separate. The minimum of the two complete upper bounds remains an upper bound. The terminal credit is taken only in the first expression. For an interpolated direct price, first apply the direct bound on fixed subrectangles and then use the continuity of \(2/d(n)\) on the selected range. The common limiting density is the measure \(\mu\) above. A decision depending on labels is legitimate before dividing the complete labelled count by the multiplicity factorials. Every distinct-prime product has exactly that many labelings on a fixed sorted list of coordinate bins.

The order of limits is fixed throughout. Freeze the finite product and prefix rectangles and all strict margins. Send \(X\) to infinity first, then let the small-prime cutoff parameter tend to zero, remove the power losses and finally let the meshes and strip widths tend to zero. All relevant integrands are bounded on these compact exponent ranges. The resulting upper bound uses the upper mass for the positive term \(K\mu\) and lower mass estimates for the nonnegative credits.

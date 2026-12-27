# Distribution after prescribing prime divisors

## Scope and source check

This audit treats the analytic estimates in [A. Pascadi, *On the exponents of distribution of primes and smooth numbers*, arXiv 2505.00653v2](https://arxiv.org/pdf/2505.00653v2) as inputs. I checked the statements in the original PDF. I find no fatal obstruction to the transfer for the stated weights and finitely many extractions. Two precision points matter in using this conclusion. The estimate is for a signed sum over the prescribed factors. Also, boundary strips in the factors of a switched product and strips in its shifted divisors require distinct bounds. The last section supplies both. No validation of the numerical quadrature or independent proof of the external distribution theorem is claimed here.

Use the dyadic convention \(m\sim M\) meaning \(M<m\le2M\) [P, p. 8]. The following references use printed page numbers.

- Definition 4.3 and Proposition 4.4 [P, pp. 20–21] apply to five separately 1-bounded sequences with \(MN\asymp Y\), the three modulus sequences supported on units against a fixed nonzero residue \(c\), and the \(n\)-sequence satisfying Siegel–Walfisz and supported on \(P^-(n)\ge Y^{1/(\log\log Y)^3}\). The saving is arbitrary in powers of \(\log Y\). Equation (4.15) requires
\[
 Q_1\le NY^{-\epsilon},\qquad N^2Q_2Q_3^2\le Y^{1-15\epsilon},
 \qquad N^2Q_2^5Q_3^2\le Y^{2-40\epsilon}.
\]
  In particular, these are the scale tests when a known subproduct supplies \(n\). No independent \(N\le Y^{1/3+\epsilon}\) condition occurs in the proposition. The residue may be \(-2\) or \(2\).
- Definition 5.1 [P, p. 23] distinguishes the alternating cubic supports and the ordered square support. With \(0<\delta<10^{-5}\) and \(X^{2\delta}\le N\le X^{1/3+\delta}\), Proposition 5.2 [P, p. 24] gives (5.3) for the upper cubic support at \(X^{3/5-50\delta}\). Proposition 5.5 [P, p. 28] gives (5.3) for the ordered square support at \(X^J\) subject to \(J\le\vartheta-2\delta\), with the one-factor or qualifying three-factor value in (5.7)–(5.8). Equation (5.3) is the displayed system with \(X\) in place of \(Y\) and losses \(\delta,\delta,\delta\) instead of \(\epsilon,15\epsilon,40\epsilon\). Lemma 5.7 [P, p. 29] expressly allows changing the factorization, including when its third capacity equals 1. The strict interval in (5.9) is available by first lowering the auxiliary exponent below \(5/8\).

## Prefix and sieve support

Let \(P\) be a product of a bounded number of distinct prescribed primes of decreasing exponents \(t_i\ge h=.001\) to base \(X\), \(\sigma=\sum_i t_i\), and \(y\le t_j\) the current cutoff. Here \(P=1\) is permitted with the last restriction omitted. Work on a fixed compact exponent box with one admissible level \(J<5/8\), leaving a fixed margin in the necessary strict tests. Use \(d=J-\sup\sigma\). For the upper sieve require \(d>y\) everywhere, and for a nonzero lower sieve \(d>2y\). For the latter one can always use zero outside the useful domain. Apply the sieve to the cofactor after removing \(P\). One can work with unrestricted cofactors in the sieve sums. Repeated factors at least \(X^h\) cost \(O_h(X^{1-h})\) in the original counts by bounded representation multiplicity and summing \(X/p^2\), before expanding the divisor weights.

Write the modulus as \(q=Per\), where the large tail \(e\) uses primes in \([X^\nu,X^y)\) and \(r\) uses smaller odd primes. Starting from an upper sum, after subtracting lower sums only for least primes \(X^t\) with \(3t\le d\), the new parameters are \(d-t,t\), with \(d-t\ge2t\). Starting from a lower sum, subtract upper sums for every least prime in the range, giving \(d-t\ge t\). This proves the pointwise signs by induction and gives the respective odd and even cubic tests, with the additional first square test in the lower case. A position following a cubic test inherits a square test by decreasing order. Thus the ordered factors of \(Pe\) satisfy every square test at level \(X^J\) once
\[
 \sum_{k<i}t_k+2t_i<J
\]
holds on the prefix. This does not assert either cubic support for the concatenation. For instance the pair \((.245,.175)\) passes the square tests at \(T(.245)=.6225\) but fails both cubic alternatives.

For the weight with last cuts \(.261,.277\), \(2t<T(t)\) follows from \(t<2/7\). For \(u<t<.25\), the positive pair test reduces to \(t+4u<1\). If \(t<.2\) use \(u<t\). Otherwise \(u<.18\). For \(.25\le t<.277\), the test is \(5t+4u<2\), with bounds \(1.925\) and \(1.885\) on the two bins. Also \(t+u\le.43\). The switched sieve up to \(.2\) uses \(u<t<.2\). A positive even child of an active odd parent has \(\sigma_{j-1}+2t_j<H_{j-1}\). A nontrivial odd child at its own level has \(\sigma_{j-1}+3t_j<H_j\). These two implications prove the remaining square tests by induction, also for inherited levels.

For the original third level, the terms \(T(t),T(t+u),T(t+u+v)\) occur unconditionally in (5.8), and the two additional pair candidates require their eligibility gaps to exceed \(2\delta\). For the term \(\min((5-3v)/8,1-2u)\) use it only if it exceeds \((1+t)/2\). Keep that gap above \(4\delta\) and \(J\) below the term by at least \(4\delta\). This pays for the loss \(2\delta\) inside the minimum, the indicator test, and the outside loss. A tie with \(T(t)\) can use \(T(t)\). The three-factor clause needs \(t\le1/4\) and at least three factors, both ensured when used. On reducing \(\delta\) all these choices work on compact boxes. Empty upper prefixes at .49 or \(3/5-50\delta\) could both use Proposition 5.2 by support inclusion. Bombieri–Vinogradov also suffices at .49 with the small divisor attached.

## A direct check of the flexible placement

For a selected subset of an initial segment of the prefix, let \(A\) be its sum and \(b_i\) the ordered complementary exponents in this segment. Put \(P_i=\sum_{k<i} b_k\) and \(M_*=\max_i(P_i+2b_i)\), zero for an empty complement. With the full ordered square tests just proved, the following condition suffices,
\[
 \tfrac12<J<\min(T(A),1-M_*),\qquad
 T(A)=\min((1+A)/2,1-3A/2).
\]
It includes the older test \(A+M_*<T(A)\) for levels approaching \(T(A)\), since \(2T(A)\le1+A\).

Write \(n=\log_X N,\ a=n-\delta\). Use exponent capacities \((a,B,C)\) of sum \(J\). The two nontrivial left exponents with \(n\) replaced by \(a\) are \(J+a+C\) and \(5J-3(a+C)\). Two unfilled groups always accommodate a remaining ordered suffix if their combined unused capacity is \(J\) minus the sum already allocated, by the square test for the next prime.

If \(a>J-A\), use \(B=J-a,C=0\) and pack everything in two groups. The exponents are at most \(5/8+1/3\) and \(2J+3A<2\). Otherwise put the selection in group two with \(B=A,C=J-a-A\). Successful packing of the complementary factors in groups one and three gives exponents \(2J-A<1,2J+3A<2\), and the suffix fits. At a first failure \(b_i=b\), put \(P'=P_i\) and let \(R\) be the amount already in group one. Then
\[
 a<R+b,\qquad J-a-A<P'-R+b.
\]
Reset \(C=P'-R+b,\ B=J-a-C\), closing group three with this prime. If the sum of all factors preceding \(b\) in original order is \(S\), group two need only retain \(S-P'\), which fits since \(B>J-P'-2b\ge S-P'\). Release all smaller factors from tentative placements and pack the whole remaining suffix in groups one and two. The exponents are bounded by \(J+M_*<1\) and \(2J+3A<2\). Each branch has a uniform margin from the compact tests. Replacing \(a\) by \(n\) costs \(2\delta\), so (5.3) follows with sufficiently small \(\delta\). This also proves the use of a selection ending before the last prescribed prime.

## From factorability to a signed convolution

For fixed \(\nu<h\), split the odd primes less than \(X^\nu\) into bands with exponent endpoints \(\nu/2^{i+1},\nu/2^i\). Use even upper cutoffs \(L+2i\), and odd lower cutoffs one larger, with even \(L\) within 2 below \(1/(4\sqrt\nu)\). The upper product and its lower correction obtained by subtracting each single-band gap times the other upper sums have coefficients bounded by 1. A divisor with one excess prime count is in just one correction, disjoint from the upper support. In particular
\[
 r\le X^{(2L+6)\nu}\le X^{\sqrt\nu}.
\]
Combining small and large sums below gives three separate products \(U_s L_l,L_s U_l,-U_s U_l\). Each is treated separately. The large upper tail in the last two products still satisfies all the required square tests.

Set \(\sqrt\nu<\delta/100\). For the desired saving \(X(\log X)^{-A_0}\), use relative prime intervals of ratio \(1+\eta\) with \(\eta=(\log X)^{-K}\) on every position of \(Pe\). There are at most a fixed \(s=O_\nu(1)\) positions. The tests on the factor variables are piecewise affine in their exponents. A box meeting a nonconstant equality forces one variable, with the others fixed, into an interval of relative width \(O_\nu(\eta)\). Its reciprocal mass even over integers is \(O_\nu(\eta+X^{-\nu})\). This treats the moving prime cutoff as well as order and cubic tests. Sum the reciprocal masses of the other prime variables by Mertens and of \(r\) by the harmonic bound. Progression and model counts on the full range are \(O(X\log X/q)\) including bounded labelling multiplicities, since \(q<X^{5/8}\). The total error is
\[
 O_\nu\big(X\log^2X\,(\eta+X^{-\nu})\big).
\]
The estimate is global across boundary boxes. Take \(K>A_0+5\).

Fix a remaining box, a tail sign and length, and a dyadic \(N\). Choose any representative tuple and an admissible assignment of its prime slots to groups \(I_1,I_2,I_3\). For all tuples in the box set
\[
 q_i=r^{1_{i=3}}\prod_{j\in I_i}p_j .
\]
No other test links two of the groups. The coefficient of each \(q_i\) is the sum over its own slots only, including the signed small coefficient in group three. Their product recovers the tuple sum by distributivity. Unique factorization determines \(r\) and the three multiplicities are bounded by \(s!\) each. Signs constant on the box may be placed outside the convolution. This construction would fail for arbitrary coefficients indexed by the whole prefix. It works for the prescribed bin weights after the cuts have been imposed.

After dyadic subdivision, allow \(Q_i=1/2\) for a singleton 1. The size changes from the representative are bounded by \((1+\eta)^s\) and a constant, in addition to \(X^{\sqrt\nu}\) in group three. The last two inequalities of (5.3) thus lose at most \(2\sqrt\nu+o(1)\) in exponent. On \(X/\log^B X\ll Y\le X\) this implies (4.15) with \(\epsilon=\delta/200\). The assignment is chosen afresh for each \(N\). Applying Proposition 4.4 after summing absolute discrepancies over individual fixed prefixes would lose this argument.

## Siegel–Walfisz and summing the errors

For \(z_0=Y^{1/(\log\log Y)^3}\) the unswitched single sequence is an interval restriction of the rough indicator, the rough Möbius function, or the rough indicator times a normalized logarithm. Give 1 least prime factor infinity. For Definition 4.3 first discard the auxiliary coprimality restriction against any integer \(d'\) at cost
\[
 O\left(N\sum_{\ell\mid d',\ \ell\ {\rm prime},\ \ell\ge z_0}\ell^{-1}\right)
 \ll N\tau(d')/z_0 .
\]
The bound uses integer multiples up to \(2N\), so it has no cost per excluded prime beyond this sum. For test modulus \(l>\log^{2A+4}N\), the trivial \(O(N/l+1+N/\varphi(l))\) suffices since \(\varphi(l)\gg\sqrt l\). For smaller \(l\), put \(s(k)=1_{P^+(k)<z_0}\), including 1. Euler factors give the two rough sequences as \(1*(\mu s)\) and \(\mu*s\). For \(D\ge1\), Rankin's inequality gives
\[
 \sum_{k>D}\frac{s(k)}k\le D^{-1/\log z_0}
       \prod_{\ell<z_0}(1-\ell^{-1+1/\log z_0})^{-1}
 \ll D^{-1/\log z_0}(\log z_0)^{O(1)}
\]
with prime product, by Mertens. For \(D=\sqrt N\) or \(X^\delta\) this saves every logarithmic power, since \(N\ge X^{2\delta}\). For \(k\le\sqrt N\) nonunits modulo \(l\) give zero discrepancy. For the units use interval counting or classical Siegel–Walfisz for \(\mu\) at scale \(N/k\), uniform by differencing endpoints. The loss from \(\sum 1/k\) is logarithmic. Partial summation allows the normalized logarithm. This proves the required bound uniformly in the interval, with an allowed factor \(\tau(d')\).

On the prime side impose the rough restriction on \(\Lambda(w)\) for \(w\sim Y\) and use the threefold Heath-Brown identity with Möbius cutoff \((2Y)^{1/3}\). The restriction multiplies over its at most six factors. Discard the initial range \(w\le X/\log^B X\) before this decomposition by the trivial progression and model bounds, choosing \(B>A_0+10\). Grouping by \(q\) costs a bounded multiplicity for fixed \(\nu\). For the remaining shells, the absolute contribution of a single \(w\), summed over moduli and tuples before applying the bilinear theorem, is bounded by
\[
 L(w)=(\log X)^C\tau(w)^C\big(\tau(w+2)+(\log X)^C\big)
\]
up to fixed constants. Here \(C\) may cover all additional divisor expansions. The progression requires \(q\mid w+2\), and the model sum uses \(\sum_{q\le X}1/\varphi(q)\ll\log^2 X\). The same estimate with \(w-2\) holds in switching on \(w\ge3\). Every fixed moment of \(L\) sums to \(O(X\log^{C'}X)\) by Hölder and the divisor moments. For example, \(\tau(m)^k\le\tau_{2^k}(m)\) follows on prime powers by induction, and the sum of \(\tau_j\) is bounded by repeated harmonic sums.

Partition the identity factors first dyadically, then by relative width \(\log^{-K'}X\). Boxes touching an endpoint of the product interval contribute only on a strip of length \(O(X\log^{-K'}X)\). Use Cauchy–Schwarz with the preceding moment before splitting the modulus. The same reasoning removes the \(O(\sqrt X\log X)\) higher prime powers. When an intermediate dyadic variable is available, keep it alone and collect all others into the \(m\)-coefficient. If that coefficient exceeds \(\log^H X\), then \(C_1\tau(w)^{C_1}\log X\ge\log^H X\). In the absolute error insert \(C_1\tau(w)^{C_1}\log^{1-H}X\) and sum by the same moments. Use a deterministic choice of one eligible slot and disjoint partitions, so all these truncation costs apply to the union of the boxes. Choose \(K',H\) large enough for the desired saving, including the logarithmic shell count. No clipping of the single Siegel–Walfisz sequence is needed.

The number of applications of Proposition 4.4 is bounded by a fixed power of \(\log X\). For example the modulus subdivisions cost \(O_\nu((\log X)^{s(K+1)+3})\), and the at most seven data variables cost \(O((\log X)^{7(K'+1)+O(1)})\). Normalization costs \(O_\nu(\log^{H+1} X)\). Choose the saving exponent in that proposition last, larger than \(A_0\) plus all these exponents and the losses of partial summation. This ordering rules out a circular choice of mesh width dependent on the saving required after subdivision.

If no intermediate scale occurs, all Möbius slots are short, and exactly one or two unrestricted slots are long. Expand their rough indicators as \(1*(\mu s)\). Discarding smooth divisors above \(X^\delta\) affects at most \(3X\sum_{k>X^\delta}s(k)/k\) products, covered by the moment bound. For \(j=1,2\) long slots the short variables and retained divisors give \(O(X^{(2(6-j)+j)\delta})\) choices. For a fixed choice coprime to \(q\), invert its product into the residue. Otherwise both terms of the discrepancy vanish. On independent intervals the one-variable discrepancy is \(O(1+\tau(q)/\varphi(q))\). For two variables complete periods cancel. The normalized interval transforms have nonzero-frequency size \(O(1/|u|)\) on least absolute representatives. The transform of the discrepancy kernel vanishes on the axes and is bounded elsewhere by
\[
 \tau(q)\sqrt{q(u,v,q)}+(u,q)(v,q)/\varphi(q)
\]
by the classical Weil bound and the Ramanujan sum formula. Summing uses \(\sum_{u\le q}(u,q)/u\ll\tau(q)\log(2q)\). This gives \(q^{1/2+o(1)}\) uniformly in the reduced residue, with \(q=1\) trivial. Partial summation handles a logarithm. The total is \(O(X^{15/16+11\delta+o(1)})\), sufficient even after the fixed subdivisions. This avoids sign conventions in auxiliary prime-distribution lemmas.

## Switching and the two kinds of boundaries

For a labelled product \(W\) of four to seven primes at least \(X^{1/8}\), take a specified nonempty proper subproduct as the single variable. Coefficients are bounded by \(7!\). For a logarithmic test modulus fix all selected factors but one and apply the prime number theorem in progressions to the last prime by differencing endpoints. Its ambient scale \(N/k\) for fixed product \(k\) is \(\gg X^{1/8}\) whenever nonempty. Summing uses the reciprocal mass of the fixed factors. Large moduli and auxiliary coprimality are handled as above, replacing \(z_0\) by \(X^{1/8}\) for exclusions. Replacing the coprime average by the full one costs \(O_\nu(X^{7/8}\log^2 X)\) by summing \(1/\varphi(q)\) over \(q\) divisible by a factor of \(W\), using \(\varphi(\ell k)\ge(\ell-1)\varphi(k)\) for primes \(\ell\). The signed discrepancy uses \(c=2\).

With \(n\) the subproduct exponent, the limiting capacities \((n,H-n,0)\) require \(H+n\le1,\ 5H-3n\le2\). For a least prime exponent \(y\) in the third group, \((n,H-n-y,y)\) requires \(H+n+y\le1,\ 5H-3(n+y)\le2\). When the second group is fixed instead at exponent \(P_0\), \((n,P_0,H-n-P_0)\) requires \(2H-P_0\le1,\ 2H+3P_0\le2\). In each case reserve slack by lowering the total level first and the first capacity by a smaller amount. Keep every capacity nonnegative and the assigned factors within the two free groups using the strict placement tests. The ordered square tests on the remaining tail suffice to complete those two groups. These checks apply directly to (4.15), including subproducts of exponent exceeding \(1/3\).

Two different negligible-set arguments finish the reduction.

1. **Strips in the prime divisors of the shifted integer.** For fixed \(P\le X^{5/8}\), write the shifted integer as \(Pm\). On either side of the switch, \(m\) and \(Pm\pm2\) avoid odd primes below \(X^h\), apart from the negligible initial range. Because \(P\) is coprime to these primes, there are two distinct excluded residues for each. Use the band upper products above with \(\nu=h\) and even cutoffs \(20+2i\). Their support is below \(X^{.045}\) because \(\sum_{i\ge0}(20+2i)2^{-i}=44\). The local sums of \(2/\ell\) are bounded and each band survival is bounded below. Relative excess is bounded by a constant times \(C^{21+2i}/(21+2i)!\) by the next inclusion-exclusion term. Multiplication therefore costs a bounded factor above the independent model, whose survival is \(O_h(\log^{-2}X)\). The total rounding error is \(O(X^{.045}\log X)\) by summing \(2^{\omega(d)}\le\tau(d)\). This proves \(O_h(X/(P\log^2X))\) uniformly, including bounded product labellings. Summing \(1/P\) on prefix strips makes their normalized contribution tend to zero. Extra repeated primes can be discarded before this step.
2. **Strips in the prime factors of \(W\) itself.** The preceding estimate alone loses the dependence on the factor coordinates of \(W\). For upper bounds on primality, cover such strips by finitely many ordinary product boxes of total limiting section mass tending to zero. On each box independently use the empty-prefix upper sieve to exponent .21 with level tending to .6, giving normalized cost at most \(10/3\) times the box mass. A single coordinate below .25 is available after splitting there, except for a section of zero volume. Equivalently choose a coordinate below .277, available even near the all-.25 point. For a bound on the first sift to .2 the same construction at cutoff .2 works, since the limiting argument is 3. Proper subset sums are nonconstant on the unit-sum section, whose density is bounded on \(t_i\ge1/8\). Thus strips at finitely many split boundaries have vanishing mass. For fixed strip width the finite-height displacement \(O(\log\log X/\log X)\) is absorbed as \(X\) grows. This gives a direct justification of the internal section cuts in the fourth switched estimate.

Finally keep the numerical grids and the finite number of extractions fixed. First take \(X\) to infinity on the retained compact boxes. Then remove the small-prime model error as \(\nu\) decreases, followed by the power slack, box approximation and strip widths. Sieve integrands are bounded for fixed \(h>0\), and a lower term vanishes continuously at argument 2. Throughout, a revised estimate on a negative parent replaces any savings from descendants on the same part of the parent domain.

## Optional simplification for the fourth endpoint

For the final estimate using the fourth switched bound, the only result needed from Pascadi is Proposition 4.4. The following elementary constructions recover every level actually used in that estimate. This observation concerns the final bound. An earlier stand-alone control using \(10/3\) as its main upper price can still cite Proposition 5.2.

**Nonempty prefixes.** In the flexible placement proof take an initial segment of one, two or three positions and select every member. The complement is empty, giving respectively \(T(t),T(t+u),T(t+u+v)\) whenever the ordered square tests hold. The two conditional pair choices in the first three positions satisfy \(A+M_*<T(A)\) by their very eligibility tests. The same argument covers later selected subsets, leaving appended positions in the suffix. It remains to construct the factorization for
\[
 W_*=\min((5-3v)/8,1-2u)>T(t),\qquad t\le1/4.
\]
On a sufficiently small compact box, fix \(T(t)<J<\theta<W_*\) with \(0<\theta-J<1/96\) sufficiently small that \(2\theta-J<1-2u\) throughout. These choices approach the desired level. Retain the ordered square tests at \(J\). Put
\[
 a=n-\delta,\qquad B=2\theta-1,\qquad C=J-a-B .
\]
The third capacity is positive since \(J-B=1-J-2(\theta-J)>1/3\). Place \(t\) in group two, using \(t<2J-1<B\). Place \(u\) in group one or three, possible because \(a+C=1+J-2\theta>2u\). Try all three groups for each remaining prime in decreasing order. In case of success the capacities already work.

At the first failure, let \(b\le v\) be the new exponent and \(R,S,U\) the amounts used in the three groups. Put the failed prime in group two, close it, and reset its capacity to \(B'=S+b\). Then
\[
 B<B'\le B+v<\frac{2-2\theta}{3}
\]
by \(8\theta<5-3v\). The new capacity \(C'=J-a-B'\) still contains group three, since \(a<R+b\) and \(J\ge R+S+U+2b\) imply \(C'>U\). Split the remaining ordered suffix between groups one and three by the ordinary square tests. In either outcome, with \(B'\) denoting the final second capacity, the last two exponents computed at \(a\) satisfy
\[
 2J-B'\le 1-2(\theta-J),\qquad
 2J+3B'\le 2-2(\theta-J).
\]
Choose \(\delta\) sufficiently small for the loss \(2\delta\) in replacing \(a\) by \(n\). This proves the needed estimates directly, including for any appended square-admissible suffix.

**Empty prefixes.** In both initial Buchstab expansions the empty-prefix term is sifted only to \(X^h\). Use \(J=.49\) there on both sides of the switch. For intermediate \(n\) use capacities
\[
 (a,0,J-a),\qquad a=n-\delta.
\]
Their two nontrivial tests both have left exponent \(2J+2\delta<1\). The ordered square tests suffice for greedy packing. The empty-prefix argument at the small cutoff is \(490\), so the previous factorial cutoff allowances are unchanged. The reference levels used to collapse the integrals stay exactly as before.

For exceptional product-section strips one may use the same .49 placement with cutoff .2 or .21. Both arguments lie between 1 and 3 and give the finite upper cost \(2/.49\), enough on a set of vanishing section mass. For direct prices in the fourth switched estimate the fallback \(D=.6\) gives \(10/3>K\), where \(K=3.232508270266\) is the available first-stage price. Discard that direct option entirely when \(D=.6\). The terminal fallback .6 alone supplies no interval \(y>.2\) with \(3y<.6\). All strictly improving direct and terminal levels and all regional subproduct estimates use the explicit capacities already checked above. Thus no non-negligible part of that final calculation calls for empty-prefix factorization at .6. The simplification leaves every charged numerical term unchanged.

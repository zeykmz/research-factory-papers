# A signed distribution estimate for prescribed prime factors

We establish the signed discrepancy estimate used in the next section. It takes the published statements of classical estimates and the cited preprint theorem as inputs. It proves the reduction independently of any numerical allocation tables. A local choice of the factorization is valid only after imposing a common power margin and separating the variables.

## External inputs and conventions

Write \(L=\log X\), \(u\sim U\) for \(U<u\le 2U\), and
\[
 \mathcal E_q(t,c)=1_{q\mid t-c}-1_{(t,q)=1}/\varphi(q).
\]
Thus a divisor of a prime plus two requires \(c=-2\). On the switched side a divisor of a labelled product minus two requires \(c=2\). Modulus one gives zero.

Use A. Pascadi, [*On the exponents of distribution of primes and smooth numbers*, arXiv:2505.00653v2](https://arxiv.org/pdf/2505.00653v2), hereafter P. The page numbers below refer to this version.

* [Section 2.1, (2.1), p. 5](https://arxiv.org/pdf/2505.00653v2#page=5) identifies the modulus \(q=q_1q_2q_3\) in the convolution. The sentence introducing Definition 4.3 refers back to (2.1). The conclusion on p. 21 uses \(q\) without repeating this definition. The application in the proof of Proposition 4.5 on p. 23 also uses this product. [Section 3.1, p. 8](https://arxiv.org/pdf/2505.00653v2#page=8) gives the dyadic convention, which permits a singleton 1 at scale \(1/2\).
* [Definition 4.3 and Proposition 4.4, pp. 20–21](https://arxiv.org/pdf/2505.00653v2#page=20) give the following estimate at height \(Y\). Use scales \(M,N,Q_i\gg1\), \(MN\asymp Y\), and
\[
 Q_1\le NY^{-\epsilon},\qquad
 N^2Q_2Q_3^2\le Y^{1-15\epsilon},\qquad
 N^2Q_2^5Q_3^2\le Y^{2-40\epsilon}. \qquad\text{(P)}
\]
These are (4.15). With five separate 1-bounded coefficients, \((q_i,c)=1\) on their supports, one has
\[
 \left|\sum_{q_i\sim Q_i}\gamma_1(q_1)\gamma_2(q_2)\gamma_3(q_3)
    \sum_{n\sim N,\,m\sim M}\alpha(n)\beta(m)
                \mathcal E_{q_1q_2q_3}(mn,c)\right|
       \ll_{\epsilon,A,c} Y(\log Y)^{-A}.
\]
Here \(P^-(n)\ge z=Y^{1/(\log\log Y)^3}\) on the support of \(\alpha\). For all positive \(d,\ell\), reduced \(b\bmod\ell\) and \(A>1\), one needs
\[
 \left|\sum_{n\sim N,\,(n,d)=1}\alpha(n)\mathcal E_\ell(n,b)\right|
 \ll_A \tau(d)^{O(1)}N(\log N)^{-A}. \qquad\text{(SW)}
\]
P imposes this condition on the \(N\) sequence alone. The subsequent Proposition 4.5 has additional hypotheses, including a restriction on \(N\). We use only Proposition 4.4. In particular the signed bound here cannot control arbitrary signs attached to the full modulus.
* For complete sums we use [P, Lemma 3.6, p. 11](https://arxiv.org/pdf/2505.00653v2#page=11). For the classical Siegel–Walfisz estimate for the von Mangoldt function we use the formulation in [T. Tao, 254A, Notes 2, Exercise 64, (57)](https://terrytao.wordpress.com/2014/12/09/254a-notes-2-complex-analytic-multiplicative-number-theory/). We derive the required Möbius version below.

## Transfer lemma

Fix \(0<\delta<10^{-5}\), \(0<\sqrt\nu<\delta/100\) and bounded numbers of slots and convex sets. Write
\[
 q=r p_1\cdots p_s,\qquad r\le X^{\sqrt\nu},\qquad
 P^+(r)<X^\nu,\qquad X^\nu\le p_i\le X
\]
with all factors odd and each \(p_i\) prime. Allow \(r=1\). The weight is a product of separate 1-bounded functions of these \(s+1\) arguments times the indicator of a Boolean combination of the convex sets in the coordinates \(\log_X p_i\). The sets may move with \(X\). Take one of the following inputs, restricted to any interval of total values \(t\) in \([1,X]\).

1. Prime \(t\), with \(c=-2\).
2. Products \(t\) of four to eight labelled primes, each in its own interval in \([X^{3/25},X]\), with \(c=2\). Count all labellings, and designate one fixed nonempty proper set of labels.

Before imposing any congruence on the input, assume for every modulus tuple on the separated support and every relevant dyadic \(N\) that the large prime slots can be partitioned into three groups of products \(d_i\) satisfying
\[
 d_1\le NX^{-\delta},\qquad N^2d_2d_3^2\le X^{1-\delta},
 \qquad N^2d_2^5d_3^2\le X^{2-\delta}. \qquad\text{(1)}
\]
For primes use all \(X^{2\delta}\le N\le X^{1/3+\delta}\). For products use the scales attained by the designated subproduct on the permitted input. Empty inputs contribute zero. By multiplying the final two inequalities to the powers \(3/8,1/8\), respectively, we get \(Nd_2d_3\le X^{5/8-\delta/2}\). Hence \(q\le X^{5/8}\) follows on the support. No further mask on the joint product of \(r\) and the large primes is allowed.

**Claim.** The weighted sum over all modulus tuples of the input sum of \(\mathcal E_q(t,c)\) is \(O_A(X L^{-A})\) for every \(A>0\), uniformly in all intervals and cells. Constants can depend on the fixed parameters. In particular the modulus partition may depend on both \(N\) and the tuple.

## Separating the moduli

Cut the prime slots into multiplicative intervals of ratio \(1+L^{-K}\). The mesh in logarithmic coordinates is \(\Delta=\log_X(1+L^{-K})\). Drop boxes touching the boundary of a convex set, counting only the original support. To justify the cost, choose at a contact a supporting normal to the closure, and charge the box to a component of largest absolute value and its sign. Lower-dimensional sets admit a normal to the affine hull. Two contacts of the same charge in the same projected box differ in the charged coordinate by at most \((s-1)\Delta\), using the two supporting inequalities in opposite directions. Thus only boundedly many intervals occur per charge and projection. For \(s=0\) no cut is needed.

The reciprocal sum on one such interval is \(O(L^{-K}+X^{-\nu})\) even over integers. Sum the other slots by their bounded prime reciprocal masses and sum \(1/r\) at cost \(O(L)\). At a permitted modulus the absolute input sum is \(O(XL/q)\), since the number of labels per integer is at most \(8!\) and \(q\le X^{5/8}\). This gives a total cost \(O(XL^2(L^{-K}+X^{-\nu}))\). Take \(K>A+5\). On each retained box every cross combination of supported slots is now allowed.

Once an inner scale \(N\) is chosen, take **one** representative in this box and freeze its partition from (1). Combine the separate weights in each group by Dirichlet convolution, attaching \(r\) to the third group. Unique factorization and the disjoint small and large prime ranges bound each group coefficient by \(s!\), including repeated large primes. Each of the three products can now be cut dyadically on its own. Their dyadic scales are at most the three representative loads times \((1+L^{-K})^s\), with a further \(X^{\sqrt\nu}\) for the third. There is no indicator recording which partition a second tuple would have chosen.

On shells \(Y\gg XL^{-B}\), \(Y\le X\), (P) follows with \(\epsilon=\delta/200\). Indeed
\[
 \epsilon<\delta,\qquad 15\epsilon+2\sqrt\nu<\delta,\qquad
 40\epsilon+2\sqrt\nu<\delta .
\]
These strict inequalities absorb the bounded factors and powers of \(L\) from replacing height \(X\) by \(Y\). The coefficients are divided by their constant bounds. Each modulus group is odd, including any empty group. The separation gives exactly three exterior sequences independent of the two interior sequences on a fixed box and scale.

## Reducing the input

The initial range \(t\le XL^{-B}\) costs \(O(XL^{2-B}+X^{5/8})\) by counting progressions, since any whole modulus has at most \(s!\) representations and \(\sum_{q\le X}1/\varphi(q)\ll L^2\). Take \(B>A+10\). Use dyadic shells \(t\sim Y\) on the remainder. For primes we first work with \(\Lambda(t)1_{P^-(t)\ge z}\) and allow arbitrary endpoints for subsequent partial summation. Every prime in the shell is rough.

For the exact sign let \(e\) denote the convolution identity, \(\mathbf 1\) the constant function one and \(\mu_0=\mu 1_{[1,(2Y)^{1/3}]}\). Since \(e-\mu_0*\mathbf 1\) vanishes up to \((2Y)^{1/3}\), its third convolution power convolved with \(\Lambda\) vanishes up to \(2Y\). Expanding and using \(\mathbf 1*\Lambda=\log\) gives
\[
 \Lambda=\sum_{i=1}^3(-1)^{i-1}\binom 3i
       \mu_0^{*i}*\mathbf 1^{*(i-1)}*\log .
\]
The sign in [J. Maynard, arXiv:2006.07088v1, Lemma 5.3, p. 7](https://arxiv.org/pdf/2006.07088#page=7) would give the opposite identity already at order one. The rough indicator is completely multiplicative, so each slot receives that restriction separately.

Cut each input slot first dyadically and then into relative intervals of ratio \(1+L^{-K'}\). Keep only boxes entirely inside the product interval and shell. This is necessary since (P) leaves no coupled restriction on \(mn\). All discarded inputs lie within \(O(XL^{-K'})\) of an endpoint. Here and below we use the following common majorant after summing absolute values over the moduli at a fixed \(t\) in these shells,
\[
 L^C\tau(t)^C\big(\tau(t-c)+L^2\big). \qquad\text{(2)}
\]
Indeed \(q\mid t-c\) or the model weight is at most \(1/\varphi(q)\), and factorizations of \(t\) into a bounded number of slots, including any divisor expansions below, have divisor-power bounds. Every fixed moment of (2) sums to \(O(XL^{C'})\) by Hölder and the elementary divisor moments, obtained for example from \(\tau^a\le\tau_{2^a}\) for integer \(a\ge1\). Cauchy–Schwarz handles the endpoint strips for \(K'\) sufficiently large, as well as the \(O(\sqrt X L)\) higher prime powers. These bounds are taken over original tuples before accumulating losses for the number of small boxes. Endpoints used in partial summation are uniform.

For labelled products, group the designated and complementary slots separately and split both products dyadically. Each coefficient is bounded by \(8!\). For prime inputs with an intermediate dyadic slot in the range of (1), choose the first such position from the dyadic lengths. Normalize a possible logarithm by \(O(L)\). Combine the other slots into a single complementary sequence and split it dyadically. Its value at \(m\) is bounded by \(O(L\tau(m)^C)\). On a tuple with \(mn=t\), the indicator that this exceeds \(L^H\) is at most \(O(L^{1-H}\tau(t)^C)\). Thus discarding these complementary entries is harmless by (2) with sufficiently large \(H\), summed once across the disjoint choices. Divide the remaining sequence by \(L^H\). This clipping only depends on \(m\) within an individual box.

For both inputs every surviving nonempty pair of dyadic scales has \(MN\asymp Y\). Roughness holds for the selected slot or subproduct. After the verification of (SW) below, (P) gives arbitrary logarithmic savings. For fixed parameters all cuts, dyadic choices and normalizations cost a fixed power of \(L\). Choose the saving exponent in Proposition 4.4 last.

## Verifying (SW) without a further distribution hypothesis on Möbius

First let \(\chi\) be any nonprincipal character modulo \(\ell\le L^C\), with \(C>0\) fixed. For any fixed \(a>0\) and \(D>0\) we show
\[
 M_\chi(u)=\sum_{n\le u}\mu(n)\chi(n)\ll_{a,C,D}uL^{-D}
 \quad(X^a\le u\le 2X). \qquad\text{(3)}
\]
This step also covers imprimitive characters. Let \(T=\exp(\sqrt L)\), \(b=2D+2\), \(R(u)=1\) up to \(T\) and \(R(u)=(\log T/\log u)^b\) thereafter. Let \(J\) be the supremum of \(|M_\chi(u)|/(uR(u))\) for \(1\le u\le 2X\). Logarithmic differentiation of \(\mu*\mathbf 1=e\) gives \(\mu\log=-\mu*\Lambda\). By summing,
\[
 M_\chi(u)\log u
 =-\sum_{d\le u}\Lambda(d)\chi(d)M_\chi(u/d)
       +\int_1^u M_\chi(t)\frac{dt}{t}.
\]
For \(u\ge T\) put \(\theta=1/(16(b+1))\). The portion \(d\le u^\theta\) is bounded by
\[
 2\theta(1-\theta)^{-b} J u R(u)\log u
       \le \tfrac14 J u R(u)\log u,
\]
using \(\sum_{d\le v}\Lambda(d)/d=\log v+O(1)\). For \(d>u^\theta\) interchange the sums, fixing \(n\le u^{1-\theta}\) and summing \(\Lambda(d)\chi(d)\) on \((u^\theta,u/n]\). At both endpoints \(v\), \(\ell\le(\log v)^{3C+1}\) for large \(X\). The classical prime estimate in reduced classes, summed against \(\chi\), saves every power of \(\log v\). The loss of at most \(\ell\) in summing the errors is absorbed by this saving, and the main terms cancel. Summing over \(n\) now costs at most \(O_{b,C}(u(\log u)^{-b})\). Finally the integral is at most
\(J(\sqrt u+2^buR(u))\), by splitting at \(\sqrt u\). After division by \(uR(u)\log u\) the integral costs \(o_b(1)J\) uniformly. The trivial bound up to \(T\) and this contraction imply \(J\ll_{b,C}1\). This proves (3). Character orthogonality removes the principal character exactly in the discrepancy. Estimates on arbitrary initial segments with a polynomial ambient scale follow by trivial counting below the square root of that scale and (3) above it.

Return to (SW). The extra restriction \((n,d)=1\) can be removed at cost \(O(N\tau(d)/z)\) since every offending prime divisor is at least \(z\) and at most \(2N\). For \(\ell>L^C\), the elementary bound \(O(N/\ell+1+N/\varphi(\ell))\) suffices for \(C\) large in terms of the required saving. Here \(N\) is at least a fixed power of \(X\) and \(\varphi(\ell)\gg\ell^{1/2}\).

For a rough intermediate slot let \(s_z\) be the indicator of integers supported on primes below \(z\), including 1. At each prime power one verifies
\[
 1_{P^-\ge z}=\mathbf 1*(\mu s_z),\qquad
 \mu\,1_{P^-\ge z}=\mu*s_z .
\]
For either identity the smooth divisor terms with divisor exceeding \(U\) cost at most
\[
 2N\sum_{d>U}\frac{s_z(d)}d
 \ll N\exp(-\log U/\log z)(\log z)^{O(1)}. \qquad\text{(4)}
\]
Indeed Rankin's trick uses exponent \(1/\log z\). The Euler product is bounded by a power of \(\log z\) since \(p^{1/\log z}\le e\) below \(z\) and the prime reciprocal sum is \(O(\log\log z)\). Any \(U\ge X^{a'}\) with fixed \(a'>0\) gives every logarithmic saving. Use \(U=\sqrt N\). Smaller divisors sharing a factor with \(\ell\) give zero discrepancy. Otherwise invert the divisor in the reduced residue and use interval counting for \(\mathbf 1\) or (3) for \(\mu\), at ambient scale \(N/d\ge\sqrt N\). The harmonic sum costs \(O(L)\), and partial summation handles a normalized logarithm. This proves (SW) even for truncated intervals.

For a designated subproduct, fix all but one of its prime labels. If their product \(v\) is coprime to \(\ell\), the last label has one interval after intersecting with \(N/v<p\le 2N/v\). Its ambient scale is at least \(X^{3/25}/2\) whenever nonempty. Apply prime Siegel–Walfisz by differencing, with error \(O_A((N/v)L^{-A})\), using partial summation to pass to unweighted primes. The reciprocal masses of the fixed prime ranges are bounded. Noncoprime \(v\) contribute zero. This proves (SW) without assuming the actual interval has positive relative length.

## Exceptional prime boxes

If no intermediate slot exists, all Möbius slots have scale below \(X^{2\delta}\) since they were truncated at \((2Y)^{1/3}\). One or two of the remaining slots have scale above \(X^{1/3+\delta}\). Indeed six short slots cannot reach \(Y\), and three long ones exceed \(2Y\). Expand the rough indicators in these \(j=1,2\) long slots using the first convolution in (4)'s derivation. Remove smooth divisors exceeding \(X^\delta\). For each long slot the exceptional total values \(t\le X\) are multiples of some such divisor, so (4) with \(N=X\) bounds their number by \(O_A(XL^{-A})\) for all \(A\). Cauchy–Schwarz with (2) covers their coefficients.

Fix all short slots and the retained smooth divisors. There are \(O(X^{(12-j)\delta})\) choices per box. If their product is not coprime to \(q\), the kernel vanishes. Otherwise invert that product into the residue, obtaining a unit \(a\bmod q\). The remaining one or two variables range over independent ordinary intervals. For one variable progression counting and Möbius inversion give \(O(1+\tau(q)/\varphi(q))\). For two variables, the complete Fourier transform of \((u,v)\mapsto\mathcal E_q(uv,a)\) at \((h,k)\), with a common positive exponential sign, is
\[
 S(h,ak;q)-S(h,0;q)S(k,0;q)/\varphi(q).
\]
It vanishes on either axis, including the origin. For nonzero frequencies each interval has normalized Fourier coefficient \(O(1/|h|)\) or \(O(1/|k|)\) using least absolute representatives, even if longer than \(q\). By P, Lemma 3.6, the first complete sum is \(O(\tau(q)q^{1/2}(h,k,q)^{1/2})\) and the two Ramanujan factors are bounded by \((h,q),(k,q)\). Summing with
\(\sum_{1\le h\le q}(h,q)/h\ll\tau(q)\log(2q)\)
gives \(O(q^{1/2+o(1)})\) for every rectangle, uniformly in the reduced residue. Indeed \((h,k,q)^{1/2}\le(h,q)\), so the first sum after removing the Weil prefactor costs \(O(\tau(q)\log^2(2q))\), and the term from the two Ramanujan sums costs \(O(\tau(q)^2\log^2(2q)/\varphi(q))\). Partial summation permits a logarithm on either long slot. The total after summing over moduli of bounded multiplicity and all boxes is
\[
 \ll X^{11\delta+o(1)}\sum_{q\le X^{5/8}} q^{1/2}
 \ll X^{15/16+11\delta+o(1)} .
\]
This proves the transfer lemma, including both exceptional ranges.

## Where the signed lemma applies in the localization

The following order keeps the coefficients separate.

1. Restrict the actual input to \(X/L^6<t\le X\) and use boxes of side at most \(\eta\) in the prescribed exponents and free label exponents. For an upper count replace the nonnegative weight by its supremum and lower the sifting threshold to its infimum. For a lower count use the infimum of the weight and raise the threshold to its supremum, clipped above by the last prescribed exponent when present. These inequalities concern counts before the sieve. They produce constant coefficients for each signed calculation.
2. Take a limit point approaching the supremum of the threshold and pass to a subsequence with a single designated label set. This requires a designation working for **all** tails at each point. For any fixed permissible finite tail at the limit, first shrink all its positive exponents slightly to restore the strict cubic inequalities, then pass to the limit using finitely many possible group assignments. Let the shrinkage tend to zero. This argument requires the placement hypothesis for arbitrarily small positive tail exponents. The assignment can depend on the tail. The designation remains fixed.
3. Freeze the residual sieve level at that limit point. With \(j\) prescribed primes and \(r'\) input labels the three load changes are bounded by \(j\eta\) each. The designated scale exponent changes by at most \(2(r'-1)\eta+O(\log L/L)\), since the actual final exponent differs from its simplex value by at most \(6\log L/L\), and the dyadic endpoint costs at most \(\log_X 2\). For primes the scale is supplied independently. Hence a \(2\delta\) margin leaves \(\delta\) in (1) for sufficiently small \(\eta\) and large \(X\). A crossing box can use zero below and the common minimum cutoff and level above, using the contained upper support.
4. For fixed tail length the decreasing order, frozen level, cubic tests and clipped cutoff are half-space restrictions on large modulus slots. At fixed \(\nu\) only boundedly many lengths occur. In the split lower sieve apply the signed lemma separately to each branch, retaining its own coefficient on \(r\). The product input has independent prime intervals and one total endpoint condition, because the actual last label lower bound and \(t\le X\) enforce the projected simplex. The lemma does not require a discrepancy estimate after putting an absolute value at every prescribed prefix.
5. In the model term the prime \(t\) exceeds every admissible modulus. For a labelled product, summing \(1/\varphi(q)\) over multiples of one of its prime factors \(p\) costs \(O(L^2/(p-1))\) since \(\varphi(pv)\ge(p-1)\varphi(v)\). Thus removal of the model coprimality condition costs \(O(X^{-3/25}L^2)\) per input. For fixed \(\delta,\nu\), even a fixed logarithmic power of rectangles preserves arbitrary logarithmic savings for the arithmetic discrepancy.

The application therefore requires no absolute progression estimate and no choice of weights jointly depending on the five convolution variables. The ambient parameters and numerical partitions stay fixed while \(X\) tends to infinity, followed by removal of the small prime cutoff and then the power margins. The analytic estimate alone certifies neither the subsequent sieve optimization nor any effective threshold for \(X\).

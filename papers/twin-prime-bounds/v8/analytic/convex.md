# Uniform signed discrepancy on convex cells

The following uniformity concerns sums of signed errors. Absolute values are taken only after summation over all prescribed divisors in a cell. All constants may depend on the fixed lower cutoff and on the common power margins.

## Statement

Fix \(0<\delta<10^{-5}\), \(0<\sqrt\nu<\delta/100\), a nonnegative integer \(s\) and an integer \(k\ge1\). Let
\[
 q=r\prod_{i=1}^s p_i,\qquad
 X^\nu\le p_i\le X,\qquad
 r\le X^{\sqrt\nu},
\]
where the \(p_i\) are odd primes and \(r\) is odd with all prime factors below \(X^\nu\). Use a product of arbitrary 1-bounded weights on \(r,p_1,\ldots,p_s\) separately. Restrict the exponent tuple \((\log_X p_i)\) to any Boolean combination of at most \(k\) convex subsets of \([\nu,1]^s\). The sets may depend on \(X\). Assume that \(q\le X^{5/8}\) on the support.

For \(c\in\{-2,2\}\) write
\[
 E_q(m;c)=\mathbf1_{m\equiv c\bmod q}-\frac{\mathbf1_{(m,q)=1}}{\varphi(q)}.
\]
Consider either of the following inner sums.

* For \(c=-2\), sum over primes \(m\) in any interval in \([1,X]\).
* For \(c=2\), sum over labelled products \(m\le X\) of four to eight primes in separate intervals in \([X^{3/25},X]\). Designate a fixed nonempty proper subset of the labels for the variable of scale \(N\). There are no weights on these product primes.

For each relevant dyadic scale \(N\), suppose the positions of the \(p_i\) can be partitioned into three groups with products \(d_i\) satisfying
\[
 d_1\le NX^{-\delta},\qquad
 N^2d_2d_3^2\le X^{1-\delta},\qquad
 N^2d_2^5d_3^2\le X^{2-\delta}.
\]
On the prime side require this for \(X^{2\delta}\le N\le X^{1/3+\delta}\). On the product side require it for the dyadic scales of the designated subproduct. The assignment may depend on the scale and the whole tuple. Then the exterior weighted sum of the inner sums of \(E_q(m;c)\) is
\[
 O_{\delta,\nu,s,k,A}(X(\log X)^{-A})
\]
for each fixed \(A>0\), uniformly in the cells and the intervals. The analytic input is [Pascadi, Definition 4.3 and Proposition 4.4](https://arxiv.org/pdf/2505.00653v2), together with classical Siegel–Walfisz estimates and the Weil bound. The proof below spells out the uniformity in the reduction.

## Removing boundary boxes

Use a grid of step \(\Delta=\log_X(1+\eta)\) in every modulus exponent, where \(\eta=(\log X)^{-K}\). It suffices to bound boxes meeting the boundary of a single convex set. Empty sets can be ignored. At a contact point choose a supporting unit normal to the closure, using a normal to the affine hull for sets with empty interior. Charge the box to a coordinate of maximal absolute normal component and its sign.

Fix one charge and one grid box in the other \(s-1\) coordinates. For any two contact points of boxes so charged, their coordinates in the distinguished direction differ by at most \((s-1)\Delta\). Indeed the supporting inequality at one point bounds the signed difference by the sum of the other coordinate differences in absolute value, and the supporting inequality at the other point bounds its negative. Hence only \(O_s(1)\) grid intervals in that direction occur for the given projection. For \(s=0\) no trimming is needed.

Each such interval has reciprocal sum \(O(\eta+X^{-\nu})\) even over integers. Sum over the projected boxes using the bounded prime reciprocal sum on \([X^\nu,X]\) for each other slot. The factor \(r\) costs \(O(\log X)\). At fixed admissible modulus the absolute inner sum is \(O(X\log X/q)\) by elementary counting, the totient bound and bounded labelling multiplicities. Thus all boundary boxes together cost
\[
 O_{s,k,\nu}\big(X\log^2 X\,(\eta+X^{-\nu})\big).
\]
This estimate is independent of the slopes, the number of faces of a polytope, and the volume of the cell.

## The inner sequences

Discard \(m\le X/\log^B X\) by elementary progression bounds, taking \(B>A+10\). For fixed \(q\) there are at most \(s!\) representations, and \(\sum_{q\le X}1/\varphi(q)\ll\log^2 X\). Use dyadic shells \(m\sim Y\) on the rest. On the product side use the labelled factors directly. On the prime side insert \(\Lambda(m)\mathbf1_{P^-(m)\ge z}\) with \(z=Y^{1/(\log\log Y)^3}\), removing higher prime powers and later applying partial summation. To specify the sign of the identity, put \(\mu_0=\mu\mathbf1_{[1,(2Y)^{1/3}]}\) and let \(e\) be the convolution identity. Then \((e-\mu_0*1)^{*3}\) vanishes up to \(2Y\). Convolving with \(\Lambda\) gives on this range
\[
 \Lambda=\sum_{j=1}^3(-1)^{j-1}\binom3j\,\mu_0^{*j}*1^{*(j-1)}*\log.
\]
This also fixes the overall sign in [Maynard, arXiv:2006.07088v1, Lemma 5.3, printed p. 7](https://arxiv.org/pdf/2006.07088), where the displayed sign gives the negative already for order one. Roughness restricts each individual factor.

Partition these at most eight inner variables dyadically and then into relative intervals of width \(\log^{-K'} X\). Discard all boxes meeting an endpoint for the entire product. Summing over the moduli first, each product costs at most
\[
 (\log X)^C\tau(m)^C\big(\tau(m-c)+(\log X)^C\big)
\]
for a fixed \(C\), also after the divisor expansions below. This follows by counting divisors of \(m-c\) on the progression and by the reciprocal totient sum for the model. Every fixed moment has sum \(O(X\log^{C'}X)\) by Hölder and the divisor moments. Cauchy–Schwarz therefore handles both the endpoint strips of length \(O(X\log^{-K'}X)\) and the \(O(\sqrt X\log X)\) prime powers. For an intermediate prime-side variable at scale \(N\), group the other variables into a complementary coefficient, bounded by \(O(\tau(m)^C\log X)\) on every tuple. Discard coefficients exceeding \(\log^H X\) by inserting \(O(\tau(m)^C\log^{1-H}X)\) in this majorant. Use a deterministic choice of the intermediate position so this bound applies to all discarded tuples together. On the product side the two coefficients are bounded by \(8!\).

The single intermediate coefficient after normalization satisfies Siegel–Walfisz uniformly. For the prime-side rough indicator and rough Möbius function use respectively \(1*(\mu s_z)\) and \(\mu*s_z\), where \(s_z\) indicates integers with all prime factors below \(z\), including 1. The terms with smooth divisor exceeding \(D=\sqrt N\) cost at most
\[
 O\left(N\sum_{d>D}s_z(d)/d\right)
 \ll N(\log z)^{O(1)}\exp(-\log D/\log z)
\]
by Rankin's bound. This saves every power of \(\log X\). For smaller divisors use interval counting or Siegel–Walfisz for \(\mu\), and partial summation for a normalized logarithm. For the designated subproduct fix all its prime labels but one and difference prime Siegel–Walfisz estimates for the last interval. Its ambient scale is \(\gg X^{3/25}\) whenever nonempty, and summing the reciprocal masses of the fixed labels costs a bounded factor. On both sides the trivial estimate \(O(N/l+1+N/\varphi(l))\) handles test moduli \(l\) larger than a sufficiently high power of \(\log N\). An extra coprimality condition against \(d'\) costs \(O(N\tau(d')/z)\) by roughness.

## Separation and exceptional ranges

For each retained modulus box choose an admissible representative of the nonzero support at the given \(N\) and freeze its partition. The box is a product of independent intervals. No condition is retained recording how the assignment was found. Attach \(r\) to group three. Unique factorization bounds the multiplicity of any group product by \(s!\). Divide out the fixed bounds and split dyadically, allowing scale \(1/2\) for a singleton 1. The modulus scales change by at most constant factors times \((1+\eta)^s\), with a further \(X^{\sqrt\nu}\) in group three. Thus Pascadi's (4.15) holds at height \(Y\) with \(\epsilon=\delta/200\), and the inner dyadic scales have product comparable to \(Y\). All moduli are odd. Apply Proposition 4.4 with the saving exponent chosen last to cover the fixed powers of \(\log X\) from all the subdivisions and normalizations.

If the prime decomposition has no intermediate variable, all Möbius slots are short and one or two other variables exceed \(X^{1/3+\delta}\). Expand their rough indicators as above, removing smooth divisors larger than \(X^\delta\) by the same Rankin bound and the moment estimate. With \(j=1,2\) long slots, the number of choices for the short factors and retained divisors is \(O(X^{(2(6-j)+j)\delta})\). Fix them, invert their product into the residue if coprime and otherwise use zero discrepancy. On the independent remaining intervals the discrepancy is \(O(1+\tau(q)/\varphi(q))\) for a single variable and \(O(q^{1/2+o(1)})\) for two. For the latter, complete periods cancel. On nonzero frequencies \(h,k\), Fourier inversion gives a Kloosterman sum minus a product of Ramanujan sums divided by \(\varphi(q)\). The Weil bound and \(\sum_{1\le h\le q}(h,q)/h\ll\tau(q)\log(2q)\) give the result, since normalized interval coefficients decay as the reciprocal of the least absolute frequency. The kernel vanishes on the axes. Partial summation permits a logarithm. Summing over \(q\le X^{5/8}\) costs at most \(X^{15/16+11\delta+o(1)}\), completing the proof.

## Scope

Each ordered large-prime support at fixed length and affine cutoff is convex in the prime exponents, including when its level is affine in the prescribed coordinates. The two branches of the combined lower weight are separate products with a coefficient on the small divisor. Thus the result applies on each branch with a common power margin, even for a vanishing-volume cell. It permits a fixed power of \(\log X\) such signed sums by increasing \(A\). Arbitrary bounded functions of the entire prescribed tuple need not separate and are outside this statement. The uniformity is for the arithmetic discrepancy alone. In particular the small-prime limit, the controlled removal of power margins, and the model on labelled product sections still require their own arguments.

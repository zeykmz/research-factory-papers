# The distribution step for a weighted twin-prime sieve

**Analytic supplement · 27 December 2026 · Unrefereed**

The weighted argument in the accompanying numerical note uses a sieve after fixing up to three prime factors of the shifted integer. The critical issue is that a weight on the remaining divisors need not be a linear sieve weight on the full modulus. We give a direct reduction to explicit convolution and factorization estimates. We also construct the small-prime weights and prove the main-term comparison for the truncated large-prime sieve.

The main external analytic inputs are [P, Propositions 4.4, 5.2, 5.5], with the numbering of the version in the references. We use these statements as inputs, along with classical prime number theorems, Bombieri–Vinogradov, Siegel–Walfisz for the Möbius function and the classical Weil bound for Kloosterman sums. This supplement addresses the application of those results. The proofs of the external estimates and the integer quadrature in the accompanying note require separate verification.

## 1. What has to be estimated

Let \(X\) be the large parameter, \(a=1/8,\ h=1/1000,\ b=55/200\). For an odd prime \(p\) set \(n=p+2\). In decreasing order fix prime divisors \(p_i=X^{t_i}\) of \(n\) and put \(P=\prod_{i\le j}p_i,\ \sigma=\sum_{i\le j}t_i\). After extraction, sieve \(n/P\) by odd primes less than \(X^y\), where \(y\le t_j\). Write \(S_j(y)\) for the resulting count at a fixed prefix. Equality at the last prime is allowed because the sifting inequality is strict. Terms with squares of primes at least \(X^h\) cost \(O_h(X^{1-h})\) in the original counts and their Buchstab expansions.

Let \(F,f\) denote the functions as normalized in the note, so \(F(s)=2/s\) on \([1,3]\) and \(f(s)=0\) on \([1,2]\). For each interior rectangle of prefix exponents, the needed main term divided by
\[
 \Pi_2(X)=2X(\log X)^{-2}\prod_{\ell>2}
 \left(1-\frac{1}{(\ell-1)^2}\right)
\]
is bounded in the appropriate direction by the integral of
\[
 \frac{1}{y}\,\mathcal F_j\!\left(\frac{J-\sigma}{y}\right)
 \prod_{i\le j}\frac{dt_i}{t_i},\qquad
 \mathcal F_0=\mathcal F_2=F,\quad
 \mathcal F_1=\mathcal F_3=f.
\]
The product in \(\Pi_2\) runs over odd primes. The upper bounds occur for even \(j\), the lower bounds for odd \(j\). Here \(y=h\) for \(j<3\), and \(y=t_3\) for \(j=3\). The empty prefix uses \(J=.49\) by Bombieri–Vinogradov. For \(j=1,2\) use \(J=T(t_1)\), and at \(j=3\) use \(J=H(t_1,t_2,t_3)\) as in the note, always approached from below. A lower term with \(J-\sigma\le 2y\) can use zero. The estimates are for a sum over the prefixes, with the sieve remainders summed with their signs.

For a positive amount of slack, freeze the total level exponent \(J_0\) strictly below the infimum of \(J\) on the rectangle. Put \(d=J_0-\sup\sigma\) for the exponent of the large-prime tail level. Work inside the regions where \(d>y\) for an upper bound and \(d>2y\) for a nonzero lower bound. The limiting formula follows by refinement and removal of slack.

## 2. Main terms for the split sieve

**Small primes.** Fix \(\nu<h\), to be made small in terms of the slack. Give every odd prime \(\ell\) the independent divisibility probability \(g_\ell=1/(\ell-1)\). In the following model calculations each squarefree divisor has probability \(\prod_{\ell\mid d'}g_\ell\).

Partition the odd primes below \(X^\nu\) into bands
\[
 X^{\nu/2^{i+1}}\le\ell<X^{\nu/2^i}\qquad(i=0,1,\ldots).
\]
Omit empty bands. Choose an even \(L\) within 2 below \(1/(4\sqrt{\nu})\). In band \(i\), truncate inclusion-exclusion at \(L+2i\) and \(L+2i+1\) factors to obtain upper and lower sums \(U_i,L_i\). An upper sum for the product of the indicators is \(U_s=\prod_i U_i\). A lower sum is
\[
 L_s=U_s-\sum_i (U_i-L_i)\prod_{j\ne i}U_j .
\]
Indeed each upper sum dominates the corresponding nonnegative indicator, and telescoping the product bounds its total excess by the displayed correction. The correction terms have disjoint divisor supports, since only one band exceeds its even cutoff. Every coefficient has modulus at most one. The supported divisors are at most \(X^{(2L+6)\nu}\le X^{\sqrt{\nu}}\) for sufficiently small \(\nu\).

Mertens' theorem bounds \(\sum_{i\text{th band}}g_\ell\) by an absolute constant \(C\), including the last nonempty bands. The local survival probability is at least \(e^{-2C}\) since \(g_\ell\le1/2\). The expected local gap \(U_i-L_i\) is at most \(C^{L+2i+1}/(L+2i+1)!\). Dividing by the local survival probability and summing over \(i\) gives \(o_{\nu\to0}(1)\), uniformly in \(X\). By independence, both small-prime sums therefore have expectation \(V_s(1+o_{\nu\to0}(1))\), where \(V_s=\prod_{2<\ell<X^\nu}(1-g_\ell)\).

**Large primes.** Sieve \(X^\nu\le\ell<X^y\) at level \(X^d\). Recursively define the upper sum by starting from 1 and subtracting the lower sums after extracting a prime with exponent \(t\le d/3\) in this range. For the lower sum subtract the upper sums over the whole range. Each extraction changes \((d,y)\) to \((d-t,t)\), and contributes the condition \(\ell\mid n\). These are pointwise bounds by the decomposition according to the least divisor in the range. Each term has strictly decreasing prime factors. The upper rule is used when \(d\ge y\) and the lower rule when \(d\ge2y\), conditions preserved by the recursion. The supports satisfy [P, Definition 5.1] with the cubic condition at odd positions for the upper sum and at even positions for the lower sum. The extra first-prime square bound for a lower sum follows from \(2y\le d\).

For fixed \(\nu\), the depth is bounded by \(1+d/\nu\). Mertens' theorem or partial summation at each depth gives the limiting model expectations
\[
 U(d,y)=1-\int_\nu^{\min(y,d/3)}L(d-t,t)\frac{dt}{t},\qquad
 L(d,y)=1-\int_\nu^y U(d-t,t)\frac{dt}{t},
\]
where an empty interval contributes zero. The letter \(L\) with two arguments here denotes the limiting lower expectation. The convergence also holds with the prefix variables included in the integrals. At fixed depth the domains have piecewise linear boundaries of measure zero, and each prime measure converges on the compact range of exponents bounded below by \(\nu\).

The comparison functions
\[
 U_*(d,y)=\frac{\nu}{y}e^\gamma F(d/y),\qquad
 L_*(d,y)=\frac{\nu}{y}e^\gamma f(d/y)
\]
satisfy the same integral equations with initial values \(U_*(d,\nu)\ge1\) and \(L_*(d,\nu)\le1\) on their respective domains. This follows by differentiation in \(y\), with zero upper derivative for \(y>d/3\). The inequalities for the initial values follow from \(f(s)\le e^{-\gamma}\le F(s)\) on \(s\ge1\). For completeness, monotonicity and the common limit follow from the equations in §5 of the note. To identify the limit, put \(\omega=(F+f)/2\) on \([1,\infty)\), extended by zero below 1. Then \(s\omega(s)=1\) on \([1,2]\), and \((s\omega(s))'=\omega(s-1)\) for \(s>2\). Its Laplace transform \(W(v)\) satisfies
\[
 -v W'(v)=e^{-v}(1+W(v)),\qquad
 \log(1+W(v))=\int_v^\infty e^{-r}\frac{dr}{r}.
\]
The expansion at zero gives \(\lim_{v\downarrow0}vW(v)=e^{-\gamma}\), equal to the common limit. Induction on the recursion depth, using the decrease in \(d\) by at least \(\nu\), gives \(U\le U_*\) and \(L\ge L_*\).

Combine the two prime ranges by \(U_s U_l\) above and \(U_s L_l+L_s U_l-U_s U_l\) below, where the subscript \(l\) denotes the large-prime sums. The expected extra loss below is at most \(\mathbb E(U_s-L_s)\mathbb E U_l\). Since \(U_*\ll\nu/y\) and \(V_s\sim 2C_2 e^{-\gamma}/(\nu\log X)\), the normalized loss goes to zero with \(\nu\). Here \(C_2\) is the product in \(\Pi_2\). This proves the required main-term comparison without using an asymptotic formula for weights on a prime set varying with \(X\). The factors for the prefix are \(1/\varphi(P)\), giving the product of logarithmic measures in §1.

## 3. The modulus and its factorization

Write \(q=P\cdot e\cdot r\), with \(e\) denoting the large-prime tail divisor and \(r\) the small-prime divisor. Except for the empty prefix treated by Bombieri–Vinogradov, the following two cases suffice.

**Unswitched case.** Set \(t=t_1,\ u=t_2,\ v=t_3\) when these coordinates occur. We need
\[
 \sum_{k<i}t_k+2t_i<J \qquad (1\le i\le j).
\]
The first inequality holds because \(t\le b<2/7\) and \(J\ge T(t)\). For \(i=2\), the weight \(g>0\) enforces the following upper endpoints for \(u\) in the six successive positive bins of \(t\) in the note.
\[
 .155,\quad .180,\quad .200,\quad .180,\quad .155,\quad .125 .
\]
For \(t<a\) one just uses \(u<t<a\). For \(t\le1/4\) the desired \(t+2u<T(t)\) is equivalent to \(t+4u<1\). For \(t>1/4\) it is equivalent to \(5t+4u<2\). Both follow directly from the endpoints, including \(u<t\), with possible limiting equality only at \(t=u=.200\). For \(i=3\) a nonzero lower bound already requires \(t+u+3v<J\). The region \(t+4u>1\) that obstructs factorization for some other choices of sieve weights is thus absent here. This also checks the obstruction discussed by Kim [K, window lemma] without relying on any numerical claims in that draft.

On compact interior rectangles we maintain these strict inequalities with \(J_0\) in place of \(J\). The ordered prime factors of \(Pe\) then belong to the support \(\mathcal D^{\mathrm{well}}(X^{J_0})\) of [P, (5.1)]. Indeed, this support requires the previous product times the square of the current prime to be at most the level at each position. For positions in the tail use \(\mathcal D^\pm(X^d)\subseteq\mathcal D^{\mathrm{well}}(X^d)\) and \(\sigma+d\le J_0\). Every tail prime is smaller than the final prefix prime.

It matters that [P, Proposition 5.5] applies to the square conditions alone. For example, \(t=.245,\ u=.175\) has \(g>0,\ 2t<T(t),\ t+2u<T(t)\) but \(3t>T(t)\) and \(t+3u>T(t)\). Here neither of the two cubic supports holds on the full product. We use [P, Proposition 4.4] directly after factorization.

Choose \(0<\delta<10^{-5}\) sufficiently small in terms of all the strict margins. On each rectangle with \(j=1,2\), or \(j=3,\ t>1/4\), take \(J_0\le T(t)-2\delta\). For \(j=3,\ t\le1/4\), the function in [P, (5.8)] dominates \(J_0+2\delta\) upon reducing \(\delta\) as necessary. To see this, the terms \(T(t),T(t+u),T(t+u+v)\) are present without further conditions. The two conditional terms in \(H\) use strict inequalities and we stay off their boundary planes. The term \(\min((5-3v)/8,1-2u)\) is needed only when it strictly exceeds \(T(t)=(1+t)/2\). On a compact rectangle where that gain is bounded away from zero, replacing \(1-2u\) by \(1-2u-2\delta\) leaves a gain of at least \(2\delta\), as required by [P]. Subdivision at ties or a further arbitrarily small loss suffices. Thus for each
\[
 X^{2\delta}\le N\le X^{1/3+\delta},
\]
[P, Proposition 5.5] supplies a factorization \(Pe=d_1d_2d_3\) with
\[
 d_1\le NX^{-\delta},\qquad N^2d_2d_3^2\le X^{1-\delta},\qquad
 N^2d_2^5d_3^2\le X^{2-\delta}.
\]

**Switched case.** There is no prefix and we use the upper support \(\mathcal D^+(X^{3/5-50\delta})\). Exactly the same factorization inequalities follow from [P, Proposition 5.2]. If \(e=1\), take all \(d_i=1\).

**Separation into convolution sums.** Let \(\sqrt{\nu}<\delta/100\). For fixed \(\nu\) there are \(O_\nu(1)\) prime variables in \(Pe\). Partition their ranges into intervals of ratio \(1+\eta\) where \(\eta=(\log X)^{-K}\). For a prescribed logarithmic saving choose \(K\) large enough. The inequalities defining each weight, including ordering, bin assignment, cubic cutoffs and the largest prime of \(e\) being below \(X^y\), are constant on every box avoiding the corresponding equalities. This includes the moving cutoff \(X^y=p_3\). Boxes meeting an equality cost
\[
 O_\nu\bigl(X(\log X)^2(\eta+X^{-\nu})\bigr)
\]
in absolute progression and model sums. Indeed \(q<X^{5/8}\) by the fixed slack, hence both sums at modulus \(q\) are \(O(X\log X/q)\), also for labeled products of bounded multiplicity. Fixing all other variables, one prime of size at least \(X^\nu\) is restricted to an interval of relative length \(O_\nu(\eta)\). Its reciprocal sum even over all integers is \(O_\nu(\eta+X^{-\nu})\). The other prime reciprocal sums are \(O_\nu(1)\) each and the \(r\) sum costs \(O(\log X)\).

Fix \(N\) and one interior box. For any representative tuple of primes in the box assign its prime positions to three groups by the factorization above. Use the same positions throughout the box. Each group's product changes by a factor \(1+o(1)\). Attach \(r\) to the third group. All remaining choices in the three groups are independent. On collecting by products \(q_i\), each of the three coefficient sequences is bounded by a constant depending on \(\nu\), by unique prime factorization and the disjoint prime ranges of \(r\) and \(Pe\). All moduli are odd. Dividing out these constants and using dyadic pieces \(q_i\sim Q_i\) gives the required three sequences. A singleton containing 1 uses a scale comparable with 1.

For a dyadic shell with \(X/(\log X)^B\ll Y\le X\), set \(\epsilon=\delta/200\). For sufficiently large \(X\) the bound on \(r\) and the power margins imply
\[
 Q_1\le NY^{-\epsilon},\qquad N^2Q_2Q_3^2\le Y^{1-15\epsilon},\qquad
 N^2Q_2^5Q_3^2\le Y^{2-40\epsilon}.
\]
These are [P, (4.15)]. The assignment may depend on \(N\). The number of modulus boxes is a fixed power of \(\log X\) once \(K,\nu\) are fixed.

## 4. Prime variables in the unswitched sum

For a fixed \(c=\pm2\), put
\[
 E_q(w;c)=1_{w\equiv c\bmod q}-\frac{1_{(w,q)=1}}{\varphi(q)}.
\]
We first take \(c=-2\). The aim is to save arbitrary fixed powers of \(\log X\) in the signed sum of \(E_q(w;c)\) for prime \(w\), averaged over the modulus coefficients of §3. For \(w\le X/(\log X)^B\), elementary progression bounds suffice on taking \(B\) sufficiently large. Indeed \(q<X^{5/8}\), and for each \(q\) the multiplicity in the original sum is \(O_\nu(1)\) by unique factorization. Work on the remaining dyadic shells \(w\sim Y\), allowing restriction to any subinterval for partial summation. Prime \(w\) then exceeds \(q\), so the model term is exactly \(1/\varphi(q)\).

Use the von Mangoldt weight \(\Lambda(w)\) restricted to \(P^-(w)\ge z_0=Y^{1/(\log\log Y)^3}\) on this shell. At primes this is \(\log w\). Remove higher prime powers by the divisor bound below. Use the threefold Heath-Brown identity as in [M, Lemma 5.3]. Concretely, with \(\mu_0=\mu\,1_{[1,(2Y)^{1/3}]}\) and \(*\) denoting Dirichlet convolution, it reads
\[
 \Lambda=\sum_{k=1}^3(-1)^{k-1}\binom3k
 \mu_0^{*k}*1^{*(k-1)}*\log
 \qquad (w\le 2Y).
\]
Indeed the third convolution power of the difference between the convolution identity and \(\mu_0*1\) vanishes up to \(2Y\). Impose roughness on each factor separately and give 1 least prime factor \(+\infty\).

**Auxiliary truncations.** Use dyadic ranges and then relative intervals of width \((\log X)^{-K'}\) for the at most six variables. In each dyadic range keep its original scale, making further interval restrictions part of the coefficients. Remove product-endpoint boxes before separating the modulus coefficients. For fixed product \(w\) the absolute cost is bounded by
\[
 (\log X)^{O(1)}\tau(w)^{O(1)}\bigl(\tau(w+2)+(\log X)^{O(1)}\bigr).
\]
This follows by counting factorizations, observing \(q\mid w+2\) on the progression, and summing reciprocal totients for the model. The same bound with fixed larger exponents allows additional divisor expansions. Its second moment over \(w\le 3X\) is \(O(X(\log X)^{O(1)})\) by Cauchy–Schwarz and the fixed moments of the divisor function. A strip of length \(O(X(\log X)^{-K'})\) therefore gives arbitrary logarithmic saving for large enough \(K'\). The same argument removes the \(O(X^{1/2}\log X)\) higher prime powers. After these steps no product interval constraint links different variables in a box.

**Intermediate size.** Suppose a dyadic factor has scale \(N\) in the factorization range of §3. Keep this factor \(n\) alone, and group the other factors by their product \(m\sim M\), so \(MN\asymp Y\). The coefficient \(\beta_m\) after grouping is bounded by a fixed power of \(\tau(m)\) times \(O(\log X)\). Truncate at a sufficiently high power of \(\log X\). For any tuple affected, the same untruncated majorant with \(\tau(w)\) in place of \(\tau(m)\) exceeds this threshold. In the preceding absolute cost bound insert that majorant divided by the threshold, and use fixed moments again. This truncation can be estimated over the union of boxes, since the original tuples have bounded overlap. Normalize the remaining \(\beta_m\) and the single coefficient \(\alpha_n\) to be 1-bounded by division by logarithmic powers.

We verify [P, Definition 4.3] for \(\alpha_n\), uniformly in the interval restriction. This coefficient is the rough indicator, the rough Möbius function or the rough indicator times a normalized logarithm. For any additional condition \((n,d')=1\), the excluded terms cost \(O(\tau(d')N/z_0)\), since their prime divisor in common with \(d'\) is at least \(z_0\). For a test modulus \(l>(\log N)^{2A+4}\), the trivial bound \(O(N/l+1+N/\varphi(l))\) suffices for saving \((\log N)^A\). For smaller \(l\), write \(s(k)=1_{P^+(k)<z_0}\), including \(s(1)=1\). The rough indicator equals \(1*(\mu s)\) and the rough Möbius function equals \(\mu*s\), by the Euler factors. In either convolution the smooth divisor \(k>\sqrt N\) contributes negligibly by
\[
 \sum_{k>\sqrt N}\frac{s(k)}k
 \ll (\log z_0)^{O(1)}\exp\left(-\frac{\log N}{2\log z_0}\right).
\]
Indeed Rankin's inequality uses exponent \(1/\log z_0\), and the corresponding Euler product is bounded by a fixed power of \(\log z_0\) by Mertens' theorem. For \(k\le\sqrt N\) nonunits modulo \(l\) contribute zero discrepancy. Apply plain interval counts or Siegel–Walfisz for \(\mu\) at scale \(N/k\) for units, summing with \(\sum_{k\le\sqrt N}1/k\ll\log N\). Partial summation allows the logarithm. This gives every required saving with the allowed divisor loss in \(d'\).

Now [P, Proposition 4.4] applies to the two normalized sequences and the three modulus sequences of §3, with \(q=q_1q_2q_3\) and fixed signed residue \(-2\). It saves arbitrary powers of \(\log Y\) on the scale \(Y\) in the weighted sum of \(E_q(mn;-2)\). Choose the saving last to absorb normalizations and the fixed powers of \(\log X\) counting all subdivisions.

**One or two long variables.** If there is no intermediate scale, all Möbius factors have scale \(<X^{2\delta}\), by their cutoff. One or two of the other factors must have scale \(>X^{1/3+\delta}\), since their product together with the remaining factors is comparable to \(Y\). We give the estimate directly to cover both signs of the residue, avoiding any convention on positive residues in [M, §4].

Expand the rough indicator on each long variable as \(1*(\mu s)\), truncating the smooth divisor at \(X^\delta\). The discarded products \(w\le 3X\) are divisible by a smooth \(k>X^\delta\). Their cardinality is at most
\[
 3X\sum_{k>X^\delta}\frac{s(k)}k
 \ll X(\log z_0)^{O(1)}\exp\left(-\frac{\delta\log X}{\log z_0}\right).
\]
This saves arbitrary logarithmic powers even after applying Cauchy–Schwarz with the preceding divisor bound. Fix the short variables and the retained smooth divisors. Their product \(B_0\) is \(O(X^{11\delta})\), and the number of choices is also \(O(X^{11\delta})\). All free variables now range over independent integer intervals. A single logarithmic weight can be removed by partial summation with \(O(\log X)\) loss.

For \((B_0,q)>1\) both terms of \(E_q\) vanish. Otherwise, absorb the inverse of \(B_0\) into the reduced residue. With one free variable the discrepancy on any interval is \(O(1+\tau(q)/\varphi(q))\) by Möbius inversion. With two free variables, for every reduced residue \(c'\) and intervals \(I_1,I_2\),
\[
 \left|\sum_{l_1\in I_1,\ l_2\in I_2} E_q(l_1l_2;c')\right|
 \ll q^{1/2}\tau(q)^{O(1)}\log^2(2q).
\]
For clarity, each complete period in either variable gives zero. For the remaining intervals use finite Fourier inversion modulo \(q\). The transform of the discrepancy kernel vanishes on either coordinate axis. For nonzero frequencies \(h,k\) it equals a Kloosterman sum minus the product of two Ramanujan sums divided by \(\varphi(q)\), up to the choice of Fourier sign. Its absolute value is at most
\[
 \tau(q)q^{1/2}(h,k,q)^{1/2}
 +\frac{(h,q)(k,q)}{\varphi(q)}
\]
by the Weil bound and the Ramanujan sum formula. The normalized interval coefficients are \(O(1/|h|)\) for least absolute representatives \(0<|h|\le q/2\). Summing uses \(\sum_{1\le h\le q}(h,q)/h\ll \tau(q)\log(2q)\), proving the assertion.

Summing absolutely for \(q<X^{5/8}\), including the short factors and the subdivisions, now costs at most \(X^{15/16+11\delta+o(1)}\), a power saving. This finishes the prime estimate by partial summation on each shell. The argument in this paragraph needs no special factorization of the moduli.

## 5. Switching to full products

For each contributing profile of \(4\le r\le7\) prime factors use labeled products \(W=p_1\cdots p_r\) in the prescribed bins. The deficit \(D\) is positive only if at least three factors have positive weight. Choose one such prime as the single variable \(n\). Its scale is between constant multiples of \(X^{1/8}\) and \(X^{.275}\). First discard \(W\le X/(\log X)^B\), at cost \(O_r(X/(\log X)^B)\) in the unsieved count by bounded multiplicity. Divide the remaining range into shells \(W\sim Y\), trim interval boxes at product endpoints as in §4, and put \(m=W/n\). The complementary coefficient counts ordered prime products and is at most \((r-1)!\). In the absolute endpoint error estimate replace \(\tau(w+2)\) by \(\tau(w-2)\).

Sieve the odd integer \(W-2\) by odd primes below \(X^{.21}\) using the upper weights of §2 at large-prime level \(X^{3/5-50\delta}\). The retained prime shifts all exceed the sifting cutoff for large \(X\). Apply §3 in the switched case and [P, Proposition 4.4] with \(c=2\). Here \(N\) is in the required range and the prime coefficient has \(P^-(n)>z_0\). Its Siegel–Walfisz property follows by the prime number theorem in progressions for logarithmic moduli, the trivial estimate for larger ones and the same extra coprimality bound as in §4.

Replacing the coprime model by the full mass times \(1/\varphi(q)\) has negligible cost. For each prime \(\ell\mid W\),
\[
 \sum_{\substack{q\le X\\\ell\mid q}}\frac{1}{\varphi(q)}
 \ll \frac{(\log X)^2}{\ell}
\]
by \(\varphi(\ell k)\ge(\ell-1)\varphi(k)\). There are at most seven such primes and all exceed or equal \(X^{1/8}\).

The number of labeled products without the shifted primality restriction is \((I+o(1))X/\log X\), where \(I\) is the section integral of the note. Indeed let \(m'\) be the product of the first \(r-1\) primes, and \(\xi=\log(X/m')/\log X\). If \(\xi\) stays inside the last bin a fixed distance from its endpoints, the last prime count is \((1+o(1))X/(m'\xi\log X)\). If \(\xi\) is below the bin there is no contribution, and if it exceeds the upper endpoint by a fixed distance there is a power saving. In arbitrarily thin boundary strips use the bound \(O(X/(m'\log X))\) when a last prime can occur. The reciprocal prime measures for the first \(r-1\) variables converge to the stated logarithmic measures and the strips have limiting measure tending to zero. This argument gives an additive error even if \(I=0\).

The upper sieve argument \((3/5-50\delta)/.21\) is between 1 and 3. Hence the limiting upper factor after normalization by \(\Pi_2(X)\) is \(2/(3/5)=10/3\). Division by the factorials of the bin multiplicities is exact on squarefree products. Repetitions in the labeled majorant can only increase it. Multiplication by \(D/7\) and summation give precisely the bound \(S\) in the note.

## 6. Limit passage and scope

For the empty prefix the full divisor support lies below \(X^{.49+\sqrt\nu}\), so Bombieri–Vinogradov suffices. For the positive pair contribution any omitted boundary strips can be treated by an upper sieve at total large-prime level \(X^{.47}\). In fact \(t+u\le.43\) on \(g>0\), leaving a tail exponent at least \(.04\) for the cutoff \(h=.001\). The prefix multiplicity per modulus is bounded in terms of \(h\). Bombieri–Vinogradov therefore gives the desired bound on each strip by a constant times its logarithmic measure in the limit. Negative terms may be omitted on the strips. No uncancelled positive boundary term remains.

Take \(X\) to infinity for fixed rectangles, slack, \(\delta\) and \(\nu\). Then send \(\nu\) to zero, and remove \(\delta\), the level slack and the boundaries by refinement. The integrands are bounded because the smallest allowed exponent is \(h>0\), and \(f\) vanishes continuously at 2. This proves the distribution and switching implications used by the note, relative to the stated external estimates. Numerical comparisons with other work, priority, and the proofs of those estimates are outside this reduction. It yields only an upper bound on the count of twin primes.

## References

- [P] A. Pascadi, [On the exponents of distribution of primes and smooth numbers](https://arxiv.org/pdf/2505.00653v2), arXiv:2505.00653v2, §§4–5, especially Definition 4.3 and Propositions 4.4, 5.2, 5.5.
- [M] J. Maynard, [Primes in arithmetic progressions to large moduli II. Well-factorable estimates](https://arxiv.org/pdf/2006.07088v1), arXiv:2006.07088v1, §§4–5, for the prime decomposition and comparison with the complementary ranges.
- [K] J. Kim, [A well-factorability gap in the twin-prime upper-bound sieve of Lichtman, and a repair](https://github.com/jerryckim16/twin-primes/blob/main/papers/twin-upper-f8/main.tex), working draft v0.1, 15 December 2026, for context on the obstruction.

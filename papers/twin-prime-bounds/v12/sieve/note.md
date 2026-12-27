# A finite-depth proof of the split sieve and a stronger localization estimate

We give a two-sided estimate for the continuous tails, including explicit control at the lower endpoint of the sifting range. We also show that any fixed power of the logarithm is permissible for the geometric complexity of the region. The analytic input concerning progressions is the signed discrepancy estimate stated below. We do not reprove it here.

## Statements and quantifiers

Use the normalization
\[
 C_2=\prod_{p>2}(1-(p-1)^{-2}),\qquad
 \Pi_2(X)=2C_2 X/(\log X)^2.
\]
Fix \(h=.001,\ \lambda=.120\), a nonnegative integer \(j\), and \(0<\delta<10^{-5}\). Retain only \(X/\log^6 X<m\le X\). For \(c=-2\) the inputs \(m\) are odd primes. For \(c=2\) they are labelled products of \(r\) primes at least \(X^\lambda\), with \(4\le r\le8\) fixed. Repetitions are allowed. The free product coordinates \(b_i\) are the exponents to base \(X\) of the first \(r-1\) labels. Put
\[
 b_r^*=1-\sum_{i<r}b_i,\qquad
 d\mu=\frac{db_1\cdots db_{r-1}}{b_r^*\prod_{i<r}b_i}
\]
on the domain where \(b_1,\ldots,b_{r-1},b_r^*\ge\lambda\). On primes the product domain is a point of mass one. The last actual exponent differs from \(b_r^*\) by at most \(6\log\log X/\log X\).

Choose \(j\) distinct prime divisors of \(m-c\) with exponents \(1\ge t_1>\cdots>t_j\ge h\), product \(P\), and measure \(d\tau=\prod_i dt_i/t_i\). The empty list has product and mass one. Let \(D\) be the number of free coordinates \(\xi=(t,b)\). Let \(E\) be the coordinate domain cut by a Boolean combination of at most \(k\) convex sets. On \(E\), let \(w,y,d\) be Lipschitz with constant at most \(L\) in the maximum norm, with \(0\le w\le1,\ h\le y\le1,\ 0<d\le1\), and \(y\le t_j\) if \(j>0\). Write \(Z_X\) for the sum of \(w(\xi)\) over inputs and lists in \(E\) for which \((m-c)/P\) has no prime factor below \(X^{y(\xi)}\). This cofactor is odd.

For strictly decreasing positive exponents \(s_i<y\), define the upper support by \(\sum_{i<l}s_i+3s_l\le d\) at odd \(l\), and the lower support by the same tests at even \(l\). Include the empty list. For sign \(+\) require \(d\ge y\) and the upper support. For sign \(-\) require \(d\ge2y\) and **both** supports. For each required finite tail at each point of \(E\) require a partition of the prescribed and tail positions into three groups with sums \(a_i\) satisfying
\[
 a_1\le n-2\delta,\qquad
 2n+a_2+2a_3\le1-2\delta,\qquad
 2n+5a_2+2a_3\le2-2\delta.
\]
On primes this must hold for all \(2\delta\le n\le1/3+\delta\). On products one nonempty proper subset of the labels at the point must serve **every** required tail there, with \(n\) its exponent sum using \(b_r^*\). Only the partition may vary with the tail. No lower truncation is imposed on the positive exponents in this placement assumption.

Let \(F(s)=2/s\) for \(1\le s\le3\), \(f(s)=0\) for \(s\le2\), with \((sF)'=f(s-1)\) and \((sf)'=F(s-1)\) beyond the indicated intervals. Write \(\Phi_+(d,y)=F(d/y)/y\), \(\Phi_-(d,y)=f(d/y)/y\).

**Localization theorem.** Fix \(0<\sqrt\nu<\delta/100\). Let \(\rho\) be as in the small-prime argument below. With sufficiently small \(\eta>0\) depending only on the fixed margins and dimensions, for either permitted sign \(\sigma=\pm1\) and every fixed \(A>0\),
\[
 \begin{split}
 \sigma\left(\frac{Z_X}{\Pi_2(X)}-
       \int_E w\Phi_\sigma(d,y)\,d\tau\,d\mu\right)
 &\le C_{h,j,r}\{\rho e^\rho+(1+k+L)\eta\}\\
 &\quad+O_{\delta,\nu,h,j,r}(1/\log X)
      +O_{\delta,\nu,h,j,r,A}(\eta^{-D}(\log X)^{-A}).
 \end{split}
\]
In particular if \(k+L=O((\log X)^B)\) for fixed \(B\ge0\), take \(\eta=(\log X)^{-B-1}\) and \(A>D(B+1)+1\). The positive part of the signed difference tends to zero, first taking the upper limit in \(X\), then sending \(\nu\) to zero. The regions and functions may move. This improves the mesh error in v9. It does not give a two-sided estimate for the sifted arithmetic counts.

**Arithmetic input.** We use the following form of the v8 signed discrepancy theorem, which in turn uses [Pascadi, Definition 4.3 and Proposition 4.4](https://arxiv.org/pdf/2505.00653v2). Fix \(\nu,\delta\), a number of large positions, and a bounded number of convex cuts on their exponents in \([\nu,1]\). The modulus \(q\le X^{5/8}\) is their odd prime product times an odd divisor at most \(X^{\sqrt\nu}\) supported below \(X^\nu\). Coefficients are separate 1-bounded functions of the small divisor and each large prime. Use one interval for prime inputs, or separate prime intervals for the labels with the product endpoints above. Suppose the three partition tests with \(\delta\) in place of \(2\delta\) hold for each relevant scale \(n=\log_X N\). On products use one designated subset throughout the application, and on primes the scale range above. Then the sum of
\[
 \mathbf{1}_{m\equiv c\bmod q}
 -\mathbf{1}_{(m,q)=1}/\varphi(q)
\]
over these moduli and inputs with those coefficients is \(O_A(X/(\log X)^A)\) for every fixed \(A\), uniformly in the cuts and intervals. Dependence on the fixed parameters is allowed. For products impose the same strict lower cutoff \(X/(\log X)^6<m\) as in the definition of \(Z_X\). This estimate controls signed sums only.

## The small primes and two false lower bounds

For each odd prime \(p<X^\nu\) put it in the unique band
\([X^{\nu/2^{i+1}},X^{\nu/2^i})\), \(i\ge0\). Only finitely many bands are occupied at a fixed height. Set \(m_i=m_0+2i\) with \(m_0=2\lfloor1/(8\sqrt\nu)\rfloor\). On \(z\) hits in a band the alternating inclusion-exclusion sum through \(m_i\) is \(U_i\), and through \(m_i+1\) is \(L_i\). When \(z=0\) both are one. Otherwise the two values are \(\binom{z-1}{m_i}\) and \(-\binom{z-1}{m_i+1}\), interpreting out-of-range binomials as zero. In particular \(U_i\ge0\).

Put
\[
 U_s=\prod_i U_i,\quad
 G_s=\sum_i(U_i-L_i)\prod_{l\ne i}U_l,\quad L_s=U_s-G_s.
\]
If any band is hit, its summand in \(G_s\) is at least \(U_s\). Otherwise \(U_s=L_s=1\). Thus \(L_s\le I_s\le U_s\) for survival \(I_s\). For a selected small-prime set \(C\) put \(e(C)=\sum_i(|C_i|-m_i)_+\). The coefficient in \(U_s\) is \((-1)^{|C|}\mathbf{1}_{e(C)=0}\), while \(-G_s\) has coefficient \((-1)^{|C|}\mathbf{1}_{e(C)=1}\). Each excess set has just one offending band. The divisor exponent is at most
\[
 \nu\left(\sum_{i\ge0}(m_0+2i)2^{-i}+1\right)
 =(2m_0+5)\nu\le\sqrt\nu.
\]

For primes with exponents in \([\nu,y)\), take signed divisor sums \(U_l,L_l\) on the upper and lower supports. The signs are \((-1)^{\text{length}}\). In the exact survival identity, subtract once for each hit prime with exponent \(s\) the indicator of no smaller hit. For the upper sum omit \(3s>d\) and replace the indicator by the lower sum at \((d-s,s)\). For the lower sum subtract for all hits and use the upper sum at \((d-s,s)\). The child domains follow respectively from \(3s\le d\) and \(2s\le d\). Induction gives \(L_l\le I_l\le U_l\), and expanding gives exactly the stated parity tests. At every position the preceding sum plus twice the entry is at most \(d\), by the current cubic test or the preceding one and order. For the first lower entry use \(2y\le d\). Hence a tail of length \(l\ge1\) has \((l+1)\nu\le d\).

For the upper bound use \(U_s U_l\). For the lower use
\[
 U_sL_l-G_sU_l \le U_s I_l-G_s I_l=L_sI_l\le I_sI_l.
\]
The first inequality uses \(U_s,G_s\ge0\). The lower branches are disjoint and separate. They use the lower tail with zero excess and the upper tail with exactly one excess, both with the sign given by the parity of the total divisor length. This distinction is essential. With \(m_i+1\) small hits in one band and no large hits, \(U_sL_l=1\) despite zero survival. Also \(L_s L_l\) fails with \(m_i+2\) small hits in one band and two large hits at \(.9y,.8y\) for \(d=2y\). Each lower factor is \(-1\).

Under the independent density \(g_p=1/(p-1)\), a band sum is at most 6. In fact for \(2^k<p\le2^{k+1}\), \(k\ge1\), the primes divide \(\binom{2^{k+1}}{2^k}\), so their number is at most \(2^{k+1}/k\) and their reciprocal-shifted sum at most \(2/k\). For a band \([b,b^2)\) with \(2^m\le b<2^{m+1}\), \(m\ge1\), sum over \(m\le k\le2m+1\) to get at most \(2(m+2)/m\). If \(b<2\) only 3 is possible. Since \(g_p\le1/2\), each band survival probability is at least \(e^{-12}\). The expected gap \(U_i-L_i\) is the elementary symmetric sum of order \(m_i+1\), at most \(6^{m_i+1}/(m_i+1)!\). Thus with
\[
 V_s=\prod_{2<p<X^\nu}(1-g_p),\qquad
 \rho=e^{12}\sum_{i\ge0}\frac{6^{m_i+1}}{(m_i+1)!},
\]
independence gives
\[
 1\le\mathbb E U_s/V_s\le e^\rho,\qquad
 0\le\mathbb E G_s/V_s\le \rho e^\rho .
\]
To see the bounds directly, divide each local gap by its band survival probability, obtaining a ratio at most \(e^{12}6^{m_i+1}/(m_i+1)!\). The ratio of the local upper expectation to survival is at most one plus this quantity. Multiplying the estimates bounds the upper product by \(e^\rho\) times survival, and summing the single-gap terms gives the second bound. The factorial series tends to zero as \(\nu\downarrow0\), uniformly in \(X\).

## Normalization via a generating function

Here is a proof of the normalization that avoids identifying a Laplace transform. Set \(r(t)=(1+t)(F(1+t)-f(1+t))/2\) for \(t\ge0\), zero below. Then \(r=1\) on \([0,1]\) and \(tr'(t)=-r(t-1)\) for \(t>1\). Consequently \(tr(t)=\int_{t-1}^t r(u)\,du\) for \(t>0\). This rules out a first zero and gives \(0<r(t)\le1/\lfloor t\rfloor!\) by decrease and induction, since \(tr(t)\le r(t-1)\) for \(t\ge1\). Thus \(F>f\). On their initial intervals \(F\) decreases and \(f\) is nondecreasing, with \(sf'=F(s-1)-f(s)>0\) on \((2,3]\). Beyond 3 neither strict derivative sign can first fail, because the opposite delayed value lies strictly across the gap. They have a common finite limit.

For integer \(M\ge1\), let \(p_k\) be the coefficients of
\[
 \exp\left(\sum_{a=1}^M z^a/a\right).
\]
They are nonnegative, \(p_0=1\), and \(kp_k=\sum_{a=1}^{\min(k,M)}p_{k-a}\). Hence \(p_k=1\) through \(M\), and \(p_k-p_{k-1}=-p_{k-M-1}/k\) thereafter. In particular \(p_k\le1/\lfloor k/M\rfloor!\) by the recurrence and decrease. The step functions \(p_{\lfloor Mt\rfloor}\) converge uniformly on each compact interval of the nonnegative axis to \(r(t)\). Indeed, on each successive unit interval sum the difference formula. The delayed values are at the left endpoints of the preceding unit interval and converge uniformly there by induction. In detail the recurrence for \(p_k\) samples the delayed factor at \((k-1)/M-1\) and the reciprocal at \(k/M\). The resulting Riemann sums of \(-r(t-1)/t\) converge uniformly in the upper endpoint by continuity on that interval. Dominated convergence gives
\[
 \int_0^\infty r(t)\,dt=\lim_{M\to\infty}\frac{1}{M}\sum_{k\ge0}p_k
 =\lim_{M\to\infty}\frac{\exp(\sum_{a=1}^M1/a)}M=e^\gamma .
\]

Put \(\omega=(F+f)/2\) on \([1,\infty)\), zero below, and let \(B\) be the unit atom at zero plus \(\omega(t)\,dt\). Writing \(*\) for convolution on the nonnegative axis, the delay equations give
\[
 tr=r*\mathbf{1}_{[0,1]},\qquad tB=B*\mathbf{1}_{[1,\infty)}.
\]
These are identities of densities up to endpoints, with multiplication by \(t\) killing the atom. Thus \(A=r*B\) satisfies \(tA(t)=\int_0^t A(u)\,du\), since multiplying a convolution by its argument distributes over the two factors. As \(A=1\) on \((0,1)\), the identity gives \(A=1\) everywhere on the positive axis. Letting \(t\to\infty\) in \(A(t)=r(t)+\int_0^t r(u)\omega(t-u)\,du\) identifies the common limit as \(e^{-\gamma}\).

## A two-sided bound for the continuous tails

Let \(U(d,y),V(d,y)\) be the signed integrals on the two tail supports with product measure \(ds/s\) for entries in \([\nu,y)\). They are defined for \(d\ge y\ge\nu\) and \(d\ge2y\ge2\nu\), respectively. The depth bound makes these finite sums. Removing the largest selected exponent gives
\[
 U=1-\int_\nu^{\min(y,d/3)}V(d-t,t)\frac{dt}t,\qquad
 V=1-\int_\nu^y U(d-t,t)\frac{dt}t
\]
with empty integrals zero. Set \(B_\pm(d,y)=\nu e^\gamma\Phi_\pm(d,y)\). By differentiation the same recursions hold for \(B_+,B_-\) with initial terms \(B_\pm(d,\nu)\). These are respectively at least and at most one. Induction in \(\lfloor d/\nu\rfloor\) therefore yields \(U\le B_+\), \(V\ge B_-\).

**Tail theorem.** For \(h\le y\le1\) and any positive integer \(q\) with \(q!\ge\nu^{-3}\),
\[
 0\le\Phi_+(d,y)-U(d,y)/(\nu e^\gamma)\le 2q\nu/h^2+2\nu,
 \qquad
 0\le V(d,y)/(\nu e^\gamma)-\Phi_-(d,y)\le 2q\nu/h^2+2\nu .
\]
Use each inequality on its own domain. One can take the least such \(q\), at most \(1+\lceil3\log_2(1/\nu)\rceil\).

To prove the reverse estimates shift the comparison level by \(\Delta=q\nu\). This shift is used only in the continuous calculation. The initial terms \(B_\pm(d+\Delta,\nu)\) now differ from one by at most \(\epsilon=2e^\gamma/q!\), by the factorial bound on \(r\). In the upper recursion for \(B_+(d+\Delta,y)\), dropping the extra integration past \(d/3\) increases the right side since the lower comparison is nonnegative. In the lower recursion the interval is unchanged. Thus the positive parts
\[
 E_+=(B_+(d+\Delta,y)-U)_+,\qquad
 E_-=(V-B_-(d+\Delta,y))_+
\]
each obey \(E_\pm(d,y)\le\epsilon+\int E_\mp(d-t,t)\,dt/t\) on the original corresponding integration interval. Iteration terminates since the unshifted \(d\) falls by at least \(\nu\). At depth \(l\) the integral of one is at most \(\log^l(y/\nu)/l!\) by order. Thus \(E_\pm\le\epsilon y/\nu\). Dividing by \(\nu e^\gamma\) costs at most \(2y/(\nu^2 q!)\le2\nu\). Finally the delay equations give \(|F'|,|f'|\le2\) on their domains wherever differentiable. The shift in \(\Phi_\pm\) therefore costs at most \(2q\nu/h^2\). This proves the claim without interchanging a limit and an infinite alternating sum. The localization theorem uses only the one-sided inequalities, so this two-sided error is unnecessary there.

## Rectangles and a summable mass error

Write \(H=\log X\). We use the classical prime number theorem with \(\operatorname{li}\) main term and \(O_A(u/(\log u)^A)\) remainder for every fixed \(A\). At fixed \(\nu\), partial summation with two extra powers of the logarithm gives
\[
 \sup_{I\subset[\nu,1]}\left|
 \sum_{\log_X p\in I}\frac1{p-1}-\int_I\frac{dt}{t}
 \right|=O_{\nu,A}(H^{-A})
\]
over intervals, including singleton and open intervals. Indeed the integrated error is bounded by a constant times \(\int_{X^\nu}^X du/(u(\log u)^{A+2})\), and both endpoint atoms and the change from \(1/p\) to \(1/(p-1)\) are \(O(X^{-\nu})\). The estimate also holds for \(1/p\). For any fixed number of variables this replaces their product measures on a convex cell to the same accuracy. Telescope over the slots, integrating in the changed slot first. Its section is an interval, and the other measures have bounded mass at fixed \(\nu\). A characteristic function of an interval times a uniformly bounded-variation factor is treated by partial summation. In this replacement the coefficients are constant within each rectangle, length and branch, apart from the specific bounded-variation factors below. An arbitrary bounded weight depending on a prime position would invalidate the assertion, for example the indicator of all atomic exponents.

For a rectangle \(B\) in the free product coordinates let \(\mu_X(B)\) denote the unsifted input count multiplied by \(H/X\). There is a positive measure \(\beta_X\), independent of the rectangle, with
\[
 |\mu_X(B)-\mu(B)|\le\beta_X(B)+O_{r,A}(H^{-A}),\qquad
 \beta_X(\mathrm{all})\ll_r H^{-1}.
\]
On the prime side use a point mass of size \(O(1/H)\). On products fix the first \(r-1\) labels of product \(m'\le X^{1-\lambda}\). The last label ranges from \(X^\lambda\) to \(X/m'\), with the additional lower cutoff \(X/(m'H^6)\). Its normalized main term is \(1/(m'b_r^*)\). Give \(\beta_X\) an atom of mass
\[
 C_r\left(\frac1{m'H}+X^{\lambda-1}\right)
\]
at the first coordinates of this tuple. This covers the first-order prime number theorem remainder, the lower threshold and the discarded small inputs, using \(X/m'\ge X^\lambda\). The first terms sum to \(O_r(1/H)\) by bounded reciprocal prime mass. The number of tuples is \(O_r(X^{1-\lambda}/H)\) by fixing all but one label and applying the prime counting bound to that label, whose upper limit is at least \(X^\lambda\) whenever admissible. This handles the second terms. Replace the main term by \(\mu(B)\) with the preceding reciprocal estimate on \([\lambda,1]\). In each variable the factor \(1/b_r^*\), restricted by \(b_r^*\ge\lambda\) and the interval conditions, has bounded variation uniformly. The measure construction places the error of order \(1/H\) where it arises. Paying that error in full for every rectangle would lose the stronger complexity range.

Consider a rectangle \(C\times B\) in the prefix and product coordinates with the coordinate restrictions retained. Take the residual level constant and the cutoff either constant or a constant clipped from above by \(t_j\). Require the appropriate domain and the arithmetic input's placement hypotheses with margin \(\delta\) and one designated product subset over the rectangle. Write \(Z_R\) for the corresponding count with unit weight and \(I_R=\int_R\Phi_\sigma\,d\tau\,d\mu\). Put \(R_\nu=\rho e^\rho\). We claim
\[
 \sigma(Z_R/\Pi_2(X)-I_R)
 \le C_{h,j,r}\,\tau(C)
 \left[(R_\nu+O_\nu(H^{-1}))\mu(B)+\beta_X(B)\right]
 +O_{\delta,\nu,h,j,r,A}(H^{-A}).
\]

Apply the signed arithmetic input after expanding the upper product or the two lower branches. For each fixed length all order and support tests on the modulus positions are intersections of half-spaces, also for the clipped cutoff. The product coordinate rectangle requires only separate prime intervals because the product upper bound enforces the simplex. The signs at fixed length and the single small-divisor coefficients separate. Combining the last two scale inequalities with multipliers \(3/8,1/8\), then using the first inequality, bounds the large exponent by \(5/8-3\delta/2\) at margin \(\delta\). This absorbs the small divisor. The discrepancy allowance is chosen with two extra powers of \(H\) for normalization. For retained primes coprimality with the modulus is automatic. For products the absolute added model weight from dropping coprimality, per input, is at most
\[
 O_{\nu,j,r}\left(\sum_{p\mid m}\frac1{p-1}
              \sum_{u\le X}\frac1{\varphi(u)}\right)
 \ll_{\nu,j,r}X^{-\lambda}H^2.
\]
Indeed \(\varphi(pu)\ge(p-1)\varphi(u)\) and there are boundedly many representations of a modulus at fixed \(\nu,j\).

Coprime prime ranges now give independent densities \(1/(p-1)\). Set \(\alpha=\mathbb E U_s/V_s,\ \zeta=\mathbb E G_s/V_s\). Replace the large prime measures, including the prefix, at each of the finitely many lengths. After normalization the signed sieve expressions, up to \(O_{\delta,\nu,h,j,r,A}(H^{-A})\), are
\[
 \frac{V_s H\,\mu_X(B)}{2C_2}\int_C
 \begin{cases}
   \alpha U(d,y), &\sigma=+,\\
   \alpha V(d,y)-\zeta U(d,y), &\sigma=-,
 \end{cases}
 \,d\tau.
\]
All substitution errors here are absolute. The strict endpoint at the upper cutoff excludes repetition of a prescribed prime in the tail, even in the atomic measure. The factor \(V_s H\) is bounded at fixed \(\nu\), since Mertens' product formula gives
\[
 V_s H\nu e^\gamma/(2C_2)=1+O_\nu(H^{-1})
\]
by \(1-1/(p-1)=(1-1/p)(1-1/(p-1)^2)\) and removal of 2. The upper integrand divided by \(\nu e^\gamma\) is at most \(\Phi_++R_\nu\Phi_+\). The lower one is at least \(\Phi_--R_\nu\Phi_+\), since \(V\ge B_-\ge0\) and \(\alpha\ge1\). No sign of a finite-height lower model sum was presumed before measure replacement. Use \(0\le\Phi_\pm\le2/h\), \(R_\nu\le1\) for the stated small parameters, and the bound for \(\mu_X(B)\) to obtain the rectangle claim. This proof also works if either coordinate mass vanishes.

## From rectangles to the localization theorem

Use disjoint half-open grid boxes of side between \(\eta/2\) and \(\eta\), including final endpoints. Fix a box meeting \(E\). Choose a sequence in that intersection with \(y\) tending to its supremum \(y_*\). Pass to a convergent subsequence with a fixed designated subset on products, and take \(d_*\) as the limit of the levels. This uses compactness of the box closure, Lipschitz continuity, and finitely many product subsets. At the limit point **every** required finite tail with largest exponent below \(y_*\) and level \(d_*\) has a placement with the original margin. For each such tail separately, shrink it by a common factor below one. It then passes the tests eventually on the sequence. The placements have finitely many possible partitions, so take a subsequence, then pass to the limit as the shrinking factor tends to one. Empty tails require no shrinking. On primes do this separately for each required scale. There is no assertion of one partition for uncountably many tails. The product subset was fixed before the choice of tail.

For any such unchanged tail the three prescribed group loads change by at most \(j\eta\) each elsewhere in the box. A designated product scale changes by at most \(2(r-1)\eta+O(\log\log X/\log X)\), accounting for \(b_r^*\), the actual last label, and dyadic endpoints. Relevant scales need only come from retained inputs. The changes in the three tests are bounded by \((7j+4r)\eta+o(1)\) on products, and by \(7j\eta\) on primes. Thus the margin \(\delta\) holds for sufficiently small \(\eta\) and large \(X\). No partition or subset selector needs a variation bound.

For a box contained in \(E\), before using any signed expansion, majorize the actual count by taking the supremum weight and infimum cutoff for the upper sign. For the lower sign minorize by taking the infimum weight and cutoff \(y_*\) clipped from above by \(t_j\) when present. This cutoff is at least the desired one yet precludes duplicating a prefix prime. Use \(d_*\) in each estimate, since \(d\) does not occur in the arithmetic count. The frozen domain conditions follow from \(d_*\ge y_*\) or \(d_*\ge2y_*\), respectively. The resulting supports were covered by the preceding limit argument. The main integrands differ from the requested ones by \(O_h(L\eta)\) on the box, by the delay equations including their one-sided derivatives.

On a crossing box use zero below. For an upper estimate use weight one and \(d=y=h\) throughout. Its upper support is contained in the upper support at the limit point. This bounds the nonnegative arithmetic count on that box. The crossing boxes have total mass \(O_{h,j,r}((1+k)\eta)\). To see this, charge each box touching a convex boundary to the sign and a largest component of a supporting normal at a contact point. Take a normal to the affine hull in lower dimension. For two contacts with the same charge in the same projection box onto the other axes, the two supporting inequalities bound their separation in the distinguished axis by \((D-1)\eta\). This gives \(O_D(1)\) intervals on that axis per projection box and charge, even for a set of empty interior. A Boolean boundary lies in the union of the constituent boundaries and the fixed coordinate faces. All boundary faces are null for the continuous measure. For a mixed product of continuous and finite atomic measures, fixing the atomic coordinates first leaves convex sections and their Boolean combinations, measurable for the completed continuous measure. All densities are bounded. With no free coordinates take just one rectangle.

Sum over at most \(O_D(\eta^{-D})\) rectangles. In the mass-error terms, use
\[
 \sum_{C,B}\tau(C)\,\beta_X(B)
 \le \tau(\mathrm{all})\,\beta_X(\mathrm{all})\ll_{h,j,r}1/H
\]
by the disjoint coordinate grids. The same summation for \(\mu\) is bounded. These estimates prove the theorem, including its zero-volume and moving-region cases. In particular the theorem never uses an absolute discrepancy over individual prescribed tuples.

## Scope of the limits

All finite-depth comparisons hold with fixed \(\nu\). This parameter splits the divisor sums. Both the target count and its limiting integral are independent of \(\nu\). For a moving region, take the upper limit of the signed excess at fixed \(\nu,\delta\) and only then take \(\nu\downarrow0\). A further exhaustion by shrinking power margins is a separate outer limit. The arithmetic constants need not be uniform in either parameter.

For completeness, narrow strips at the independent prefix or label faces can also be removed outside the placement hypothesis. At fixed \(P\le X^{5/8}\), write \(m=Pz+c\), enlarge the \(z\) interval to \([1,(X+2)/P]\) and keep only the two forbidden residues per odd prime below \(X^h\) coming from \(z\) and \(Pz+c\). At fixed \(m'\le X^{1-\lambda}\) on the product side, use \([1,X/m']\) and the forbidden residues from the last label \(p\) and \(m'p-2\). The two residues are distinct since the fixed multiplier has no small prime divisor. The original inputs satisfy these exclusions. Each enlarged length \(T\) is at least a constant times \(X^{.120}\).

Use the same upper-band product with cutoff \(h\), truncations \(20+2i\) and density \(2/p\). The band sums are at most 12 by the earlier dyadic estimate. Each band survival is bounded below by an absolute positive constant since \(2/p\le2/3\). The factorial errors are summable. The divisors have size at most \(X^{(40+4)h}\). The Chinese remainder theorem and interval counting give an upper bound
\[
 O\left(T\prod_{2<p<X^h}(1-2/p)+
         \sum_{q\le X^{.044}}\tau_\mathrm{div}(q)\right)
 \ll_h T/H^2,
\]
where \(\tau_\mathrm{div}\) counts divisors. Multiplicities of labels and prescribed lists are bounded. Summing over the fixed primes by the reciprocal interval estimate bounds a strip of width \(\theta\) at any fixed nonconstant affine face in either coordinate family by \(O(\theta+1/H)\) after normalization. When the actual last label occurs, first increase the projected strip width by \(O(\log H/H)\). A test proportional to the total label sum becomes constant on the section, and the argument gives no strip saving there. Nor does either separate estimate by itself give a general bound for joint faces outside the placement hypothesis.

## Exact finite checks

Run the following command with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B check.py
~~~

The program compares the coefficients grouped by excess with the band products on 480 small-hit patterns. It reconstructs the large sums both by incidence on all subsets and by recursion, including cubic equalities. Across the combined checks it verifies 4,914,240 pointwise inequalities and detects both false lower products discussed above. For the finite model it compares 180 exact rational expectations and makes 720 checks of the shift argument using positive sparse weights, for which the lower comparisons stay nonnegative. In this discrete version the ordered-list envelope is \(\prod_t(1+g_t)\).

Finally the program checks 1,360 identities for the normalization recurrence. If \(a_k\) are the coefficients of \(\exp(\sum_{1\le j\le M} z^j/j)\) and \(b_k\) those for the complementary terms \(j>M\), the product of the formal series is \(1/(1-z)\). Each convolution coefficient must be one. The finite checks test the algebra. The limiting and arithmetic assertions still require the proofs and the signed discrepancy input above.

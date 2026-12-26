# An explicit second term and a direct integral certificate

This appendix uses the notation and 571 fixed coefficients in *A fractional power-sum trial family for the Maynard sieve*. All logarithms are natural. Write \(L=\log k\), \(b=-259/1000\), \(A=L+b\). Let \(R_k\) denote the quotient of this particular trial function. Set
\[
 D=\mathcal L(Q^2),\qquad N=2\mathcal L(Q\,TQ)-bD,\qquad
 E=\mathcal L((TQ-bQ)^2).
\]
For the specified vector we obtain the sharper asymptotic
\[
 R_k=L+\frac ND+\frac{E}{D(L+b)}
              +O(k^{-1/8} L).
\]
This is an expansion for a single witness. Since \(M_k\ge R_k\), it gives a lower bound for the variational supremum. The implied constant is not evaluated.

## Uniform inversion for marked measures

Take \(n=k-1\) or \(k\), a fixed list \(R\) of coordinate powers from the witness, and \(c=3\). Each mark is at least \(5/4\). The unnormalized measure in \(X\) has weight \(e^{cX}P_R\). At \(s=c+i\tau\) its Fourier transform is
\[
 U_{k,R}(s)=e^{sA}\sum_{\pi}(n)_{h}\,\sigma(s)^{n-h}\prod_{B\in\pi}\mu_{a_B}(s),
 \quad \sigma(s)=\mathbb E e^{-su},\quad
 \mu_a(s)=\mathbb E(u^a e^{-su}),
\]
where \((n)_h\) denotes the falling factorial, \(h=|\pi|\), and partitions are of labelled positions. Uniformly on this line, for every relevant \(a\),
\[
 \left|k\mu_a(s)-\Gamma(a-1)s^{1-a}\right|
 \le \int_0^\infty u^{a-2}e^{-cu}\left(1-\frac{u^2}{(u+1/k)^2}\right)du
 \ll k^{-1/8}.
\]
Indeed the parenthesis is at most \(2(ku)^{-1/8}\). When \(|\tau|\le C L\) for any fixed \(C>0\), the expansion of the exponential integral at zero gives
\[
 \sigma(s)=1-\frac{s}{k}(L-\gamma-\log s)+O_C(L^3/k^2),\qquad
 e^{sA}\sigma(s)^{n-h}=H(s)(1+O_C(L^4/k)).
\]
For instance the integral in the integration-by-parts identity is \(e^{s/k}E_1(s/k)\), where \(E_1(z)=-\gamma-\log z-\sum_{m\ge1}(-z)^m/(m!m)\) for \(\Re z>0\). Thus on this interval
\[
 |U_{k,R}(s)-H(s)W_R(s)|\ll_C k^{-1/8}|H(s)|.
\]

To control the tails, let \(\phi_k(q)\) be the characteristic function of \(V=ku\) under the probability density
\[
 \sigma(c)^{-1} e^{-cv/k}(1+v)^{-2},\quad v\ge0.
\]
For \(1\le |\tau|\le k\), take \(q=|\tau|/k\) and independent copies \(V,V'\). The event \(2/q\le V\le 3/q,\ V'\le1\) has probability at least a fixed multiple of \(q\), since on it the exponential tilt of \(V\) is at least \(e^{-3c}\). On this event \(1\le q(V-V')\le3\). Symmetrization gives \(1-|\phi_k(q)|^2\gg q\), so \(|\phi_k(q)|^{n-h}\le e^{-c_0|\tau|}\) for a constant \(c_0>0\) and large \(k\). On \(1\le q\le4\) convergence in total variation to the untilted law gives a uniform modulus bound below one. For \(q>4\), integration by parts against the decreasing density gives \(|\phi_k(q)|\le2/(\sigma(c)q)\le3/q\) for large \(k\). The remaining transform factors are bounded because \(e^{cA}\sigma(c)^{n-h}=O(1)\) and \(k|\mu_a(s)|=O(1)\). Integrating the three bounds, with \(d\tau=k\,dq\), gives a tail of order \(O(k^{-1})\) outside \(|\tau|\le CL\) for a sufficiently large fixed \(C\). The same tail estimate for \(H W_R\) follows from exponential decay.

Fourier inversion now bounds the uniform difference between the finite weighted density and its limiting density by \(O(k^{-1/8})\). Consequently the expectation of any fixed test \(X^m(\log X)^j P_R\) restricted to \(X>0\), for \(m>-1\) and \(j=0,1,2\), differs from its limiting value by \(O(k^{-1/8})\). This uses the integrability of \(e^{-cx}x^m|\log x|^j\) on the positive half-line. The empty list and products of repeated lists are included.

## The finite inner integral

Let \(J_k=I-LG\). For a monomial \(X^iP_R\) and \(X>0\), put \(\delta=1/(kX)\). In the term where none of the power sums uses the new coordinate, the error from replacing \(\log(X+1/k)\) by \(\log X\) is bounded by \(O(\delta^{1/4})\). The other error after scaling by \(X^i\) is bounded by
\[
 \int_0^1\frac{|(1-v)^i-1|}{v}\,\frac{\delta}{v+\delta}\,dv\ll_i\delta^{1/4}.
\]
The first factor is bounded and the second is at most \((\delta/v)^{1/4}\). For a nonempty labelled subset of total power \(a\), the same estimate against \(v^{a-1}(1-v)^i\) is finite. Thus
\[
 |J_k-TQ|\ll k^{-1/4} X^{-1/4} U(X,P)
\]
on \(X>0\), for a fixed finite positive linear combination \(U\) of the monomials occurring in \(Q\) and its subset expansion. All terms vanish on \(X<0\). Weighted inversion applies even to the squared error, since \(-1/2>-1\).

It follows that \(D_k,D_{k-1}=D+O(k^{-1/8})\) and
\[
 \mathbb E_{k-1}GJ_k=\mathcal L(Q\,TQ)+O(k^{-1/8}),\quad
 \mathbb E_{k-1}J_k^2=\mathcal L((TQ)^2)+O(k^{-1/8}).
\]
Insert \(I=LG+J_k\) into the exact quotient and divide by \(L+b\). This proves the expansion above, with remainder \(O(k^{-1/8}L)\) when \(D>0\). Cauchy–Schwarz gives the independent check \(E/D\ge ((N/D-b)/2)^2\).

## Independent numerical enclosure

Run `python3 direct_integral.py weights.json` with Python 3.10 or later and python-flint 0.9.0. The verifier checks the SHA-256 digest of the original bytes of the 571-term witness. A line-ending conversion will change that digest. The program uses the same arithmetic library as the main verification, but a different partition enumeration, polynomial expansion and integration method.

Write \(R=TQ-Q\log X\) in this section. First construct \(R\) by grouping repeated powers and using binomial multiplicities. Form the full products \(Q^2,QR,R^2\). For any monomial \(X^m P_{\mathcal R}\) let \(a,d,e\) denote its respective coefficients in those products. For each partition of the list of marks, use the common factor
\[
 \Gamma(m+1)\,w_\pi\,s^{-m-\ell_\pi}.
\]
The partition sum is computed by enumerating permutations of the labelled entries. Divide each cycle's weight by \((|B|-1)!\) since exactly that many cyclic orders give block \(B\). The remaining multipliers for \(D,N,E\), respectively, are
\[
 a,\quad 2d+(2z-b)a,\quad
 e+2(z-b)d+((z-b)^2+\psi'(m+1))a,
 \qquad z=\psi(m+1)-\log s .
\]
These follow by differentiating \(\Gamma(m+1)s^{-m-\ell_\pi}\) up to twice. The trigamma value is the Hurwitz zeta value \(\zeta(2,m+1)\). No integration by parts involving \(\log s\) is used here.

After summing, each required scalar is the real part of
\[
 \frac{1}{\pi}\int_0^\infty \frac{H(s)}{s}
 \sum_{j=0}^2 (\log s)^j A_j(s^{-1/8})\,d\tau,
 \qquad s=3+i\tau.
\]
Here \(A_j\) are explicit polynomials with real coefficients. Conjugation gives the factor \(1/\pi\). The code uses adaptive validated integration by `acb.integral` on \([0,192]\) at 296 bits. Its callback forwards the analyticity flag to the principal logarithm and returns a nonfinite ball on any uncertified branch domain. The fractional power uses \(\exp(-\log s/8)\).

For \(\tau\ge192\), let \(W\) be the sum of the absolute values of all coefficients of the three polynomials. Then \(|s^{-1/8}|\le1\), \(|\log s|\le3+\tau\), and
\[
 |H(s)/s|\le e^6(3+\tau)^3 e^{-3\tau/2}.
\]
Indeed \(\arg s\ge\pi/2-3/\tau\), and \(3(1+\gamma+b)<6\). The envelope \((3+\tau)^5e^{-3\tau/2}\) has logarithmic derivative below \(-1\) on this tail. The code adds the outward bound \(W e^{6-288}195^5/\pi\) to each result before any comparison. It checks this error is below \(10^{-72}\).

With the supplied bytes, the result satisfies
\[
 D>0,\qquad
 -0.2608535450<N/D<-0.2608535449,\qquad
 0.8219552656<E/D<0.8219552657.
\]
Consequently, for all sufficiently large \(k\),
\[
 M_k>\log k-0.2608535450+\frac{0.82195}{\log k-0.259}.
\]
The positive second term describes convergence for this trial function. The estimate supplies no concrete value of \(k\) at which a finite prime-cluster bound improves.

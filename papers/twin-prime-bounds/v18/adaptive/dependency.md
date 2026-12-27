# The difference cutoff in the convolution input

The shifted-product estimates invoke Proposition 4.4 of [Pascadi v2](https://arxiv.org/pdf/2505.00653v2#page=20) for separated coefficients. In tracing that input back one step I found a discrepancy between two displays. It can be avoided in the reduction. The observations below are an internal check of this particular step. They assume the preceding dispersion estimates and Lemma 4.2, and leave the status of the underlying preprint unchanged.

## Keep the original cutoff

[Pascadi, p. 16, Lemma 4.2](https://arxiv.org/pdf/2505.00653v2#page=16) has the condition
\[
                       |n_1-n_2|\ge N/(\log x)^C.
\]
In the display defining \(\mathcal E'\) after [(4.18) on p. 22](https://arxiv.org/pdf/2505.00653v2#page=22) this condition is absent. The lemma as stated therefore does not directly evaluate the sum as printed. A triangle inequality that discards a restriction on a signed sum would be unjustified.

One can carry the restriction unchanged. The \(\mathcal E_2\) of [Maynard II, arXiv version, Proposition 6.8 and Lemma 6.9, pp. 10–11](https://arxiv.org/pdf/2006.07088#page=10) already has it. See also the input and output of [Maynard I, Lemma 14.5, p. 52](https://arxiv.org/pdf/2006.06572#page=52). For this comparison the coprimality test on \(r_2\) is the one from the original \(\mathcal E_2\), namely \((r_2,aqdr_1)=1\), where \(qd\) denotes the combined modulus. This test is required to invert \(qdr_1\) modulo \(r_2\). A literal \((r_2,aqr_2)=1\) in the first displays of Lemma 14.5 in Maynard I and Lemma 6.9 in Maynard II would force \(r_2=1\). No such restriction is used.

Indeed the reciprocity step, multiplication by a smooth dyadic weight in \(h\), and the Fourier integral are pointwise in \(n_1,n_2\). For \(T=QDR^2,\ A=qdr_1r_2\asymp T\), using \(\widehat\psi(\xi)=\int\psi(t)e(-t\xi)\,dt\) gives
\[
 \widehat\psi(hM/A)=\frac{A}{T}\int_{\mathbb R}
             \psi(uA/T)e(-uhM/T)\,du .
\]
The amplitude on the right depends only on \(q,r_1,r_2\) for fixed \(u,d\). Partial summation in these variables leaves the difference cutoff intact. The coprimality partition according to \((n_1r_2,n_2)\) also preserves it by intersection. Thus one needs (4.18) only for the restricted sum, now in agreement with Lemma 4.2. This argument makes no assertion about the unrestricted display.

## Independent smooth divisors in the two factors

In [Maynard II, pp. 20–21](https://arxiv.org/pdf/2006.07088#page=20) the coefficient at \(r\) is a convolution after fixing \(q''_2q''_3=d\). On expanding the product of that coefficient at \(r_1\) and its conjugate at \(r_2\), the two factorizations of \(d\) need not coincide. For fixed \(d\) there are at most \(\tau(d)^2=x^{o(1)}\) choices. The dyadic rough scales are fixed before this expansion. Lower and upper restrictions on either rough product are differences of upper restrictions of the form allowed by \(B_i\) in Lemma 4.2.

For each pair of choices the coefficient in either family is of the form \(g(i)\overline{h(j)}\), where \(g,h\) can differ. For 1-bounded sequences the exact identity
\[
 g(i)\overline{h(j)}=\sum_{\zeta\in\{1,-1,i_{\mathrm{c}},-i_{\mathrm{c}}\}}
         \zeta\,v_\zeta(i)\overline{v_\zeta(j)},\qquad
 v_\zeta=(g+\zeta h)/2,\qquad i_{\mathrm{c}}^2=-1
\]
follows by summing the four roots of unity. Every \(v_\zeta\) is 1-bounded. Applying the identity separately to the two families costs at most 16 terms per pair. Hence the use of matching sequences in Lemma 4.2 is consistent with the mixed expansion, with an \(x^{o(1)}\) loss absorbed in the change from \(x^{-\epsilon}\) to \(x^{-\epsilon/2}\).

These checks and the separate correction of the order of inequalities in (4.17) do not reprove all of Proposition 4.4. They give no evidence of external review or priority of any twin-count coefficient.

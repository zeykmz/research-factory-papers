# A two-sided integral estimate for the original deficit

For fixed weights we enclose the full unsifted mass of the negative part of \(R\) in [v9](https://github.com/zeykmz/research-factory-papers/tree/2b2803a990db13aca2d5c2f8b0d64ec7770ab57d/papers/twin-prime-bounds/v9/principal.md). This particular integral is the only quantity that we bound from both sides. The calculation supplies no lower estimate for the count of twin primes.

## The integral

Set \(N=1000\), \(d=100000\). Use the step heights \(W_i\) of v9 at the lower bin indices. For a labelled product of \(r\) primes define
\[
 \Delta=\left(\sum_i W_i-d-\sum_{i<l}(W_i+W_l-d)_+\right)_+ .
\]
If at most two heights are nonzero, \(\Delta=0\). Three factors all having positive heights cannot sum to exponent 1 since each is below .282. The minimum exponent .120 rules out \(r>8\). Enumerating sorted weight bins, requiring the sum of lower endpoints below one and the sum of upper endpoints above one, gives 29560 and 45796 positive profiles at lengths four and five. There are none at other lengths. To prune a partial profile with greatest height \(M\), each further entry adds at most \(d-M\) before taking positive parts. This follows by keeping just its pair interaction with the greatest height. With no entry yet, take \(M=0\).

For a sorted list of fine indices \(k_i\), put \(j=N-\sum k_i\). Only \(1\le j<r\) contributes. Write \(S_j=\{x\in[0,1]^r:\sum x_i=j\}\) and use \(dx'=dx_1\cdots dx_{r-1}\). The mass \(M_*\) is the sum over the positive sorted lists of
\[
 \frac{N\Delta}{d\prod_a m_a!}\left(\prod_i\frac1{k_i}\right)
 \int_{S_j}\prod_i(1+x_i/k_i)^{-1}\,dx' .
\]
Here \(m_a\) are multiplicities of equal indices. Substituting \(b_i=(k_i+x_i)/N\) into \(\prod b_i^{-1}\,db'\) accounts for the single factor \(N\). Permuting labels preserves this measure, since changing the deleted coordinate has determinant of absolute value one. Thus the factorials apply to the full section even at ties. For \(r=4\) the numbers at successive \(j\) are 522735, 522648 and 522446. For \(r=5\) they are 1855471, 1799294, 1742545 and 1685771.

## A directed expansion with a finite remainder

Define \(h_m(y)=\sum_{\sum p_i=m}\prod_i y_i^{p_i}\), over nonnegative integer powers. In particular \(h_0=1\). For \(y_i=x_i/k_i\) one has
\[
 \sum_{m=0}^{5}(-1)^m h_m(y)\ \le\
 \prod_i(1+y_i)^{-1}\ \le\ \sum_{m=0}^{4}(-1)^m h_m(y).
\]
Indeed the Taylor coefficients at zero of \(g(t)=\prod_i(1+ty_i)^{-1}\) are \((-1)^m h_m(y)\) by multiplication. Every derivative \(g^{(m)}\) has weak sign \((-1)^m\) on \([0,1]\) by Leibniz's rule. Taylor's theorem with integral remainder proves both inequalities.

Put \(Q=2^{48}\), \(A_i=\lceil Q/k_i\rceil,\ B_i=\lfloor Q/k_i\rfloor\). For the upper polynomial replace \(1/k_i\) in the even terms by \(A_i/Q\) and in the subtracted terms by \(B_i/Q\). Reverse the choices for the lower polynomial. These inequalities follow term by term. Outside the integral use \(\prod A_i/Q^r\) above and \(\prod B_i/Q^r\) below. For the latter, the true integrand is positive, so the outside factor may be decreased *before* inserting the lower polynomial, irrespective of its sign.

## Exact moments of a section

Let \(I_j(p)=\int_{S_j}x^p\,dx'\). For each set of positions \(E\) with \(|E|<j\), set \(b_i=p_i\) outside \(E\) and range \(0\le b_i\le p_i\) inside. With \(u=r-1+\sum b_i\), inclusion and exclusion gives
\[
 I_j(p)=\sum_E(-1)^{|E|}\sum_b
 \frac{(j-|E|)^u}{u!}\prod_i\binom{p_i}{b_i}b_i!.
\]
Shift by one on the coordinates exceeding one and expand by the binomial theorem. On a simplex of sum \(s>0\) the monomial integral is \(s^u\prod b_i!/u!\), by successive integrations using the integer beta integral. Zero-volume faces cost nothing. For a separate calculation, convolve the functions \(t^{p_i}1_{[0,1]}(t)\). Each is a difference of a power supported on \(t\ge0\) and powers of \(t-1\) supported on \(t\ge1\), up to their values at endpoints. Collect coefficients by shift and total degree. As checks, for each \(m\le5\) the multinomial sum of the moments must equal \(j^m I_j(0)\). The volumes in order are \((1,4,1)/6\) and \((1,11,11,1)/24\).

## Two summations

The first program sorts the weight bins with lower indices \(l_i\). For each power vector use a polynomial per position. Its coefficient of \(z^{k-l_i}\) for a fine index \(k\) in the bin is the outside numerator at \(k\) times the directed inside numerator raised to \(p_i\). In the product take degree \(N-\sum l_i-j\) and divide by \(Q^{r+\sum p_i}\). Multiplying by the appropriate moment and summing includes all label assignments inside the bins. The divisor here uses factorials of repeated **weight bins**. The polynomials restore all permutations of distinct fine indices within a tied coarse bin. The greatest \(N-\sum l_i\) is 213, checked before truncation. Index shifts discard only coefficients outside the required convolution.

The second program enumerates the sorted fine indices and uses the factorials of repeated **fine indices**. For each partition of \(m\), append a label by assigning exponent zero or one of the distinct positive parts and removing that part. This computes the sum of all distinct monomials of the specified type. The moments depend only on the type. Products and sums use arbitrary-precision integers. Both programs agree exactly on the rational contribution at every degree after summing the two lengths.

In units of \(10^{-18}\) we obtain
\[
 28129864644078034\le10^{18} M_*\le28129864644517709.
\]
Compute with the unrounded rational endpoints at the old common cap \(K_*=3.231367129212\). This gives
\[
 90897919960056577\le10^{18} K_*M_*\le90897919961477325.
\]
Replacing the old gross upper amount \(90898270180548518\) saves \(350219071193\) units. The cap, subproduct decisions and all section credits use the same weights. Their validity requires an upper estimate of the gross term and a lower estimate of the credits. Changing the former leaves the latter in force. The separate payment for the triple correction in v11 is unchanged.

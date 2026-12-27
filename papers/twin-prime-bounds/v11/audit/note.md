# Checking the separation from the previous density rule

Fix the twenty bins of width .001, the single and pair weights of v9, the triple integrals, the exterior threshold and the common price \(10/3\). Write \(D=10^5\) and let \(x_h/D\) be any fixed nonnegative real array of coefficients on the 1,540 unordered bin triples, including ties. Compare the numerical rules before final rounding.

## Upper bound for all arrays under the earlier rule

For a full profile \(p\), let \(n_{ph}\) be the number of occurrences of triple \(h\) among its small positions and \(r_p=\max(0,R_D(p))\). Let \(c_p\) include the exterior price, the factor \(1/D\), and the section mass obtained by bounding each reciprocal by its left-endpoint value. The net deduction under this rule is
\[
 G(x)=\sum_h \frac{I_h x_h}{D}
       -\sum_p c_p\left(\sum_h n_{ph}x_h-r_p\right)_+ .
\]

Each certificate row specifies small unit intervals, occasionally one additional unit interval beginning between 255 and 281 in thousandths, and an implicit last interval beginning at 282. The last coordinate is forced by the sum. The checker confirms that it stays in its interval for the entire box of preceding coordinates. The projected volume in thousandths is one. For these profiles,
\[
 c_p=\frac{10000}{3D\cdot282\cdot M_p\prod_j\ell_j},
\]
where the product is over the explicit lower endpoints and \(M_p\) is the product of factorials of repeated-bin multiplicities. The checker identifies sections by their physical endpoints to verify uniqueness. It counts occurrences by multiplying binomial coefficients for the multiplicities of the requested triple.

Divide the 4,644 supplied multipliers by \(10^{24}\), assigning zero elsewhere. Direct integer comparisons verify \(0\le y_p\le c_p\) and \(D\sum_p y_p n_{ph}\ge I_h^+\) at every coordinate, where \(I_h^+\) is the stored integral upper bound. A missing row has integral zero, checked by maximizing the score at the lower corner. Since \(c_p u_+\ge y_p u\), summation gives
\[
 G(x)\le\sum_p y_p r_p
 =\frac{37706093423478400950}{10^{24}} .
\]
Nonnegativity of \(x_h\) is used when applying coverage. This bound requires no claim that the supplied multipliers are optimal. Rounding income down and exterior cost up preserves it.

## Direct check with the improved density

Let the offsets from the lower endpoints have sum \(h\) in thousandths, and put \(L=\max_j\ell_j\). Then
\[
 \prod_j(1+u_j/\ell_j)\ \ge\ 1+\sum_j u_j/\ell_j\ \ge\ 1+h/L .
\]
The previous bound on the density can therefore be multiplied by \(L/(L+h)\). The checker enumerates all sorted fine small tuples, caching exterior completions by their available sum and number of small positions. The geometry alone selects 3,918,989 positive-volume profiles. With the supplied coefficients, 88,085 have positive excess. The code evaluates their volumes by inclusion-exclusion grouped by equal widths. All four nonzero rational masses agree with ratio.txt.

In units of \(10^{-18}\), the new income rounded down is 38440041578574 and the charge rounded up is 525458586698. Thus
\[
 37914582991876-37706093423479=208489568397>0.
\]
This proves strict separation for the specified family of numerical estimates. It gives no limitation on other choices of weights, bins, integrals or exterior prices.

The command `python3 -B verify.py` from this directory uses only the Python standard library. An optional argument selects the v11 directory. The script reads the stored integral enclosures without repeating their quadrature.

# The deficit on full products

The outer price calculation is separate from all principal gains. Work on a section of labelled coordinates \(b_1+\cdots+b_r=1\), each at least \(1/8\). Its density in the first \(r-1\) coordinates is \(1/\prod b_i\), by v5, Part IX. For sorted weight-bin labels divide by the product of the factorials of label multiplicities. Equal labels still refer to distinct prime slots before division. Repeated primes can be removed by the square estimate. Section faces of zero volume cost zero in the limit by localization in the same part of v5.

For a tuple of labels, the untruncated numerator of the deficit is
\[
 \Delta_*=\sum_i W_i-D-\sum_{i<j}(W_i+W_j-D)_+ .
\]
The positive part divided by \(D\) is constant over the section. Keep only tuples whose lower endpoints sum to less than one and whose upper endpoints sum to more than one. One enumeration adds the least remaining bin, the other the greatest. Both find 4,278 positive tuples of length four and 13,003 of length five, and none of lengths three, six or seven. In particular the v5 switched argument applies without extension to a three-factor product.

## Reciprocal chords

Here are details of the v2 mass bound for the new data. Use \(N=6000,\ Q=2^{40},\ A=N/8\). Write \(b_i=(k_i+x_i)/N\), \(0\le x_i\le1\), and \(j=N-\sum_i k_i\) in \(1,\ldots,r-1\). Put \(c_i=\lceil Q/k_i\rceil,\ y_i=\lfloor Q/(k_i+1)\rfloor\). A chord and then the exponential bound give
\[
 \prod_i\frac1{k_i+x_i}
 \le\frac{\prod_i c_i}{Q^r}\prod_i(1-x_i y_i/Q)
 \le\frac{\prod_i c_i}{Q^r}
 \left(1-\sum_i x_i y_i/Q+\frac{j^2}{2A^2}\right).
\]
Indeed \(0\le z=\sum_i x_i y_i/Q\le j/A\) and \(e^{-z}\le1-z+z^2/2\). The volume for the first \(r-1\) fractional coordinates is the Eulerian number \(E(r-1,j-1)\) divided by \((r-1)!\), by inclusion-exclusion on the unit cube. Each coordinate has mean \(j/r\) by symmetry. Multiply by \(N\) for the net density scaling, and by the exterior deficit with the label divisor above.

The first program multiplies generating polynomials for \(\prod_i c_i(1+z y_i)\), retaining just degrees zero and one in \(z\), with a separate variable for the sum of the integer indices. Indices are shifted by left endpoints, and truncation is beyond the last coefficient used. The second program evaluates full products at \(z=0,1,\ldots,r\). For the derivative at zero it uses the forward differences of order \(m\) with coefficients \((-1)^{m-1}/m\), by differentiating the Newton interpolation formula. It uses inclusion-exclusion in place of the Eulerian recurrence. The resulting rational upper masses agree exactly. Their common value \(M\) has
\[
 \lceil10^{18} M\rceil=27050189839854577 .
\]

## Cross-check on the credit grid

The credits in Part IX use \(N=1000\). Their number is independently determined from the coarse tuples. In a run of \(m\) equal narrow labels enumerate the nondecreasing offsets in \(\{0,1,2,3,4\}\), recording the multiplicity at each sum. Convolve these small vectors. No positive tuple contains more than one final, zero-height bin, checked explicitly. If present it has a unique offset at any required residual sum in \([0,719]\). The code tests every \(j\) and counts sorted index sections, without evaluating any slot price.

| Length | \(j=1\) | \(j=2\) | \(j=3\) | \(j=4\) | Total |
|---:|---:|---:|---:|---:|---:|
| 4 | 470939 | 470784 | 470653 | — | 1412376 |
| 5 | 1723831 | 1673103 | 1621292 | 1568934 | 6587160 |

Both totals agree with the pricing program. They check the enumerated domain. The separate analytic inputs of the pricing program remain necessary.

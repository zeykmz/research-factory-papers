# The triple deduction and its exterior cost

Use the heights and triple coefficients in units of \(1/D=10^{-5}\). A small factor has exponent in \([.120,.140)\). For a surviving integer \(n=p+2\) let \(P\) denote the sum of coefficients of all triples of **distinct** small prime factors. Elsewhere set \(P=0\). The goal of this check is to justify the additional deduction after all earlier terms have been kept, with the old exterior deficit unchanged. Let
\[
 E=(P-\max(R,0))_+ .
\]
Then \(R+(-R)_+-P+E\) majorizes the prime indicator on survivors. In particular a lower estimate for the sum of \(P\) and an upper estimate for the sum of \(E\) can be added to the previous calculation. This argument needs no disjointness between the triples of one integer. Removing \(n\le X/\log^6 X\) and integers with repeated surviving prime factors costs \(o(\Pi_2(X))\), since there are at most eight surviving prime factors and the coefficients are fixed.

## Lower estimate

Take \(a=.120\), \(x\ge y\ge z\) the three small prime exponents, \(s=x+y+z\), and
\[
 J=\max_{u\in\{x,y,z\}}T(s-u),\qquad
 T(b)=\min((1+b)/2,1-3b/2),\qquad v=J-s-2a.
\]
Only \(v>0\) is used. In that region \(J>.600\), while the three prefix square tests have left sides at most \(.280,.420,.560\). The complement to any chosen pair has square test at most \(.280<1-J\). Thus the prescribed-pair placement applies at each slightly smaller level \(J'\) with \(s+2a<J'<J\). Indeed the lower tail at residual level \(J'-s\) has first exponent below \(a\), hence its first square test holds. At every even position its cubic test implies the square tests there and at the following position. The upper tail gives every square test by the same argument at odd positions. Both are available for the split lower bound. Selecting two of the three factors does not multiply the sum by three. A single maximizing pair suffices on each cell.

Let \(I\) be the limiting integral of \(f((J-s)/a)/a\) against \(dx\,dy\,dz/(xyz)\) on an ordered three-bin region, restricted to \(v>0\). It bounds the corresponding normalized count from below in the liminf. To see this, keep \(v\ge2\theta>0\), use \(J'=J-\theta\), and apply the localization estimate to the ordered prefix with cutoff \(a\) and level \(J'-s\). Its level function is Lipschitz, and the region is a finite Boolean combination of half-spaces. The strict placement margins can be chosen uniformly in terms of \(\theta\). Send \(X\) to infinity, the split parameter \(\nu\) to zero, then \(\theta\) to zero. This uses the sieve on \(n/(q_1q_2q_3)\), with no restriction on having further factors above the cutoff. Each unordered triple occurs once after ordering.

Since \(v\le.025\), the elementary lower branch and the first positive term of the atanh series give
\[
 \frac{f((J-s)/a)}a=\frac{2\log(1+v/a)}{2a+v}
 \ \ge\ \frac{4v}{(2a+v)^2}.
\]
The right side increases throughout the range. On a mesh of denominator \(N=200b\), let \(i,j,k\) be **upper** indices of a fine cell, \(h=i+j+k\). If \(l\) is the upper index of the omitted prime, the two arms of the test for \(2N v\), using lower pair endpoints in the increasing arm and upper endpoints elsewhere, give the certified lower numerator
\[
 q=\max\left(0,\max_{l\in\{i,j,k\}}\min(104b-2-h-l,\ 304b-5h+3l)\right).
\]
Here \(q\le 2N\max(v,0)\). The volume fraction of a cell after ordering is \(1/M\), where \(M\) is the product of factorials of multiplicities of equal fine indices. The reciprocal density is at least \(N^3/(ijk)\). The resulting lower contribution at scale \(10^{18}\) is
\[
 \left\lfloor\frac{10^{18}\,8Nq}{Mijk(96b+q)^2}\right\rfloor.
\]
The independent implementation scans the entire small cube in descending upper indices and uses two GMP floor divisions. For each mesh all ten nonzero bin totals and their positive cell counts match.

| \(N\) | Positive cells | Sum before weighting | Weighted floor |
|---:|---:|---:|---:|
| 2000 | 2574 | 58529329665562 | 26223823104645 |
| 20000 | 2714878 | 69114562594176 | 30979556606552 |
| 60000 | 73577014 | 69942691601381 | 31350345195749 |

## Additional exterior charge

For \(m\ge3\) small factors set \(\delta_i=1-w_i\). All their mutual pair coefficients are positive, so their contribution including the constant is
\[
 R_m=(m-1)(m-2)/2-(m-2)\sum_{i=1}^m\delta_i.
\]
An exterior factor of weight \(u\) can decrease this by at most \(u-\sum_i(u-\delta_i)_+\le\min_i\delta_i\). Below exponent .255 this loss is nonpositive since \(u\ge.29140\), \(\delta_i\le.14952\) and \(m\ge3\). Exterior mutual pair terms are nonnegative.

A separate finite check dispenses with this relaxation. Enumerate every sorted bin tuple of length \(3\le r\le8\) with at least three small positions and with the sum of its closed bins containing 1. There are 52236 tuples. Endpoints outside those closures are negligible after the initial removal of small inputs, since on retained inputs the total exponent tends uniformly to 1. Compute \(DE\) directly by summing the original pair and triple coefficients. It is zero except possibly at seven factors with six small, or at eight factors. On the limiting product section only 198 seven-factor bins and 34 eight-factor bins have both positive volume and positive excess.

Write \(\ell_i\) for lower endpoints in thousandths, \(b_i\) for bin widths in the same units, \(h=1000-\sum_i\ell_i\), and \(M\) for the product of factorials of equal-bin multiplicities. The weighted section mass is bounded above by
\[
 \frac{1000E}{M(r-1)!\prod_i\ell_i}
 \sum_{A\subseteq\{1,\ldots,r\}}(-1)^{|A|}
 \bigg(h-\sum_{i\in A} b_i\bigg)_+^{r-1}.
\]
Indeed all denominators can be bounded at the left endpoints and the remaining volume follows by inclusion-exclusion on a simplex in the first \(r-1\) coordinates. One works over the full labelled slice before dividing by \(M\).

For both lengths a smallest label has exponent between \(.120\) and \(1/7\). Use this label for the first variable and the direct upper placement at level approaching \(.600\) from below. Sifting the shift to exponent \(.300\) bounds its prime indicator from above after the initial removal. The uniform price is \(2/.600=10/3\) in the limit. Product localization permits this application on each fixed bin tuple and controls the boundary displacement of the last label. If a weight exceeds one, first divide it by a fixed common upper bound and restore this factor after the estimate.

Summing the slice bounds and multiplying by \(10/3\) costs at most \(3917366231\) units of \(10^{-18}\) after rounding up. With the finest lower estimate this proves an incremental deduction of \(31346427829518\) units. A weaker check charges the worst exterior bin on each six-small box at seven factors and the maximum possible payment on the entire eight-factor simplex. Its combined charge is \(23596003030\) units. Use just one charge.

## Independent computation of the payment

The second enumeration fixes the number and bins of the small factors first. It counts each triple type by multiplying the binomial coefficients for its required multiplicities. It computes the remainder of \(R\) by inserting the outer factors in decreasing bin order, starting from \(R_m\). Of the 52,236 profiles, 20 have length four, 1,135 length five, 39,592 length six, 11,422 length seven and 67 length eight.

For every positive excess split each coordinate into intervals of one thousandth. Let \(a_i\) count the ways to choose the lower integer offsets with sum \(i\), by multiplying \(1+z+\cdots+z^{b_l-1}\) over positions \(l\). In the volume formula replace the alternating sum by
\[
 \sum_{j=1}^{r-1}a_{h-j}A(r-1,j-1),
\]
taking out-of-range coefficients as zero. Here \(A(n,k)\) is an Eulerian number. Indeed the unit cube section of sum \(j\), projected by deleting the last coordinate, has volume equal to this number divided by \((r-1)!\), by the unit-width simplex formula of v8 Part IX. The code uses the positive Eulerian recurrence. Both algorithms give identical rational masses at each length.

At the three reported meshes the integer cell numerator fits signed 128-bit arithmetic, since \(q\le.05N\). The denominator is bounded by \(6N^5\). All accumulated floors at fixed mesh fit signed 64-bit arithmetic, as the integral is at most \(4(.025)(.02/.12)^3/.24^2<.01\). The independent implementation uses arbitrary precision on the numerator.

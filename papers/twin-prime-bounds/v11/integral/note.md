# Integrating the three prescribed factors by plane sections

We give rational lower and upper bounds for the continuous integrals in v9 Part III. The calculation first integrates one coordinate exactly. The remaining domains consist of 45 triangles at bin width .005 or 2,138 triangles at bin width .001. The tabulated numbers are **before multiplication** by the triple coefficients.

## Which count receives this estimate

Put \(a=.120\). For three distinct factors of the shifted integer with exponents \(x>y>z\) in \([a,.140)\), let \(s=x+y+z\) and
\[
 T(p)=\min((1+p)/2,1-3p/2),\quad
 J=\max(T(x+y),T(x+z),T(y+z)),\quad v=J-s-2a .
\]
On each ordered bin the integral is
\[
 I=\int_{v>0}\frac{2\log(1+v/a)}{2a+v}\frac{dx\,dy\,dz}{xyz}.
\]
This uses \(0<v\le.025\), so the normalized lower sieve function has its elementary formula. The integral is a lower estimate for the normalized count in the liminf. Bounding \(I\) from above helps assess numerical accuracy but gives no upper bound on that count.

Indeed fix \(\theta>0\), keep \(v\ge2\theta\), and take total level \(J'=J-\theta\). Partition into finitely many regions of fixed maximizing pair and active affine branch. The cumulative square tests through the three prescribed factors have left sides at most \(.280,.420,.560\), whereas \(J'>.600\). For the chosen pair of sum \(p\), \(J'<T(p)\), and the only remaining prescribed exponent has twice its value at most .280, below \(1-J'\). The prescribed selection of v8 Part IV therefore applies with common strict margins. The residual \(J'-s\ge2a+\theta\) covers the first square test of the lower tail, with the even cubic tests covering their position and the next one. The odd cubic tests give all square tests for the upper tail. This establishes both supports needed for the split lower estimate.

Apply v9 Part IV to each of the fixed regions, with cofactor cutoff \(a\). At fixed margins first let \(X\) tend to infinity, taking the localization mesh to zero with its stated bound. Then send the small-prime parameter to zero and finally \(\theta\) to zero. The ordinates are bounded, the inequalities defining the regions are affine, and ties of distinct formulas lie on null planes. Selection is fixed per region, with no extra factor for the three possible pairs. Ordering counts each unordered triple of distinct primes once. Additional prime factors above the cutoff are allowed. The old principal term has third exponent below \(a\). The multiplicity charge on complete products still requires its own upper estimate.

## Ordered coordinates and the winning pair

Let \(m=1\) or 5 and rescale each exponent \(t\) to \(X_t=200m\,t-24m\). Bin indices are integers from 0 to \(4m-1\). With a chosen pair, let \(P\) be the sum of its two transformed coordinates and \(B\) the omitted coordinate. Write the pair as \(U,P-U\) in decreasing order. The Jacobian of this last linear change has absolute value one. With \(S=P+B\), the chosen score for \(V=400m\,v\) is
\[
 \min(8m-S-B,\ 16m-5S+3B).
\]
Thus the first arm is active when \(P\le2m\) and the second when \(P\ge2m\).

On the first arm, any alternative omitting a larger coordinate has first score no larger. For a smaller omitted coordinate \(C<B\) the first score would be larger. Its second score must therefore be at most the chosen score, or equivalently
\[
 C\le B+4(P-2m)/3.
\]
It suffices to check the largest smaller coordinate if present. On the second arm a smaller coordinate already loses. The smallest larger coordinate, if present, must satisfy \(C\ge B+4(P-2m)\). These comparisons cover the maximum without overlap except at ties.

Suppose the pair has bin indices \(i,k\) and the omitted index is \(b\). Begin with \(P\in[i+k,i+k+2]\), \(B\in[b,b+1]\) and
\[
 \max(i,P-k-1,P/2)\le U\le\min(i+1,P-k).
\]
Place \(B\) in its specified order position relative to \(U,P-U\), impose the preceding comparison and choose the arm. All bounds on \(U\) are affine in \(P,B\). Intersect the half-planes on which particular lower and upper bounds \(L,H\) are the tightest, requiring \(H\ge L\). Identical forms are merged. The code checks on every bin triple that the sum of the integrals of \(H-L\), before clipping to \(V>0\), equals the reciprocal product of factorials of equal-bin multiplicities. The ordering has thus already been imposed. There is no further factorial divisor.

Clip to \(V>0\) and triangulate. Write \(A=24m\). Partial fractions in \(U\) give the following integrand relative to \(dP\,dB\).
\[
 \frac{800m\,\log(1+V/(48m))}{(96m+V)(A+B)(2A+P)}
 \left(\log\frac{A+H}{A+L}+
       \log\frac{A+P-L}{A+P-H}\right).
\]
For example, the two denominators depending on \(U\) have constant sum \(2A+P\). This gives the last denominator and both logarithms.

## A polynomial with a uniform error bound

Factor out \(8/((A+b)(2A+i+k))\) and expand the three remaining reciprocals \(1/(1+h)\) at
\[
 h=\frac{V-4m}{100m},\quad \frac{B-b}{A+b},\quad \frac{P-i-k}{2A+i+k}.
\]
For the first logarithm use
\[
 \log(13/12)+\log(1+(V-4m)/(52m)).
\]
In the two log ratios expand four logs around \(A+i\) for \(L,H\) and \(A+k\) for \(P-H,P-L\). The constant logs cancel. Insert the variable \(t\) multiplying each affine perturbation before expanding. Through degree \(d\) in \(t\) the result at \(t=1\) is a polynomial of total degree at most \(d\) in \(P,B\). For the rational approximation to \(\log(13/12)\) take the first 12 terms of twice the atanh series at \(1/25\). Its error is at most
\[
 E_0=\frac{2}{25\cdot25^{25}(1-25^{-2})}.
\]

Here \(0\le V\le8m\). The first logarithm has absolute coefficient bounds \(r^n\) with \(r=1/13\), including the constant term. All seven other perturbations have absolute value at most \(q=1/24\), checked at every triangle vertex. Thus the four-log combination has coefficient bounds \(4q^n\), and each of the three reciprocals has bounds \(q^n\). For the product the coefficient bound is \(4r^n(1-q/r)^{-4}\), by summing the geometric majorants for those last four factors. A uniform bound on the omitted part, including the constant error, is
\[
 \frac8{2A^2}
 \left(\frac{4r^{d+1}}{(1-r)(1-q/r)^4}+
       \frac{4E_0}{(1-q)^4}\right).
\]
Multiply by the area of each triangle. Some projected triangles may intersect, so all areas enter with multiplicity.

## Exact integration and checks

On a triangle use the barycentric lattice \((p,q,r)/d\) for nonnegative integers summing to \(d\). The cardinal polynomials are products of the three binomials \(\binom{d\lambda_j}{p_j}\) in the barycentric coordinates. Their means follow from
\[
 \mathbb E(\lambda_1^i\lambda_2^j\lambda_3^k)
   =\frac{2\,i!\,j!\,k!}{(i+j+k+2)!}.
\]
The code verifies the resulting rule on every monomial in two variables through degree \(d\). It evaluates only the approximating polynomial at the nodes, using integer scaling and exact rational arithmetic. Signed weights therefore incur no amplification of the remainder bound, which is integrated separately over the triangle.

The files coarse.txt and fine.txt list the three descending indices, the number of triangles, and outward-rounded lower and upper numerators at scale \(10^{24}\). Zero integrals are omitted.

| Bin width | Degree | Ordered bins | Positive | Nodes | Maximum interval width |
|---:|---:|---:|---:|---:|---:|
| .005 | 20 | 20 | 10 | 10,260 | \(13\cdot10^{-24}\) |
| .001 | 19 | 1540 | 468 | 448,980 | \(9\cdot10^{-24}\) |

The sum of fine enclosures intersects the coarse enclosure in every coarse block. For coefficients with denominator \(10^5\), multiply each lower numerator by the corresponding integer coefficient and divide the total by \(10^{11}\), rounding down for the deduction at scale \(10^{18}\). Use upper numerators and round up for an upper estimate of the same integral.

Run `python3 -B verify.py --full` to rebuild both tables. With no option the script checks both tables against each other and rebuilds the coarse calculation. The optional arguments `--coefficients PATH` and `--witness PATH` compute the weighted enclosure from a fine coefficient file and check separate mesh lower bounds, respectively. All code uses the Python standard library.

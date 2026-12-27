# A sharper enclosure of the baseline and the three-factor correction

Use the notation of the [starting weight](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/note.md). For this control calculation the weight and the functions \(T,L,H\) in that calculation are unchanged. We sharpen the estimates of \(B\), \(C\), and the loss from using the cutoff \(h=10^{-3}\). All results here concern real integrals. The distribution argument is separate.

## Sieve functions

Use \(F,f\) divided by \(e^\gamma\), so \(F(s)=2/s\) initially. On \(s\ge 1\), \(F\) is decreasing and convex. On \(s\ge2\), \(f\) is increasing and concave. For the convexity, use
\[
 sF''(s)=f'(s-1)-2F'(s)\quad(s>3).
\]
The corresponding equation for \(f''\) on \(s>2\) has the opposite sign. Derivatives match at the interior knots on these ranges, and \(|F''|,|f''|\le6\) on each smooth piece. For example \(-2\le F'\le0\), \(0\le f'\le1\) on the indicated domains by the differential equations. The increasing concave extension \(\bar f\) obtained by using \(s-2\) below 2 is a global minorant of \(f\), since \(f'(2+)=1\).

The integer code uses the table recurrence of the starting weight with mesh \(1/M,\ M=200000\), scale \(Q=10^{13}\), and endpoint 12. The trapezoid error per stage after division by \(s\) is at most the sup error from the preceding range through \(s-1\), plus \(1/(2M^2)+1/Q\). Thus 2000 units of \(1/Q\) bound the total error. The code interpolates between adjacent nodes. For a lower bound on \(\bar f\) use the chord and subtract 2001 units. For an upper bound on \(F\) use the chord and add 2001 units. The extra unit covers integer division of either sign. For an upper bound on \(f\) above 2 add 2190 units to its chord, since \(6Q/(8M^2)=187.5\). For \(s\ge12\) use the respective outward endpoints \(f(12),F(12)\) as lower and upper bounds.

## The baseline

Write \(t=(i+x)/N\), \(u=(j+y)/N\) with \(x,y\) in the unit interval. All breakpoints of \(L\) and the weights are aligned with the grid. Set
\[
 m_i=\frac2{2i+1},\qquad M_i=\frac{2i+1}{2i(i+1)} .
\]
Convexity gives \(m_i\le\int_0^1 dx/(i+x)\le M_i\). Normalizing the decreasing density \(1/(i+x)\) shifts the mean of any decreasing function upward compared with the uniform distribution. This follows by integrating the product of the two differences over two independent copies of the interval. For increasing functions the direction reverses.

For the subtracted term the sieve function \(f((L(t)-t)/a)\) is decreasing and concave in a cell. Its argument throughout is at least \(5/2\). The integral with measure \(dt/t\) is bounded below by \(m_i\) times the mean of the two endpoint values. For the positive two-variable term \(F((L(t)-t-u)/a)\) is increasing and separately convex in a cell. For \(i>j\) the integral with measure \(dt\,du/(tu)\) is at most \(M_i M_j\) times the mean of its four corner values. For \(i=j\) use the maximum at the upper corner times \(M_i^2/2\) by symmetry of the measure. These inequalities give the bounds used in the baseline calculation.

## Weighted integration of the correction

For \(v=(k+z)/N\) put \(r=1/(k+z)\). In an ordered full box \(i>j>k\), the measure \(dt\,du\,dv/(tuv^2)\) becomes
\[
 N\,\frac{dx\,dy\,|dr|}{(i+x)(j+y)} .
\]
After normalization it is a product measure with \(r\) uniform between \(1/(k+1)\) and \(1/k\). Its total unnormalized mass is at most \(N M_i M_j/(k(k+1))\). We bound the expectation of the nonnegative difference \(f(s_0)-f(s_H)\) before multiplying by this upper mass, where
\[
 s_A=\frac{A-t-u-v}{v},\qquad s_0=s_{5/8}.
\]

**First term.** If \(s_0\le2\) everywhere discard the cell. If it reaches both sides of 2 use its largest value, at the lower corner. Otherwise Jensen's inequality bounds the expectation of \(f(s_0)\) above by
\[
 f\left(\left(\frac{5N}{8}-\frac{1}{M_i}-\frac{1}{M_j}\right)
             \frac{2k+1}{2k(k+1)}-1\right).
\]
Indeed the weighted mean of \(i+x\) is \(1/\int_0^1 dx/(i+x)\ge1/M_i\), and similarly for \(j+y\).

**Second term.** Use the four unconditional candidates in \(H\) and each of the two conditional candidates whose defining inequality holds at the upper corner. Each test margin is decreasing in every variable, since all slopes of \(T\) are at most \(1/2\). Every selected \(A\) is the minimum of affine functions. The expression \(s_A\) is therefore separately concave in \(x,y,r\), since for an affine \(A=\alpha+\beta t+\delta u+\eta v\) its value is
\[
 r\big(N\alpha+(\beta-1)(i+x)+(\delta-1)(j+y)\big)+\eta-1 .
\]
It is decreasing in \(x,y\) because \(\beta,\delta\le1/2\). These properties pass to \(\bar f(s_A)\). Replacing both reciprocal weights by uniform probability first gives a lower bound. Applying the chord inequality successively in the three variables then gives
\[
 \mathbb E f(s_H)\ \ge\
 \max\left(0,\ \max_{A}\frac18
     \sum_{\text{eight corners}}\bar f(s_A)\right).
\]
The same candidate must be used at all eight corners for a given sum. The program skips candidates when their interval upper bound is below a guaranteed level. Omitting a candidate only weakens the lower bound. If the guaranteed lower level gives argument at least 12 everywhere, the table endpoint suffices.

**Partial boxes.** When adjacent indices coincide, take the maximum of \(f(s_0)\) at the lower corner and the minimum of the selected estimate for \(f(s_H)\) at the upper corner. To check the latter choice, increasing \(t,u\) cannot increase a selected argument. Increasing \(v\) cannot increase a positive value of \(f(s_A)\), since \(A\) has slope at most \(1/2\) in \(v\). In particular if \(s_A>2\) at the upper corner then moving \(v\) down preserves the same lower bound. Otherwise use zero.

For \(i=j>k\) the measure has exactly half the full mass. For \(i>j=k\) or \(i=j=k\), first bound one factor \(1/v\) by \(N/k\), leaving the symmetric measure \(dt\,du\,dv/(tuv)\). The ordering then gives the factor \(1/2\) or \(1/6\), respectively. Using \(\int_0^1 dz/(k+z)\le 1/k\), this replaces \(k(k+1)\) by \(k^2\) in the mass upper bound before applying the ordering factor. Using a symmetry factor alone with the original nonsymmetric density could underestimate the mass.

**Subdivision.** The program can bisect each axis when a test for the conditional candidates changes, the \(s_0=2\) plane is crossed, or indices coincide. Subdivision retains all ordered child boxes and preserves the bin boundaries. At any fixed depth the terminal rules above apply, so missing a possible subdivision cannot invalidate the estimate.

## The cutoff and integer checks

For \(G(s)=s(F(s)-f(s))\), the identity
\[
 (s-1)G(s)=\int_{s-1}^s G(y)\,dy\qquad(s\ge2)
\]
and \(G=2\) on \([1,2]\) give \(0\le G(s)\le2\) for all \(s\ge1\). Indeed \(G'(s)=-G(s-1)/(s-1)\) and a first zero would contradict the integral identity. Induction on the integer \(m\ge1\) now gives \(G(s)\le 2/(m-1)!\) on \(s\ge m\). At the original cutoff every actual and reference argument at lengths zero through two is at least 70. The empty prefix has level .49 or .625, while the other levels are at least .5 and the positive two-factor terms have \(t+u\le.43\). The comparison of the cutoff terms thus loses at most
\[
 1000\left(1+\log275+\tfrac12\log^2 275\right)\frac{2}{70!}<10^{-50}.
\]
This replaces only the cutoff allowance of the first three steps. Subsequent Buchstab expansions at their parent levels are integral identities and incur no additional such comparison.

All positive cell contributions are rounded up separately at scale \(10^{18}\), and the subtracted baseline contributions are rounded down. The code uses signed 128-bit integers for the weighted products and sums. In the correction, the finest denominator is at most 32000, \(i,j<8000,\ k<4000\). The denominator for the Jensen argument is at most \(16(16001)^2(4001)^2<7\cdot10^{16}\). The weighted cell numerator is below \(10^5\cdot32000\cdot7\cdot(8\cdot10^{13})\cdot16001^2<10^{33}\). The unscaled baseline mesh is at most 200000 and adjacent table differences are checked in the program. All terminal cell bounds fit the checked 64-bit output range. Sums of those bounds fit the 128-bit accumulators even using the crude cell count \(32000^3\). Compile with assertions enabled.

~~~sh
g++ -O3 -std=c++17 -fopenmp precision.cpp -o precision
export OMP_NUM_THREADS=2
./precision 1000 1 20000
./precision 4000 2 60000
./precision 8000 2 100000
~~~

The first argument sets the initial grid for \(C\), the second its maximum bisection depth, and the last the grid for \(B\). In units of \(10^{-18}\), the outward bounds are

| Initial grid | Depth | Baseline grid | Upper numerator for \(B\) | Upper numerator for \(C\) |
|---:|---:|---:|---:|---:|
| 1000 | 1 | 20000 | 3050827220172837664 | 47727333154517105 |
| 4000 | 2 | 60000 | 3050827134774931728 | 47178108582113518 |
| 8000 | 2 | 100000 | 3050827128089431120 | 47153536343122023 |

Rounding the cutoff allowance up to one unit of \(10^{-18}\) gives the combined bound
\[
 B+C+\text{cutoff cost}\ \le\ 3.097980664432553144.
\]
This original-weight control replaces the earlier total 3.099006996887237977. All further changes in the fourth and later terms and in the switched term must be assessed separately.

For a diagnostic comparison, run `python3 audit.py` with Python 3.11 or later. The test evaluates 2000 cells in the closed-form range \(2\le s_0\le4\) at the largest reference argument of each box. It uses 50-digit decimal computations and \(f(s)=2\log(s-1)/s\) on that range, including a separate evaluation of tied cells. The sampled kernel passes all 2000 comparisons. These samples do not enter the integer proof.

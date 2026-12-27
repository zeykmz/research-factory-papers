# Independent evaluation of the third correction

We recompute the v9 correction on its actual range \(h\le v<.120\), \(v<u<t<.250\), \(h=.001\). Set \(H=5/8\), \(T(x)=\min((1+x)/2,1-3x/2)\) and \(s_A=(A-t-u-v)/v\). With a common coefficient \(1/7\) per pair of bins, the integrand is
\[
 \frac{f(s_H)-f(s_{H_0})}{7tuv^2}.
\]
Here \(H_0\) is the maximum of \(T(t),T(t+u),T(t+u+v),\min((5-3v)/8,1-2u)\) and the two conditional candidates \(T(t+v),T(u+v)\) described below. We check this quadrature, taking the mathematical choice of the available levels from the preceding proofs.

## Result

The independent program uses no earlier source file or tabulated values. Its outer sweep starts at the last exponent. For a grid of denominator 8000 the lower indices satisfy \(8\le k<960\), \(j\ge k\) and
\[
 j\le i<\min(2000,8000-4j,5000-j-3k).
\]
This solves the ordering, support and activity inequalities. The verification checks \(t+4u\le1\) at all upper bin corners having positive v9 pair weight. Cells meeting the upper support boundary can be charged in full since the difference is nonnegative.

There were 924,679,064 initial cells, 27,317,575 subdivisions and 1,085,767,237 active terminal cells. All 1,275 ordered pair bins match the v7 initial grid less the v9 strip, including 63 zero bins. The unweighted integer sum is 17417370144675643. Multiplying each row by \(7G(t,u)\) for the v9 weights gives
\[
 \frac{1248218274147042719003}{25000}
\]
in units of \(10^{-18}\), with ceiling **49928730965881709**. This directly evaluates the remaining initial correction. When using this value, the removed strip charge cannot be subtracted a second time. The corresponding strip deductions must still be withdrawn.

## A separate enclosure of all sieve ordinates

Use \(M=200000\), \(Q=10^{13}\). The table under test uses trapezoidal sums of the delayed function rounded at the resulting nodes. We reconstruct it by doubling interior prefix sums. Independently build a companion approximation at scale \(S=10^{18}\) with endpoint derivative corrections. For \(F\) integrate the delayed function \(g=f\) from 2 to \(b=s-1\) with initial numerator 2. For \(f\) integrate \(g=F\) from 1 to \(b\) with initial numerator zero. Before the relevant integration starts use just the initial numerator. Divide the result by \(s\).

For the companion construction subtract
\[
 \frac{g'(b)-g'(a+)}{12M^2}
\]
from the trapezoidal integral on \([a,b]\), with \(a=2,1\) respectively. The initial derivatives are \(1,-2\). At an endpoint \(b=m/M\), use \(g'(b)=(g_{\rm other}(b-1)-g(b))/b\), taking the absent lower function as zero. This uses only earlier nodes. In the doubled prefix numerator the correction is the derivative difference divided by \(6M\) with reversed sign. The endpoint derivative at scale \(S\), this last division and the final division by \(2Ms\) all truncate toward zero.

The corrected rule integrates cubics exactly. On each mesh interval the fourth derivatives are bounded by 240, since differentiating the delay equations gives bounds \(2(r+1)!\) at orders \(0\le r\le4\) on smooth pieces. Integer knots lie on the grid and the required first derivatives match across interior knots of the integration ranges. Taylor expansion at the left endpoint gives local error at most
\[
 240 M^{-5}(1/120+1/48+1/72)<12M^{-5}.
\]
The terms bound respectively the integral, endpoint value and endpoint derivative remainders. The total scaled error is below \(120S/M^4<1/10\). Given earlier errors at most \(E\le36\) in companion units, the endpoint derivative error is at most \(2E+1\), contributing at most \((2E+1)/(12M^2)\). After division by \(s\) the old ordinate errors contribute at most \(E\) because the trapezoidal weights are nonnegative and the integration length is smaller than \(s\). The two remaining truncations cost less than two units. Thus the next unit interval in \(s\) needs at most \(E+3\), and 36 suffices throughout.

Comparison at all 2,200,001 nodes of each function gives absolute errors at most \(3.80364,10.25143\) in units of \(1/Q\) for \(F,f\). For the shape properties, \(L=s(F-f)\) satisfies \((s-1)L(s)=\int_{s-1}^s L(y)\,dy\) above 2 by differentiation and the value at 2. Hence \(L\) stays positive. The delay equations then preclude a first reversal of either monotonicity, starting from the elementary branches. Thus \(F\) decreases, \(f\) increases above 2, and the differentiated equations give concavity of \(f\) on \([2,\infty)\) and \(|f''|\le6\) on its smooth pieces. These monotonicities also give the zeroth-order bound used above.

## Cell inequalities and arithmetic

For a conditional candidate \(T(x)\) with omitted coordinate \(y\), \(T(x)>x+2y\) is equivalent to \(x+4y<1\) and \(5x+4y<2\). Test the upper corner to admit it throughout the cell. Bisect each coordinate at most twice on ties, a change of conditional mask, or a crossing of \(s_H=2\). On the final cell omitting a candidate only increases the bound. The two affine arms provide lower and upper bounds by taking their endpoint extrema. A candidate whose upper bound lies below the largest lower bound can be omitted. An available lower level of at least \(t+u+13v\) throughout permits the terminal table bound directly.

On a fully ordered box put \(p=Nt,q=Nu,r=1/(Nv)\) and \(B_i=(2i+1)/(2i(i+1))\). The normalized measure has independent reciprocal densities in \(p,q\) and uniform density in \(r\). Its unnormalized mass is bounded by \(NB_iB_j/(k(k+1))\) by the reciprocal chord. If \(s_H\ge2\) throughout, Jensen and \(\mathbb E p\ge1/B_i\) bound the reference mean above by \(f\) at
\[
 (5N/8-1/B_i-1/B_j)\frac{2k+1}{2k(k+1)}-1 .
\]
Across 2 use the largest argument. For each fixed available candidate \(A\), extend \(f\) below 2 by \(s-2\). The resulting \(f(s_A)\) is separately concave in \(p,q,r\) as a concave increasing function of a minimum of affine forms in each variable. It decreases in \(p,q\), so replacing the reciprocal densities by uniform densities decreases its mean by the covariance inequality. Three chords give the average of eight corners as a lower bound. Maximize those means and zero.

At a tie use extreme corners, lower for the reference argument and upper for the subtracted level. Indeed \(A>t+u+(1+s)v\) for fixed \(s\ge2\) persists when the coordinates decrease. Divide by the product of factorials of equal-index multiplicities. If \(j=k\), first bound one factor \(1/v\) by \(N/k\) to restore symmetry, and use \(B_k\le1/k\). Thus the mass denominator \(k(k+1)\) becomes \(k^2\).

Lower chords subtract 12 table units for node error and truncation. Upper chords add 201 units, covering 11 units of node error, \(6Q/(8M^2)=187.5\) of curvature and integer division. Beyond 12 the two endpoint ordinates agree and monotonicity permits a margin of 11. Every cell contribution rounds upward.

At \(N\le32000\), \(i,j<8000\), \(k<3840\), the Jensen denominator is below \(7\cdot10^{16}\). The argument numerator and its scaling use signed 128-bit integers. Small endpoint operations fit signed 64 bits since \(8N\le256000\), the negative-extension products are below \(3\cdot10^{18}\), and adjacent table jumps are checked to be at most \(110000000\). The companion prefix is below \(10^{26}\), and cell products below \(10^{33}\). Each child sum has at most eight terms below \(10^{18}\). The 128-bit bin sums and grand total are bounded even by \(32000^3\cdot10^{18}\). The verified grand total is below \(10^{18}\), so every partial sum of the nonnegative v9 terms fits signed 64 bits.

## Reproduction

Run `python3 -B verify.py --full` in this directory. This builds the two meshes, checks the small case with the undefined-behavior sanitizer and compares every production row and diagnostic. The compiler needs C++17, OpenMP and signed 128-bit integers. The program uses up to three threads. With no option the script rebuilds just the small case after comparing the production files. The ledger-only option is `--ledger`.

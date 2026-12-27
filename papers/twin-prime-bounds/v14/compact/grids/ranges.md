# An independent calculation of the two cell floors

The second implementation keeps the explicit subset traversal of v12. It evaluates both full cell prices on every contributing cell, including cells that intersect selected cubes. Only the final difference on disjoint cells enters the additional deduction. The first two columns of prices are controls. They cannot both be credited.

## Density calculation

Let \(Q=10^{13}\) be the ordinate scale and \(R_0=10^8\) the density scale. For a lower coordinate index \(k\), write \(x=2k+1\). Then
\[
 (k+1)\log((k+1)/k)
 = (x+1)\operatorname{arctanh}(1/x)
 \ge 1+\frac{3x^2+x+1}{3x^3}.
\]
All terms beyond the first two in the series are positive. In decreasing index order apply
\[
 R\ \longleftarrow\ R+\left\lfloor R\frac{3x^2+x+1}{3x^3}\right\rfloor
\]
starting at \(R_0\). The additive form uses only a small numerator and is exactly the same downward rounding as multiplying by the full rational lower factor. Thus \(R/R_0\) is at most the product of the exact one-dimensional integrals. When indices tie, the symmetry of the product on the whole run gives precisely that same normalized average on the ordered simplex. The integration over the simplex still requires the run factorial in the volume.

Let \(K=D-1\), \(s\) the sum of the first \(K\) indices, \(r\) the last index and \(t\) the preceding one. If \(t>r\), take \(K\) density steps. If \(t=r\), take \(D\) steps, retaining one inverse power of the final variable in the symmetric product and taking the other at its minimum.

Write \(I\) for the nonnegative pointwise lower value, \(2P\) for the sum of the two reflected lower values and \(M\) for the greater of the reciprocal-coordinate lower means. These are in ordinate units. On a tied cell the latter mean is unused and \(P=I\). For \(t>r\) put
\[
 C=\max(2rP+2I,2(r+1)M),\qquad A=2(r+1)I,\qquad m=K,\quad b=2s+K .
\]
For \(t=r\) put \(C=A=2rI,\ m=D,\ b=2(s+r)+D\). Then the two cell floors are
\[
 \left\lfloor\frac{10^5 N}{V}
 \left(C + A\frac{m^2}{b}\right)\right\rfloor,\qquad
 \left\lfloor\frac{10^5 N}{V}
 \left(C + A\frac{R-R_0}{R_0}\right)\right\rfloor ,
 \quad V=14r(r+1)^2\prod_{a\le K}(k_a+1)\prod_j n_j! ,
\]
where \(n_j\) are the multiplicities of all \(D\) indices. In the first case the baseline already treats the final inverse square, so only the residual earlier density multiplying \(I\) is changed. Take the larger integer as the new cell payment. This compares two lower bounds for the same integral and does not assume that the rounded density always wins.

## Integer ranges

Use \(200\mid N\) and the limits \(4800,2000,1000,800\) for depths four to seven. Then \(4\le k\le1199\) and \(9\le x<2400\). Each rational factor is at most \(9/8\), since \(1/x+1/(3x^2)+1/(3x^3)\) decreases and at 9 is less than \(1/8\). Therefore
\[
 R\le(9/8)^7 R_0 < 230000000,\quad
 R(3x^2+x+1)<4\cdot10^{15},\quad
 3x^3<4.2\cdot10^{10}.
\]
All three fit signed 64 bits. The array has 1200 slots. The indices in the overlap enumeration fit signed 32 bits since the largest endpoint product is at most \(800N\). The largest possible last index is below \(3N/25\le576\), within the 820 slots of the v12 arrays.

The level, mask and ordinate calculations are unchanged from v12. In particular every nonnegative increment is at most \(2Q\). Hence \(C,A\le4Q(r+1)\) and \(A\le C\). The original density ratio is at most \(1+D/9\le16/9\). For the new price a numerator and denominator bound before division is
\[
 10^5 N\cdot 4Q(3N/25)\cdot230000000,\qquad
 14D!\,(N/4)^{D+2}R_0.
\]
The old price fits the same bounds since \(b+m^2<R_0\). The respective bit lengths of the two bounds are \(111,109,107,106\) and \(97,101,104,112\). Both products use signed 128 bits.

Before the final floor, and in ordinary normalized units, either payment is at most
\[
 \frac{2N}{7r(r+1)}\,\frac{23/10}{\prod_{a\le K}(k_a+1)\prod_j n_j!}.
\]
Each of the first two reciprocal sums on one leading bin is below \(\log(5/4)<.224\). The next \(K-2\) indices are ordered between \(.020N\) and \(.120N\). Keeping just their internal multiplicities bounds their reciprocal sum by \((\log 6)^{K-2}/(K-2)!<1.8\). The sum of \(1/(r(r+1))\) starting at \(N/50\) is \(50/N\). Thus the total in each bin in integer units is less than
\[
 10^{18}\frac{100}{7}\frac{23}{10}(.224)^2(1.8)<3\cdot10^{18}.
\]
All partial additions within one bin are nonnegative and fit signed 64 bits. For an individual cell the same payment bound using \(r\ge N/50,\ r+1\ge5,\ k_a+1\ge5,\ K\ge3\) is less than one in normalized units. The second program accumulates totals in signed 128 bits and checks them before conversion. The first uses signed 64 bits for the final sums. The sum of the nonnegative rows recomputed in unbounded integers is checked below the 64-bit limit, proving that all partial sums fit.

## Independent overlap and sign checks

For each selected index \(a\) of denominator 800, enumerate indices \(i\) beginning at \(\lfloor Na/800\rfloor\) while \(800i<N(a+1)\). This is equivalent to positive intersection in one coordinate. Apply it in the three coordinates, preserve order and sort the resulting third-index lists by leading pair, removing duplicate entries. This computes the full union of forbidden triples, even at the two denominators not divisible by 800. A cell contributes to the last column only if its triple is absent. No arithmetic on rounded weighted totals is needed inside the generator.

For each nonzero row, the five columns are leading bin indices, sum of prior floors, sum of new floors, and difference on disjoint cells. The six-field footer gives the depth, grid denominator, cutoff index and three column sums. At \(N=200\), compiling with TRACE_CELLS and one thread also gives the cell operands for a rational replay. The first diagnostic line contains the grid denominator, number of leading pairs in the forbidden list, and the counts of forbidden triples before and after removing repetitions.

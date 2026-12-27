# A single five-dimensional subtraction for the twin-prime count

Let \(\pi_2(X)\) count primes \(p\le X\) for which \(p+2\) is prime and let \(C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})\) over primes. With the distribution input specified below we obtain
\[
 L_2=\limsup_{X\to\infty}\frac{\pi_2(X)\log^2 X}{2 C_2 X}
 \ \le\ 3.176734156792086133.
\]
This estimate is weaker than the extended bound of this series. The purpose here is independent checking. The computation requires only three short programs on one weight file. The fourth step costs no grid. The only gain uses just the elementary part of the lower sieve function. This upper estimate is compatible with finitely many twin primes.

## Arithmetic input

Use the [signed estimate](signed.md), [split sieve and localization](sieve/note.md), [placement lemma](base/placement.md) and [principal calculation](base/principal.md) included here. They are the corresponding arguments of the compact calculation in version 14. They use [Pascadi, arXiv:2505.00653v2, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20) and the classical results stated in the signed estimate. All limiting levels are approached from below. We use \(F(s)=2/s\) on \([1,3]\), \(f(s)=0\) up to 2 and the delayed equations thereafter. On \(2\le s\le4\),
\[
 f(s)=2\log(s-1)/s.
\]
It is increasing and concave there. Indeed \(sf'=2/(s-1)-f>0\) since \(s/(s-1)>\log(s-1)\) through 4, and \(sf''=-2/(s-1)^2-2f'<0\). Beyond 4 use only monotonicity to compute the gain.

Write \(G=(w(t_1)+w(t_2)-1)_+\), with the heights in base/weights.txt divided by \(10^5\) and weight one below .120. Write \(\sigma_i=\sum_{l\le i}t_l\). Use exactly the third level \(H=H_0\) of the principal calculation, including both conditional choices. The initial estimate is \(B+C+10^{-18}+10 M_*/3\). Apply localization with unit coefficient on each labelled product profile, restoring its nonnegative deficit afterwards. The deficit need not be bounded by one. We use the empty-prefix upper estimate for the product calculation throughout.

## Keep the fourth level fixed

Take \(b=.020\). Restrict to
\[
 b\le t_5<t_4<t_3<t_2<t_1<.250,\quad
 t_3<.120,\quad G>0,\quad H>\sigma_3+2t_3.
\]
For a nonempty subset of the five positions, let \(A\) be its sum and \(c_1,\ldots,c_l\) the unselected entries up to the last selected position, in order. Put
\[
 M=\max_i\left(\sum_{j<i}c_j+2c_i\right),\qquad
 D=\min\{(1+A)/2,1-3A/2,1-M\},
\]
using zero for the empty maximum. Take \(V\) to be the maximum of \(H\) and all \(D\). It suffices to search subsets meeting the first four positions. Our only deduction is a lower bound on
\[
 I=\int \left[f\left(\frac{V-\sigma_5}{t_5}\right)
                -f\left(\frac{H-\sigma_5}{t_5}\right)\right]
                 \frac{G}{t_5}\prod_{i=1}^5\frac{dt_i}{t_i}.
\]

Expand the negative third term to cutoff \(b\) by the least-prime identity. Keep the boundary at level \(H\). Each fourth child has positive sign and \(H-\sigma_4>t_4\), since \(2t_4<2t_3<H-\sigma_3\). Expand this child down to the same cutoff, again estimating its boundary at \(H\). With \(\Phi_+(d,y)=F(d/y)/y\) and \(\Phi_-(d,y)=f(d/y)/y\), the exact model identities are
\[
\begin{aligned}
 \Phi_-(H-\sigma_3,t_3)&=\Phi_-(H-\sigma_3,b)
 -\int_b^{t_3}\Phi_+(H-\sigma_3-z,z)\frac{dz}{z},\\
 \Phi_+(H-\sigma_4,t_4)&=\Phi_+(H-\sigma_4,b)
 -\int_b^{t_4}\Phi_-(H-\sigma_4-z,z)\frac{dz}{z}.
\end{aligned}
\]
They follow by differentiation, including where the last lower ordinate is zero. Applying the lower estimate to the negative fifth term at \(H\) exactly recovers the old model. Replacing it by the estimate at \(V\) gives \(-I\). No boundary is discarded and there is no earlier fourth saving to add.

The square tests for the first pair follow from the weight bins. Tests three and four hold by the displayed inequalities. A positive fifth ordinate at \(V\) implies \(\sigma_5+2t_5<V\), the remaining square test and the condition for the lower support. The split sieve gives every subsequent square test. If \(V>H\), the prescribed selection at a level just below \(V\) passes both strict tests of the placement lemma. Otherwise the third placement extends unchanged. For zero lower ordinate use the trivial lower estimate zero.

Apply the estimates to integrated sums. Subdivide into finitely many affine regions using bin faces, eligibility, order, activity and the winning formulas. Use compact interiors with a fixed witness and power margin on each. Freeze the assignment on each separated box as in the signed estimate. Every positive new boundary term has prefix sum below \(5/8\) and cutoff at least \(b\), so omitted strips are covered by the positive prefix estimate. For a negative term zero suffices on such strips. First pass to the counting limit with the small-prime cutoff and margins fixed. Then remove that cutoff and exhaust the interiors. The bounded integrands have no mass on proper affine faces. This proves \(L_2\le B+C+10^{-18}+10 M_*/3-I\).

## Lower sum for the fifth term

Use \(N=1400,\ m=100000,\ Q=10^{12}\). Write \(t,u,v,k,z\) for lower indices, so the last exponent lies in \([z/N,(z+1)/N]\). Scale the levels by \(8N\). For a selected sum in \([x/N,(x+n)/N]\) the lower and upper tent bounds are
\[
 \min\{4(N+x),8N-12(x+n)\},\qquad
 \min\{4(N+x+n),8N-12x,5N\}.
\]
For \(D\), further cap the lower bound by the complement test at the upper corner through the last selected position. Let \(E\) be the greatest resulting lower bound. Use a ceiling \(P\) on \(8NH\) from the upper tent formulas, the special minimum at the low corner and conditional choices eligible at the low corner. Eligibility is lost monotonically. Each third candidate minus the activity threshold is nonincreasing in every coordinate. Thus activity at the high corner using its eligible choices suffices.

With \(q=t+u+v+k\), require
\[
 d=E-\max(P,8(q+4+3(z+1)))>0.
\]
Raising \(E\) to \(P\) when smaller has no effect on cells passing this test. The increment from \(a=\max(2,(H-\sigma_5)/t_5)\) has length at least \(d/(8(z+1))\). Indeed subtract \(\max(H,\sigma_4+3t_5)\) from the child level before division. Use
\[
 i=\max\left(0,\left\lceil\frac{m(P-8q-24z)}{8z}\right\rceil\right),
 \qquad j=\min\left(2m,i+\left\lfloor\frac{md}{8(z+1)}\right\rfloor\right).
\]
Skip \(i\ge2m\). Now \(a\le 2+i/m\). By concavity the gain is at least \(f(2+j/m)-f(2+i/m)\). Use only the initial part of the increment and translate it to the right. No extrapolation past 4 is involved.

Compute a lower logarithm at index \(i\) by adding \(\lfloor Q/(m+l)\rfloor\) for \(1\le l\le i\), and an upper one by adding \(1+\lfloor Q/(m+l-1)\rfloor\). These are the right and left integral sums for \(Q\log(1+i/m)\). Multiply by \(2m/(2m+i)\) rounding down and up respectively, using one extra unit for an upper floor. Both values are zero at zero. Let \(W\) be the positive part of the lower value at \(j\) less the upper at \(i\). With \(g=10^5G\) and multiplicities \(m_a\) of equal indices, subtract in units of \(10^{-18}\)
\[
 \left\lfloor
 \frac{10N g W}{(t+1)(u+1)(v+1)(k+1)(z+1)^2\prod_a m_a!}
 \right\rfloor .
\]
This uses the reciprocal minima and the volume of the ordered cell. The weight is constant since \(200\mid N\). Nonnegativity permits skipping any cell. A second program sweeps the terminal indices in reverse using losses from the peak and restores the left logarithm sum from the right one by correcting the two endpoints.

## A chord for the whole deficit

For each profile of \(r\) factors in sorted thousandth bins \(k_i\ge120\), let \(W_i\) be its integer heights. The numerator of the deficit is
\[
 \Delta=\left(\sum_i W_i-10^5-\sum_{i<l}(W_i+W_l-10^5)_+\right)_+.
\]
At most two positive heights give zero deficit. Three factors with positive heights cannot sum to exponent one. Nine factors are impossible by the minimum exponent. For lengths six through eight enumerate all nondecreasing weight-bin lists with sum of lower indices below 1000. None with positive deficit has sum of upper indices above 1000. The two programs check this directly.

For \(r=4,5\) put \(j=1000-\sum k_i\). The offsets \(x_i\in[0,1]\) satisfy \(\sum x_i=j\), so only \(1\le j<r\) matters. In the first \(r-1\) coordinates the projected volume is \(v/(r-1)!\) with \(v\) from the rows \((1,4,1)\) and \((1,11,11,1)\). Indeed inclusion and exclusion gives \(v=\sum_{a<j}(-1)^a\binom ra(j-a)^{r-1}\). The measure is invariant under permutations, since changing the omitted coordinate has absolute determinant one. The mean of each offset is \(j/r\).

Write \(Y=\sum x_i/k_i\). Then \(Y\le j/120\) and
\[
 \prod_i(1+x_i/k_i)^{-1}
 \le (1+Y)^{-1}\le 1-\frac{120Y}{120+j},
 \qquad \mathbb E Y\ge\frac{rj}{1000-j}
\]
by Cauchy–Schwarz. Put \(a=(1000-j)(120+j)\). Changing coordinates in the product density gives a single factor 1000. Dividing by factorials of repeated indices, charge the following integer for the full price \(10/3\) of this section in the same units as before,
\[
 \left\lceil\frac{10^{18}\,10000\,\Delta v (a-120rj)}
 {3\cdot10^5\,a\,(r-1)!\prod_i k_i\prod_l m_l!}\right\rceil .
\]
The programs enumerate fine indices directly and by weight profiles respectively. Their counts and seven sums agree. The earlier control used rounded reciprocals and a final rational ceiling. Here the exact quotient is rounded up separately on every section.

## Integer ranges and result

For \(N\le1600\) the two scaled argument numerators before division fit signed 32 bits, since \(0\le P\le 5N\), \(8q<5N\) and \(24z<3N\). The logarithm sums are below \(2.1Q\), so multiplication by \(2m\) fits signed 64 bits. The fifth numerator is below \(10^{23}\), the denominator at most \(400^6\cdot120\). Use signed 128 bits. Even the crude bound of \(400^5\) cells times \(10^{23}\) fits. For the mass, \(\Delta\le4\cdot10^5\) on the contributing lengths, \(a<125000\), and the numerator is below \(6\cdot10^{33}\). The denominator is below \(2\cdot10^{29}\) and above \(3\cdot10^5\cdot120^4\cdot6\cdot10^5\). For a fixed slice there are fewer than \(1000^4\) tuples. The nonnegative totals thus fit signed 128 bits before the checked conversions. In the length exclusion test the unused product is bounded by \(1000^8\cdot8!\).

| Term | Integer in units of \(10^{-18}\) |
|---|---:|
| Principal upper bound \(B\) | 3049112845227181922 |
| Third correction \(C\) | 52447736819282454 |
| Original boundary charge | 1 |
| Upper charge for \(10M_*/3\) | 93857359358271711 |
| Subtotal | 3195417941404736088 |
| Fifth deduction | 18683784612649955 |
| Result | 3176734156792086133 |

The auxiliary meshes 200 and 1000 are tests only. At 1400 the reverse traversal counts 847909980 positive cells and returns the same 571 bin totals. The example in the accompanying check shows why a separate fourth deduction could invalidate the calculation. The integral in this paper starts the fifth step at the original third level.

# A shorter proof through five factors

This calculation gives **3.195417941452505594** through three factors. Two pointwise lower sums then give **3.175738523821185646**. The only numerical files needed for both estimates are in the short directory. The argument uses the three preceding parts of this version. It omits the reflected integrals, the extra negative triple weight and all regional choices on the switched side.

## Reduction

Use \(X/\log^6X<p+2\le X\) and the square removal below. Sift \(p+2\) to exponent \(a=.120\). With the integer heights in weights.txt \(W\) and \(D=100000\), take \(w=W/D\), \(G(t,u)=(w(t)+w(u)-1)_+\), and
\[
 R=1-\sum_i w(t_i)+\sum_{i<j}G(t_i,t_j).
\]
Use only \(R+(-R)_+\), which equals one on retained primes.

Put \(H=5/8,\ h=.001,\ T(t)=\min((1+t)/2,1-3t/2),\ L(t)=\min(H,1-3t/2)\). The normalized linear sieve ordinates are \(F,f\), with \(F(s)=2/s\) from 1 through 3 and \(f(s)=0\) through 2. Expand each initial sum in \(R\) by the least remaining prime down to \(X^h\), stopping at length three. With \(w=1\) below \(a\), the coefficients on descending prefixes are \(1,-w(t),G(t,u),-G(t,u)\), the last with \(v<a\). The first three terms at \(h\) admit levels tending to \(.600,T(t),T(t)\), respectively. The tests for the positive pair bins are rechecked in brief.cpp. The cutoff comparison below charges one unit of \(10^{-18}\) for replacement at \(h\) by reference levels \(H,L(t),L(t)\).

For \(t<.25\) take \(H_0\) the largest of
\[
 T(t),\quad T(t+u),\quad T(t+u+v),\quad
 \min((5-3v)/8,1-2u),
\]
including \(T(t+v)\) if \(T(t+v)>t+v+2u\), and \(T(u+v)\) if \(T(u+v)>u+v+2t\). Use the third lower ordinate at this level where positive, and zero otherwise.  For \(t\ge.25\) the single selection attains \(L(t)=T(t)\). In the active range the residual at the third step exceeds \(2v\).

Use \(\Phi_+(d,y)=F(d/y)/y\) and \(\Phi_-(d,y)=f(d/y)/y\). With reference level \(L(t)\) at the third step too, reversing the least-prime identity by the delay equations gives
\[
 \begin{aligned}
 B={}&\Phi_+(H,a)-\int_a^{.282} w(t)\Phi_-(L(t)-t,a)\frac{dt}t\\
 &+\int_{a<u<t<.282}G(t,u)\Phi_+(L(t)-t-u,a)\frac{dt\,du}{tu}.
 \end{aligned}
\]
Zero weights are omitted. The entire change from the actual third level is
\[
 C=\int_{h<v<u<t<.25,\ v<a}G(t,u)
 [f((H-s)/v)-f((H_0-s)/v)]\frac{dt\,du\,dv}{tuv^2},
 \quad s=t+u+v.
\]
Let \(M_*\) be the deficit mass on labelled product sections of total exponent one, divided by the multiplicities of equal bin labels. Only sections of four and five primes contribute. Sift their shift by \(-2\) to exponent .300, with an upper level approaching .600. The smallest prime has exponent between .120 and .250 on the sections. Subdivide and use this prime for the convolution variable. The empty-prefix upper placement and localization proved above apply. The limiting price is \(F(2)/.300=10/3\). The result is at most
\[
 B+C+\frac{10}3 M_*+10^{-18}.
\]

## Why the majorant separates into these integrals

All exponents are taken to base \(X\). Shifting the upper endpoint from \(p\) to \(p+2\) costs at most two terms. Inputs with \(p\le X/\log^6X\) and large prime squares may be dropped. Indeed summing the number of multiples of prime squares with prime at least \(X^h\) costs \(O(X^{1-h}+\sqrt X)\). The number of prescribed lists of fixed length per integer is bounded since every exponent used is at least \(h\).

Let \(S_{\mathcal P}(y)\) prescribe the descending prefix \(\mathcal P\) and require that the cofactor have no prime factor below \(X^y\). The least prime gives the exact identity
\[
 S_{\mathcal P}(y)=S_{\mathcal P}(h)-\sum_{h\le b<y} S_{\mathcal P,b}(b),
\]
where \(b\) indexes the exponent of that prime. A singleton below \(a\) arises from the empty term. A pair with second coordinate below \(a\) arises from expanding the singleton, since \(G(t,u)=w(t)\) there. This proves the coefficients just used, including the negative third coefficient. In the model the delay equations give
\[
 \Phi_\pm(d,y)=\Phi_\pm(d,h)-\int_h^y\Phi_\mp(d-z,z)\,\frac{dz}{z},
\]
on \(d\ge y\) for the upper sign and \(d\ge 2y\) for the lower, using the zero extension of the lower ordinate. The reference values agree under reversal at all levels since \(L(t)=H\) below \(a\).

The actual boundary levels use the empty placement and the prescribed subset consisting of the first factor. Throughout the positive pair support \(t+u\le.436\), \(t+4u\le1\) below \(t=.25\), and \(5t+4u\le2\) above it. The tests on bins with both indices at least \(a\) are in brief.cpp. With \(u<a\) the tests follow from \(t<.282\). Thus \(t+2u<T(t)\) in the interiors. Also \(2t<T(t)\) on the singleton support. The ratio of each residual boundary level to \(h\) is at least 64, and the common limiting ordinate lies between \(f\) and \(F\). The factorial estimate of the localization proof bounds the total replacement cost by
\[
 2000(1+6+18)/63!<10^{-18},
\]
since \(\log(.282/h)<6\). The reference pair argument at \(a\) is at least 1, checked directly on the positive bins. Boundary levels can be approached with strict slack.

Write \(s=t+u+v\). At the third step the lower ordinate is needed only at a level above \(s+2v\). For \(t\ge.25\), retain \(T(t)=L(t)\) by selecting the first factor. The complement tests follow from pair eligibility and activity. The conditional choices impose the complement tests explicitly. For the remaining placements see the prescribed-factor proposition above. The notation \(H_3\) below denotes this same \(H_0\).

In expanding the active term further, an admissible inherited placement continues to work when a new prime is prescribed and the square tests remain true. Indeed the fixed selection still passes its complement tests. Initial selection \(t\) uses the full square tests directly after the first position. For another prescribed selection the new complement test, with its selected sum added, equals the full square test. For the special placement all subsequent entries are already below the guaranteed width. One may take a strict interior margin before passing to the limit.

For the exterior deficit a product of three positive-weight factors alone is at most \(X^{.846}\), while eight or fewer factors suffice since \(9a>1\). The sign is nonnegative for at most two positive weights. On each positive product profile we impose the upper sieve on the shift by two as above. Subdivide into small rectangles and use a fixed label of exponent below .30 on each, possible since the minimum is at most \(1/4\) on the limiting section. Each label set is fixed for all tails of the corresponding rectangle. Using every labelling allows these assignments even for tied bin indices. The actual last label differs by \(O(\log\log X/\log X)\) from its projected value, so bin-face discrepancies are covered by the product strip bound. Apply the localization theorem on compact pieces, omitting strips by the separate prefix and product bounds. Fix numerical grids first, use the counting limit with fixed margins, and then exhaust the interiors. Ties of formulas on positive volume require only one of the available placements.

## The ordinate table

Use \(M=200000\), \(Q=10^{12}\). In the integral equations for \(sF(s)\) and \(sf(s)\), integrate the delayed opposite ordinate using the trapezoid rule with step \(1/M\), then divide by \(s\), scale by \(Q\) and round down. The starting constants are 2 and 0. Each stored value has error at most 25 units through 12.

Indeed \(F\) is decreasing and convex from 1, \(f\) increasing and concave from 2, in the weak sense. The signs of the first derivatives follow from \(F\ge f\) and the delay equations by successive intervals. Equivalently \(F-f=2\rho(s-1)/s\) with the nonnegative Dickman function \(\rho\), by the equation for the difference. Differentiating once more gives \(sF''=f'(s-1)-2F'\) above 3 and \(sf''=F'(s-1)-2f'\) above 2. Thus the total variation of the slope on either integration interval is at most 2. The trapezoid error on a panel of width \(d\) is at most \(d^2/8\) times that panel's slope variation, by the integral remainder with kernel \(x(d-x)/2\). Hence the scaled integral error is at most \(Q/(4M^2)=6.25\). Inductively the scaled ordinate error times \(s\) is at most
\[
 s+6.25+(s-2)25\le25s\qquad(2\le s\le12)
\]
on either delayed branch. Initial elementary values cost at most one unit. Round the argument toward a permitted endpoint by monotonicity. Above 12 use \(F(12)\) from above and \(f(12)\) from below.

## Endpoint sums

The denominator for the first two integrals is 100000. Use the right endpoint for the negative single term including its reciprocal. For a positive pair, use left endpoints for the reciprocal factors, the largest possible arguments of the coordinates for the residual level, and divide by two on equal indices. In particular \(R-5(i+1)/2\) is rounded down in integer units with \(R=100000\). All heights are constant on each interval. This evaluates the full ordinates directly, so the signed delay correction of v8 is already included.

For \(C\) use denominator 10000. Each candidate level grows with slope at most \(1/2\) in any coordinate. Conditional choices can disappear as a coordinate increases. Thus both displayed ordinates in \(C\) decrease in each coordinate until they vanish. Take the reference ordinate at the lower corner, the available ordinate at the upper corner and the density at the lower corner. When indices coincide divide by the product of their multiplicity factorials. This needs neither interpolation nor subdivision of a cell according to the winning choice. All positive contributions are rounded up and all deductions down. In units of \(10^{-18}\) these operations give
\[
 \begin{aligned}
 B &\le (4683464290083333334-2279164040124406111\\
   &\qquad +644812595268254699)\,10^{-18},\\
 C &\le 52447736819282454\,10^{-18}.
 \end{aligned}
\]
All products for the table and individual cells fit signed 128-bit arithmetic by \(s\le12\) on the table, \(Q=10^{12}\) and grid indices at most 100000. The control program uses a signed 128-bit total for the correction. Its positive sum and the other nonnegative totals are below the signed 64-bit limit.

## Deficit sections

Enumerate the sorted bin labels of the factors of a survivor. At most eight occur. Add \(W_i\) for each factor, subtract \((W_i+W_j-D)_+\) for each pair, and subtract \(D\) once. Use only positive results on sections with interior. The only positive counts are 29560 and 45796 profiles of lengths four and five.

Subdivide every coordinate into intervals of length \(1/1000\). With lower indices \(k_i\) put \(j=1000-\sum k_i\). Only \(1\le j<r\) contributes for length \(r\). After deleting the last coordinate the volume in mesh units is
\[
 V_j=\frac{1}{(r-1)!}\sum_{l=0}^{j-1}(-1)^l\binom{r}{l}(j-l)^{r-1}
\]
by inclusion-exclusion on the simplex. A first bound for the section mass before dividing by label multiplicities is
\[
 1000 V_j \prod_i\frac{\lceil Q/k_i\rceil}{Q}.
\]
This uses \(1/\prod b_i\) for the density at exponents \(b_i\). We strengthen the estimate directly. On the labelled section let \(x_i=1000b_i-k_i\) be the offsets with sum \(j\). Put \(Z=\sum_i x_i/k_i\). Then
\[
 \prod_i(1+x_i/k_i)^{-1}\le(1+Z)^{-1}
 \le 1-\frac{120Z}{120+j}
\]
since \(0\le Z\le j/120\). Under uniform section measure, symmetry and Cauchy–Schwarz give
\[
 {\mathbb E} Z=\frac jr\sum_i\frac1{k_i}\ge\frac{jr}{1000-j}.
\]
Thus multiply the preceding section bound by
\[
 1-\frac{120jr}{(120+j)(1000-j)}.
\]
The factor is constant at fixed \(r,j\). The section is labelled even when some bin indices tie.

The program mass.py multiplies polynomials of the reciprocal ceilings indexed by offsets within each bin to collect tuples of the same sum. A wide zero-weight bin, if present, occurs only once on these profiles and is summed last. Divide by factorials of equal weight-bin multiplicities. The independent computation in control.cpp instead visits sorted fine indices, uses their own multiplicity factorials and collects the section totals by \(r,j\). The two rational answers coincide. We obtain
\[
 10^{18}(10/3)M_*\le93857359406041217.
\]
Adding the two endpoint sums and one unit for the cutoff yields 3195417941452505594 in the same units. The control for the third sum visits 1,794,816,891 cells. Its reversed enumeration agrees with brief.cpp at the integer total.

# A shorter upper estimate with three numerical inputs

The following calculation obtains **3.198723542785995875** independently of the high-depth grids and all regional savings. It uses the same analytic distribution and linear sieve inputs. The negative triple term, refined third integration and all later moment expansions can be dispensed with here.

## Reduction

Use \(X/\log^6X<p+2\le X\) and the square removal in v9 Part II. Sift \(p+2\) to exponent \(a=.120\). With the v9 integer heights \(W\) and \(D=100000\), take \(w=W/D\), \(G(t,u)=(w(t)+w(u)-1)_+\), and
\[
 R=1-\sum_i w(t_i)+\sum_{i<j}G(t_i,t_j).
\]
Use only \(R+(-R)_+\), which equals one on retained primes.

Put \(H=5/8,\ h=.001,\ T(t)=\min((1+t)/2,1-3t/2),\ L(t)=\min(H,1-3t/2)\). The normalized linear sieve ordinates are \(F,f\), with \(F(s)=2/s\) from 1 through 3 and \(f(s)=0\) through 2. Expand each initial sum in \(R\) by the least remaining prime down to \(X^h\), stopping at length three. With \(w=1\) below \(a\), the coefficients on descending prefixes are \(1,-w(t),G(t,u),-G(t,u)\), the last with \(v<a\). The first three terms at \(h\) admit levels tending to \(.600,T(t),T(t)\), respectively. The tests for the positive pair bins are rechecked in brief.cpp. The cutoff comparison of v9 Part II charges one unit of \(10^{-18}\) for replacement at \(h\) by reference levels \(H,L(t),L(t)\).

For \(t<.25\) take \(H_0\) the largest of
\[
 T(t),\quad T(t+u),\quad T(t+u+v),\quad
 \min((5-3v)/8,1-2u),
\]
including \(T(t+v)\) if \(T(t+v)>t+v+2u\), and \(T(u+v)\) if \(T(u+v)>u+v+2t\). Use the third lower ordinate at this level where positive, and zero otherwise. These choices use v8 Part IV and v9 Part IV. For \(t\ge.25\) the single selection attains \(L(t)=T(t)\). In the active range the residual at the third step exceeds \(2v\).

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
Let \(M_*\) be the deficit mass on labelled product sections of total exponent one, divided by the multiplicities of equal bin labels. Only sections of four and five primes contribute. Sift their shift by \(-2\) to exponent .300, with an upper level approaching .600. The smallest prime has exponent between .120 and .250 on the sections. Subdivide and use this prime for the convolution variable. The empty-prefix upper placement of v8 Part IV and localization of v9 Part IV apply. The limiting price is \(F(2)/.300=10/3\). The result is at most
\[
 B+C+\frac{10}3 M_*+10^{-18}.
\]

## The ordinate table

Use \(M=200000\), \(Q=10^{12}\). In the integral equations for \(sF(s)\) and \(sf(s)\), integrate the delayed opposite ordinate using the trapezoid rule with step \(1/M\), then divide by \(s\), scale by \(Q\) and round down. The starting constants are 2 and 0. Each stored value has error at most 25 units through 12.

Indeed \(F\) is decreasing and convex from 1, \(f\) increasing and concave from 2, in the weak sense. The signs of the first derivatives follow from \(F\ge f\) and the delay equations by successive intervals. Equivalently \(F-f=2\rho(s-1)/s\) with the nonnegative Dickman function \(\rho\), by the equation for the difference. Differentiating once more gives \(sF''=f'(s-1)-2F'\) above 3 and \(sf''=F'(s-1)-2f'\) above 2. Thus the total variation of the slope on either integration interval is at most 2. The trapezoid error on a panel of width \(d\) is at most \(d^2/8\) times that panel's slope variation, by the integral remainder with kernel \(x(d-x)/2\). Hence the scaled integral error is at most \(Q/(4M^2)=6.25\). Inductively the scaled ordinate error times \(s\) is at most
\[
 s+6.25+(s-2)25\le25s\qquad(2\le s\le12)
\]
on either delayed branch. Initial elementary values cost at most one unit. Round the argument toward a permitted endpoint by monotonicity. Above 12 use \(F(12)\) from above and \(f(12)\) from below.

## Endpoint sums

The denominator for the first two integrals is 100000. Use the right endpoint for the negative single term including its reciprocal. For a positive pair, use left endpoints for the reciprocal factors, the largest possible arguments of the coordinates for the residual level, and divide by two on equal indices. In particular \(R-5(i+1)/2\) is rounded down in integer units with \(R=100000\). All heights are constant on each interval. This evaluates the full ordinates directly, so the signed delay correction of v8 is already included.

For \(C\) use denominator 5000. Each candidate level grows with slope at most \(1/2\) in any coordinate. Conditional choices can disappear as a coordinate increases. Thus both displayed ordinates in \(C\) decrease in each coordinate until they vanish. Take the reference ordinate at the lower corner, the available ordinate at the upper corner and the density at the lower corner. When indices coincide divide by the product of their multiplicity factorials. This needs neither interpolation nor subdivision of a cell according to the winning choice. All positive contributions are rounded up and all deductions down. In units of \(10^{-18}\) these operations give
\[
 \begin{aligned}
 B &\le (4683464290083333334-2279164040124406111\\
   &\qquad +644812595268254699)\,10^{-18},\\
 C &\le 54990411284795996\,10^{-18}.
 \end{aligned}
\]
All products for the table and individual cells fit signed 128-bit arithmetic by \(s\le12\) on the table, \(Q=10^{12}\) and grid indices at most 100000. Each nonnegative subtotal has been checked to fit signed 64 bits.

## Deficit sections

Enumerate the sorted bin labels of the factors of a survivor. At most eight occur. Add \(W_i\) for each factor, subtract \((W_i+W_j-D)_+\) for each pair, and subtract \(D\) once. Use only positive results on sections with interior. The only positive counts are 29560 and 45796 profiles of lengths four and five.

Subdivide every coordinate into intervals of length \(1/1000\). With lower indices \(k_i\) put \(j=1000-\sum k_i\). Only \(1\le j<r\) contributes for length \(r\). After deleting the last coordinate the volume in mesh units is
\[
 V_j=\frac{1}{(r-1)!}\sum_{l=0}^{j-1}(-1)^l\binom{r}{l}(j-l)^{r-1}
\]
by inclusion-exclusion on the simplex. The section mass before dividing by label multiplicities is at most
\[
 1000 V_j \prod_i\frac{\lceil Q/k_i\rceil}{Q}.
\]
This uses \(1/\prod b_i\) for the density at exponents \(b_i\). The program multiplies polynomials of the reciprocal ceilings indexed by offsets within each bin to collect tuples of the same sum. A wide zero-weight bin, if present, occurs only once on these profiles and is summed last. Divide by the factorials of equal **weight-bin labels**, before grouping the mass with its profile's deficit. This gives
\[
 10^{18}(10/3)M_*\le94620286274017956.
\]
Together with the endpoint sums and the unit cutoff charge this proves the claimed estimate. The numerical upper sums can be reproduced with one short C++ file and one standard-library Python file from the weight list.

# The weight and the compatible deductions

Let \(n=p+2\le X\), with \(p\) prime. The endpoint adjustment costs \(O(1)\). Set \(a=3/25,\ h=.001,\ H=5/8\). Remove \(n\le X^{.84}\) and squares of primes at least \(X^h\), with cost \(O_h(X^{.84}+X^{1-h})\) for the fixed decompositions of actual counts. Write \(t=\log_X q\) for a prime factor \(q\). Use \(D=100000\) and \(w=W/D\), where \(W=D\) below \(a\) and \(W=0\) from .280. The table gives the values of \(W\) on successive half-open intervals of width .005.

| Left endpoint | Eight consecutive heights |
|---:|:---|
| .120 | 90836, 88103, 86977, 85048, 83280, 81350, 79743, 77814 |
| .160 | 75884, 74116, 72186, 69293, 66720, 63023, 57395, 50000 |
| .200 | 50000, 50000, 50000, 50000, 42605, 42605, 40836, 39068 |
| .240 | 36977, 36977, 31672, 25884, 20257, 14952, 11897, 9164 |

For integers surviving the sieve to \(X^a\), use their full list of prime exponents \(t_i\). Put
\[
 G(t,u)=(w(t)+w(u)-1)_+,\qquad
 R=1-\sum_i w(t_i)+\sum_{i<j}G(t_i,t_j).
\]
The majorant \(R+(-R)_+\) equals one on retained primes and is nonnegative elsewhere. With at most two positive heights the deficit vanishes. Three positive-height factors as the entire product would give \(n\le X^{.84}\). Nine surviving factors are impossible. Parts IX and X price the full deficit separately.

The weights were found by an exploratory linear program with numerical quadrature, unit-weight tables from v7 and approximate four- and five-factor costs. The proof uses the fixed integers above. Every cost, including the range of product lengths, is recomputed.

## The principal expansion

Use the linear sieve functions divided by \(e^\gamma\), with \(F(s)=2/s\) for \(1\le s\le3\), \(f(s)=0\) for \(s\le2\), and
\[
 (sF(s))'=f(s-1),\qquad (sf(s))'=F(s-1)
\]
above those ranges. Put \(\Phi_+(d,y)=F(d/y)/y,\ \Phi_-(d,y)=f(d/y)/y\),
\(T(t)=\min((1+t)/2,1-3t/2)\) and \(L(t)=\min(H,1-3t/2)\).
For a descending prescribed prefix, let \(S_j(y)\) count the remaining cofactors with no prime below \(X^y\). Start the three parts of \(R\) at cutoff \(a\) with their prescribed primes at least \(X^a\). Apply the least-prime-factor identity
\[
 S_j(y)=S_j(h)-\sum_{h\le v<y} S_{j+1}(v)
\]
until a cutoff \(h\) term is reached or three primes have been prescribed. Here \(v\) runs over prime exponents. The number of prescribed primes at least \(X^a\) identifies the starting term. In descending order the resulting coefficients are \(1,-w(t),G(t,u),-G(t,u)\), since \(G(t,u)=w(t)\) for \(u<a\). At length three \(v<a\).

Apply the split sieve of v7 Part III, using the upper sign at even lengths and the lower sign at odd lengths. The first three boundary estimates at \(h\) use the ordinary upper support at level approaching .6 for the empty term and the available level approaching \(T(t)\) for the next two. For the latter use the selection \(t\) in Part IV. The capacity arguments apply to the ordered support of the large primes. A smaller divisor is attached with power slack as in Part V.

The 308 positive pairs of bins with \(t,u\ge a\) and \(t\ge u\) satisfy
\[
 t+u\le .435,\qquad
 t+4u\le1\ (t<.25),\qquad 5t+4u\le1.995\ (t\ge.25).
\]
These follow by endpoint enumeration in account.py. Thus \(2t<T(t)\) and \(t+2u<T(t)\) in the interiors. For \(u<a\) the same tests follow from \(u<.120,\ t<.280\). For a pair the complement test \(2u<1-T(t)\) follows from \(2T(t)\le1+t\). Strips at the prescribed edges can be estimated at level .47 as in v1. At the initial boundaries the sieve arguments are at least 65. The factorial estimate of v2 bounds the cost of replacing these ordinates by the reference ones by \(2000(1+6+18)/65!<10^{-18}\), using \(\log(280)<6\).

With the reference levels \(H,L(t),L(t),L(t)\) at the four lengths, the delay equations reverse the expansion. The result is
\[
 \begin{aligned}
 B={}&\Phi_+(H,a)-\int_a^{.280}w(t)\Phi_-(L(t)-t,a)\frac{dt}t\\
 &+\int_{a<u<t<.280}G(t,u)\Phi_+(L(t)-t-u,a)\frac{dt\,du}{tu}.
 \end{aligned}
\]
Indeed when a prime below \(a\) becomes the first factor, \(L(t)=H\). Terms of zero coefficient are omitted. Single arguments are between \(5/2\) and \(101/24\). Positive pair arguments are above 1 and at most \(77/24\). For \(t\ge.25\) the reference agrees with \(T(t)\). For \(t<.25\) the correction from the third estimate at \(H_0\), defined in Part VI, is
\[
 C(a)=\int_{h<v<u<t<.25,\ v<a}G(t,u)
 \left[f((H-t-u-v)/v)-f((H_0-t-u-v)/v)\right]
 \frac{dt\,du\,dv}{tuv^2}.
\]
An unavailable lower estimate is zero. Part III justifies retaining the earlier grids.

## Retaining and replacing earlier terms

The v7 tables in grid/ use constant pair weight \(1/7\) on each pair of intervals of width \(1/200\). Multiply each row by \(7G\), then take the ceiling of the sum for the initial third correction and the floor of each analogous sum for the four ordinary deductions and the three earlier inactive deductions. For the first remaining factor use the v7 weighted/matrix.txt entries at denominator 128000, in their original weights \(g_0/7\). Here \(g_0=4-1_{t\ge .2}-1_{u\ge .125}>0\). Multiply each entry by \(7G/g_0\) and round down. The extra fourth term of Part VI pays for the earlier alternatives before taking a difference. Its domain requires \(H_0\le t+u+3v\). The active replacement of Part VII requires the opposite strict inequality.

Take the v6 set of 3,490 selected cubes with side \(1/800\). All have \(t<.2\), so the original v6 integer pair weight \(g_0>0\). Each cube and each moment cell in any of the four grids lies in a single pair block of side \(1/200\). Cubes sharing a moment cell therefore have the same weight ratio
\[
 \rho(t,u)=7G(t,u)/g_0(t,u).
\]
Use the revised direct amount of Part VII on selected cubes and the v4 extra fifth estimate on unselected cubes, with the v6 fine table of denominator 3200. Multiply each by its own \(\rho\). Charge each old moment cell touched by a selected cube exactly once, using the full v6 edge value multiplied by the same \(\rho\). The charge covers the new unit-numerator entry because
\[
 7G\lfloor x\rfloor\le\rho\lfloor g_0x\rfloor .
\]
Here \(x\) is the original unrounded unit cell expression. The denominator and both competing cell estimates are common to the two implementations. Thus the edge withdrawal can only be excessive. Grouped edges may contain multiple cells, but they all have the same block and the same set of incident cubes. The program checks containment in the block, restores the control totals and uses exact rational arithmetic through the final net floor. No reoptimization is required.

The remaining terms use \(t\ge.2,\ u<.18\). Part VIII deals with the short last coordinate at depths four through seven, disjoint from the moments, and with the eighth and ninth terms. For depths ten and eleven retain the two v4 integral bounds multiplied by the minimum \(\rho=4389/10000\) on that domain. The integrands are nonnegative successive differences there. These old higher-depth estimates involve no active replacements. All applications with positive contribution are made on compact subregions with fixed margins before taking limits, as in v5 and Part V.

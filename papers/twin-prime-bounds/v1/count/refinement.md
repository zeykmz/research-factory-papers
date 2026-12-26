# Extra Buchstab steps in a weighted upper sieve for twin primes

**Research draft · 27 December 2026 · Unrefereed**

We use the notation and weight of the accompanying numerical note and the estimates justified in *The distribution step for a weighted twin-prime sieve*. Our intermediate upper coefficient in the normalization \(\Pi_2(X)=2C_2X/\log^2 X\) is \(3.174871\). With two further applications of Buchstab's identity we can increase the available level of distribution on selected subregions. The additional freedom comes from assigning the newest prescribed prime to the second modulus factor together with an appropriate subset of earlier prescribed primes.

## 1. A choice of distribution levels

Write \(t_1,\ldots,t_j\) in decreasing order, so \(t_1=t,\ t_2=u,\ t_3=v,\ t_4=w,\ t_5=z\), and put \(\sigma_j=\sum_{i\le j}t_i\). We restrict to the region
\[
 h<v<u<t<1/4,\qquad v<a,\qquad g(t,u)>0,\qquad
 H_3=H(t,u,v)>\sigma_3+2v.
\]
Here \(H_3\) is the three-prime level in the note. Other three-prime terms can be left unchanged.

For \(j=4,5\), let \(h<t_j<t_{j-1}\). Start at level \(H_{j-1}\). Choose a nonempty subset of positions among \(1,\ldots,j-1\), and include position \(j\). Write \(A\) for the sum of the selected exponents and \(b_1,\ldots,b_m\) for the remaining prefix exponents in decreasing order. Allow
\[
 T(A)=\min\{(1+A)/2,\ 1-3A/2\}
\]
as a candidate if
\[
 A+b_1+\cdots+b_{i-1}+2b_i<T(A)
 \qquad (1\le i\le m).
\]
When \(j=4\), the subsets of earlier positions used are \(\{1\},\{2\},\{1,2\},\{1,3\},\{2,3\}\). When \(j=5\), allow all fifteen nonempty subsets. Let \(H_j\) be the maximum of \(H_{j-1}\) and the allowed candidates. Only a strict improvement needs justification. We use \(H_5\) for a lower sieve only where \(H_5>\sigma_5+2z\).

**Factorization proof.** Fix compact interior rectangles and positive slack as in §3 of the analytic supplement. All moduli in the following argument exclude the small-prime divisor until the final application of [P, Proposition 4.4]. Each full modulus lies in \(\mathcal D^{\mathrm{well}}(X^{J_0})\) at the frozen slightly reduced exponent \(J_0\). For the fourth prime this follows from
\[
 \sigma_3+2w<\sigma_3+2v<H_3\le H_4.
\]
For the fifth prime the required square condition follows from \(\sigma_4+3z<H_5\) whenever its lower sieve is used. The previous positions use the original inequalities, and the tail uses the large-prime support proved in §2 of the supplement. Passing through the fixed cutoff \(h\) only decreases the demands on the tail.

When a new candidate \(T(A)\) is used, take \(\theta<5/8\) just below its value so that \(J_0\le\theta-2\delta\) and all the displayed subset conditions hold with \(J_0\) in place of \(T(A)\). Choose the parameters in this order by leaving margins on the compact rectangle. We have \(\theta>1/2\) and
\[
 2\theta-1\le A\le (2-2\theta)/3 .
\]
Assign the selected primes to \(d_2\), making \(d_2=X^A\). For each intermediate scale \(X^{2\delta}\le N\le X^{1/3+\delta}\), set
\[
 D_1=NX^{-\delta},\qquad D_3=\max(1,X^{\theta-\delta}/(Nd_2)).
\]
The other prime factors can be assigned to \(d_1,d_3\), starting both at 1 and never exceeding \(D_1,D_3\). Indeed \(D_1d_2D_3\ge X^{J_0}\). Process the unselected prefix in order, then the tail in order. At the next prime \(p\), the product of the two remaining capacities is at least \(p^2\). This follows first from the subset conditions, then from the tail square conditions. Thus at least one remaining capacity accommodates \(p\). This proves the hypotheses of [P, Lemma 5.7], which supplies a factorization satisfying [P, (5.3)], including the case \(D_3=1\). All the hypotheses on \(X,N,\delta\) are those of the analytic supplement.

At the fifth step if \(H_4\le\sigma_5+2z\), the inherited lower estimate is zero by positivity, with no inherited factorization required there. If the inherited level is used with a positive estimate, the same proof applies to its original selected subset, treating the newly appended prime as an additional member of the unselected tail. The square inequality at that prime was checked above. If the inherited level is \(H_3\), the original [P, Proposition 5.5] applies since the first three factors are unchanged. In either case §3 of the supplement separates the weights into products on prime boxes and attaches the small-prime divisor. The choice of factorization depends on the intermediate scale and the box alone. The switched estimate is unchanged.

## 2. Gain in the integrals

In the original three-prime term the sign is negative. Use
\[
 S_3(v)=S_3(h)-\sum_{h\le w<v}S_4(w),\qquad
 S_4(w)=S_4(h)-\sum_{h\le z<w}S_5(z),
\]
where the sums are over prime exponents. As in the note, repeated factors in the extraction contribute a negligible error. The fourth term has positive sign and the fifth negative. Both have the same coefficient magnitude \(g(t,u)/7\).

First imagine using level \(H_3\) for all fourth terms. At each fourth term \((H_3-\sigma_4)/w>1\). The identity
\[
 \frac{d}{dy}\frac{f((H_3-\sigma_3)/y)}y
 =-\frac{F((H_3-\sigma_3-y)/y)}{y^2}
 \qquad (h\le y\le v)
\]
makes the result identical to the old three-prime estimate. Now use \(H_4\) in place of \(H_3\) on the fourth term to obtain the nonnegative improvement
\[
 G_4=\int
 \frac{g(t,u)}{7tuv\,w^2}
 \left[F\left(\frac{H_3-\sigma_4}{w}\right)
       -F\left(\frac{H_4-\sigma_4}{w}\right)\right]dt\,du\,dv\,dw .
\]
Next, with \(H_4\) fixed on each four-prime prefix, the derivative of \(F((H_4-\sigma_4)/y)/y\) is \(-f((H_4-\sigma_4-y)/y)/y^2\), also when it vanishes. The second expansion and use of \(H_5\) therefore give a further improvement
\[
 G_5=\int
 \frac{g(t,u)}{7tuv\,w z^2}
 \left[f\left(\frac{H_5-\sigma_5}{z}\right)
       -f\left(\frac{H_4-\sigma_5}{z}\right)\right]dt\,du\,dv\,dw\,dz .
\]
All integrals are over the ordered domains specified above. In these identities the levels of the parents are kept exactly at the cutoff \(h\), so the numerical allowance \(10^{-5}\) of the original note is unchanged.

The use of compact interior rectangles is harmless. For the third term one can discard omitted strips of the negative original term, first working on compact sets with \(H_3-\sigma_3-2v\) bounded below by a fixed positive number. For each such set the fourth term has uniform positive margin at the inherited level. In the fourth-variable subdivision cover transition strips by rectangles and use that inherited level on each, without expanding again there. Their normalized contribution is bounded by a constant times their logarithmic volume by the same factorization at \(H_3\). For fifth terms omitted strips may simply be discarded since their sign is negative. All limiting integrands are bounded on their domains, and the boundaries of the finitely many piecewise linear tests have measure zero. One can thus let the rectangular mesh, slack and strip widths tend to zero as in the analytic supplement.

## 3. Integer verification

The verifier in **refine.cpp** uses only integer arithmetic. It reuses the recurrences of the accompanying numerical note with \(M=200000,\ Q=10^{13}\), endpoint 12 and absolute table error at most \(2000/Q\). All variable cells have width \(1/N\) with \(200\mid N\). Only strictly decreasing cell indices are counted, all at least \(N/50\). Further omissions by the loops only decrease the certified gains. In particular no claim about coverage of all positive gain is required. The limits \(t<1/4,\ v<1/8\) and the weight endpoints are grid points.

**Level bounds.** Exponents for the levels are stored in units of \(1/(8N)\). A sum \(A\) of \(n\) exponents with index sum \(x\) lies between \(x/N\) and \((x+n)/N\). The functions named low and high bound \(T(A)\) by evaluating the two affine pieces at their respective adverse endpoints and taking the minimum. For the upper bound it suffices to take the minimum of the two piecewise maxima. A conditional candidate is used in a lower bound only when its lower endpoint strictly exceeds the upper bound on its test. For an upper bound include it whenever its upper endpoint strictly exceeds the lower bound on the test. This gives the two bounds on \(H_3\), the upper bound on \(H_4\), and the lower bounds on the additional candidates at both steps. The test in the outer loop requires \(H_{3,\min}>(i+j+3k+5)/N\) in ordinary units, verifying the strict three-prime condition on the whole cell.

In the fifth step a mask records the selected positions of the first four primes, with bit zero denoting the largest prime. For each mask the code stores the index sum \(x\) and count \(n\) of selected earlier primes and the maximum \(c\) of the unselected square tests at upper endpoints, in units of \(1/N\), excluding the selected primes. This maximum is zero for the empty complement. The lower candidate for fifth index \(r\) must exceed \(8(x+r+n+1+c)\) in level units. The array named best stores the maximum over candidates passing this test. Every omission before this test is permissible because we use a lower bound.

**Differences of the sieve functions.** Write \(r\) for the last index, \(s\) for the sum of the preceding indices, \(H\) for the upper bound on the parent's level, and \(V\) for the lower bound on the improved candidate, both in level units. Skip a cell unless \(V>H\). Then the argument of the parent function is at most
\[
 a_0=\frac{H-8s}{8r}-1,\qquad
 d_0=\frac{V-H}{8(r+1)}
\]
is a lower bound on its increment. For the fourth term use \(a_0,d_0\). Since \(F\) is decreasing and convex on \([1,\infty)\), \(F(a_0)-F(a_0+d_0)\) is a lower bound on the gain in function values. Convexity follows from \(F(s)=2/s\) below 3 and \(sF''(s)=f'(s-1)-2F'(s)\ge0\) on the remaining smooth intervals, with continuous first derivative at the joining points.

For the fifth term replace these quantities by
\[
 a_1=\max(2,a_0),\qquad
 d_1=\min\left(d_0,\frac{V-8(s+4+3(r+1))}{8(r+1)}\right).
\]
Skip the cell if \(d_1\le0\). The second expression in the minimum bounds the new argument minus 2 from below. Thus even after raising the old argument to 2 if necessary, the increment is at least \(d_1\). Since \(f\) is increasing and concave on \([2,\infty)\), the gain is at least \(f(a_1+d_1)-f(a_1)\).

Round \(a_i\) up and \(d_i\) down on the table grid. Cap the final argument at 12 or skip both arguments if the initial one is already at least 12. Subtract twice the table error in each difference. If the resulting positive lower numerator in units of \(1/Q\) is \(D\), add the following integer in units of \(10^{-18}\), with \(m=4\) or \(5\), and the last index \(k_m=r\).
\[
 \left\lfloor
 \frac{(10^{18}/Q) N g(t,u)D}
 {7(k_1+1)\cdots(k_{m-1}+1)(r+1)^2}
 \right\rfloor .
\]
This uses upper endpoints for all reciprocal denominators and incorporates the full cell volume \(N^{-m}\). All level comparisons fit signed 32-bit integers for the stated grid ranges. The largest denominators are bounded by \(7(N/4)^2(N/8)^{m-1}\), within signed 64-bit range for \(N\le6000\) when \(m=4\) and \(N\le2000\) when \(m=5\). The numerators use signed 128-bit arithmetic.

For a direct bound on the accumulator, \(G_4+G_5\le C\) in the notation of the numerical note. Indeed after the second expansion the fourth term at cutoff \(h\) is at least its value with level \(5/8\), and the negative fifth terms are bounded below by their values at \(5/8\). Collapse these reference terms back to a fourth term. Likewise the negative third term at \(h\) is at least its value at \(5/8\). Collapsing once more, the total improvement cannot exceed the original difference from the reference level on these triples. The latter is a nonnegative portion of \(C<.049\). All integer increments are nonnegative, so the partial sums and all parallel reductions are safely within signed 64-bit range.

## 4. A self-contained adjustment of the switched term

For the switched product \(W\), let \(n\) now denote the exponent of a proper subproduct of two of its prime factors. As observed in [B, HYBRID], define
\[
 d(n)=\min(1-n,(2+3n)/5).
\]
One may lower the switched coefficient \(10/3\) to \(2/d(n)\) whenever \(1/3<n<2/5\). Here are the details needed for this particular improvement. In [P, Proposition 4.4] take the indicated prime pair as the first variable of scale \(X^{n+o(1)}\). This specific application of Proposition 4.4 has no \(N\le X^{1/3+\delta}\) restriction, since we supply the modulus factorization directly. The coefficient is bounded by 2 on a prime box and has the required roughness. To verify Siegel–Walfisz, for a small test modulus fix the first prime, discard nonunits which give zero discrepancy, then apply the prime number theorem in progressions to the second prime on the interval imposed by the box and dyadic product cutoff. Summing by the reciprocal prime bound costs at most a logarithmic factor. The extra coprimality condition removes \(O(\tau(d')N/X^{1/8})\) elements up to bounded multiplicity at scale \(N\), and large test moduli are handled as in §4 of the supplement.

For a proposed total level exponent \(D<d(n)\), the exponent capacities for \(q_1,q_2,q_3\) can be taken arbitrarily close to
\[
 n,\qquad D-n,\qquad 0 .
\]
Indeed the two nontrivial tests in [P, (4.15)] reduce to \(D+n<1,\ 5D-3n<2\). Reduce the first capacity slightly for the first test in that proposition, then reduce the large-prime level slightly further. For a narrow fixed prime box this leaves strict power margins everywhere. All large-prime moduli from the upper sieve lie in the square support. Place their prime factors in decreasing order into the first two capacities by the two-factor greedy argument of §1. The small-prime divisor fits in the third group by the strict margins. The separation into modulus boxes, coprimality replacement and the limiting argument now apply as in §§3 and 5 of the supplement. With cutoff exponent \(.21\), the upper sieve argument is below 3 for all \(D\le5/8\), giving coefficient \(2/D\). Taking the limit proves the assertion. The original coefficient \(10/3\) is always available.

For a direct positive lower bound on the saving, **switch_gain.cpp** uses a separate grid \(N=400\), enumerating nondecreasing cell indices \(k_1,\dots,k_r\) with \(r=4,5\), all \(k_i\ge N/8\), and \(1\le l=N-\sum k_i\le r-1\). The bin boundaries are grid points, so the profile deficit \(D_{\mathrm{prof}}\) is constant. For each pair with index sum \(x\), its exponent belongs to \([x/N,(x+2)/N]\). Set
\[
 L=\max\left(3N,\max_{\mathrm{pairs}}\min(5(N-x-2),\,2N+3x)\right).
\]
Then the available limiting level is at least \(L/(5N)\), by choosing that pair or using the old estimate. The guaranteed saving in the coefficient is
\[
 \frac{10}{3}-\frac{10N}{L}=\frac{10(L-3N)}{3L}.
\]
Even near the boundaries each selected cell can first be cut into much smaller prime boxes. For \(L>3N\) the maximizing pair is fixed on this cell and its full interval is strictly inside the improving range. Pass to the common limiting level from below.

Write \(c_j\) for the multiplicity of grid index \(j\) in the tuple. The lower sum adds, in units of \(10^{-18}\), the floor of
\[
 10^{18}
 \frac{10(L-3N)}{3L}
 \frac{N D_{\mathrm{prof}} A(r-1,l-1)}
 {7(r-1)!\prod_i(k_i+1)\prod_j c_j!}
\]
for each cell with positive deficit. This follows from the cube-section volume in the numerical note, with Eulerian rows \(1,4,1\) and \(1,11,11,1\). The reciprocal bound now uses each upper endpoint. The factorial of the multiplicity of each original bin is canceled by the distinct assignments of its finer cells, leaving precisely the grid-index factorials. The code accumulates these factorials recursively by multiplying by the length of the current run of equal indices. Each contribution is nonnegative and the sum is at most the old switched bound. At \(N=400\), even crude bounds \(L\le 5N,\ k_i+1\le N,\ D_{\mathrm{prof}}\le30\) show the products of indices fit signed 64-bit integers and both the full numerator and denominator fit signed 128-bit integers.

## 5. Numerical bounds and comparison

The following commands run the verifiers in a C++17 environment with 128-bit integers and OpenMP support.

~~~sh
g++ -std=c++17 -O3 -fopenmp refine.cpp -o refine
g++ -std=c++17 -O3 -ftrapv switch_gain.cpp -o switch_gain
OMP_NUM_THREADS=3 ./refine 2400 1200
./switch_gain 400
OMP_NUM_THREADS=3 ./refine 3200 1600
python3 combine.py
~~~

The lower bounds have common denominator \(10^{18}\).

| Term | Grid | Lower numerator |
|---|---:|---:|
| Fourth gain | 2400 | 10803256900872129 |
| Fifth gain | 1200 | 7359786019368944 |
| Switched saving, four factors | 400 | 1233906639774697 |
| Switched saving, five factors | 400 | 188752311418209 |

Subtracting the first two entries from the previous enclosure gives \(3.177792189706996904\). Including the elementary switched saving gives
\[
 3.177792189706996904-0.001422658951192906
 =3.176369530755803998<3.176370.
\]
The final run at grids 3200 and 1600 increases the fourth lower numerator to \(11253927391292950\). Retaining the fifth grid 1200, the improved upper coefficient is
\[
 3.177341519216576083-0.001422658951192906
 =3.175918860265383177<3.175919.
\]
The fifth lower numerator at grid 1600 is \(8407767810632061\). Combining both finer grids gives \(3.176293537425312966\) even at the original switched coefficient \(10/3\). With the saving in §4 we obtain
\[
 3.176293537425312966-0.001422658951192906
 =3.174870878474120060<3.174871.
\]
The Python arithmetic check reads the supplied output logs. This calculation uses no external price tables or quadrature. Its analytic conclusion relies on the distribution estimates identified in the supplement and their transfer to the above sieves. This gives only an upper bound on the number of twin primes.

**Alternative with an additional assumption.** Suppose one accepts the analytic and computational claim in [B, HYBRID] that the switched coefficient is at most \(K=3.237328\) for a proper individual factor with exponent in \([.14,.28]\). The 140 consecutive rows of the accompanying prices1.csv with left indices 140 through 279 have maximum \(K_{\mathrm{prime}}=3.237327252383\). Reading the table verifies the numerical comparison only.

Every contributing profile satisfies the stated condition. If all \(m\) positive weights were 6, the deficit would be
\[
 \max(0,6m-7-5m(m-1)/2)=0 .
\]
Thus some factor has weight between 1 and 5, and its exponent belongs to \([.155,.275)\), strictly within the price range. It is a proper factor since there are at least four primes. One can choose the first such labeled factor throughout each profile. At internal boundaries of the price table subdivide the selected exponent into the finitely many row interiors and narrow omitted strips. On these strips use the original \(10/3\) upper estimate of the supplement. Their section integrals tend to zero because all exponents are at least \(1/8\), and the selected coordinate can be taken among the free coordinates in the section integral. This also covers exact endpoints, profiles of zero limiting volume, and any power slack required by the individual row estimates.

Replace the switched bound \(S_0=.096948235740\) by \(3KS_0/10=.094155971433510816\). This is an alternative to the switched saving in §4. Deducting both would count the same saving twice. With the coarse fourth and fifth grids the resulting conditional upper coefficient is
\[
 3.177792189706996904-0.002792264306489184
 =3.174999925400507720<3.175.
\]

At fourth grid 3200 and fifth grid 1200 the conditional coefficient is \(3.174549254910086899<3.174550\).

At the final grids 3200 and 1600 this alternative gives \(3.173501273118823782<3.173502\).

**Related work.** The numerical comparison is sensitive to preprints and work in public repositories. Kim [K] reports coefficients \(3.18895\) from Henriksson and \(3.18703\) from Ibarra. We have not independently reviewed either Zenodo deposit. Mingus [B] gives a proposal of \(3.176883\) with the same normalization. His fourth-prime improvement already uses five candidate levels. The calculation here pairs a fourth-prime improvement with a fifth-prime expansion for a different starting weight, using the direct lower sums above. These comparisons concern stated values. Neither priority nor independent verification of the competing proofs follows from them.

## References

- [P] A. Pascadi, [On the exponents of distribution of primes and smooth numbers](https://arxiv.org/pdf/2505.00653v2), arXiv:2505.00653v2, Definition 5.1, Propositions 4.4, 5.2, 5.5 and Lemma 5.7.
- [B] B. Mingus, [A proposed upper coefficient of 3.176883 for twin primes](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md), [Conditional prices for products with known prime factors](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/HYBRID.md) and [Independent improvements for negative triples](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/FOURTH.md), working notes, accessed 27 December 2026.
- [K] J. Kim, [A well-factorability gap in the twin-prime upper-bound sieve of Lichtman, and a repair](https://github.com/jerryckim16/twin-primes/blob/main/papers/twin-upper-f8/main.tex), working draft v0.1, 15 December 2026. The deposits cited there are K. Ibarra, [Four sieve bounds for Goldbach representations and twin primes](https://doi.org/10.5281/zenodo.24545780), and A. Henriksson, [An improved upper bound for twin primes via iterated Buchstab expansions](https://doi.org/10.5281/zenodo.24217434).

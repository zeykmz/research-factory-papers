# The starting weight for the twin-prime upper bound

**Base calculation.** Before the additional Buchstab steps we obtain
\[
 \limsup_{x\to\infty}\frac{\#\{p\le x:p,p+2\text{ prime}\}}{\Pi_2(x)}
 < 3.195956,\qquad
 \Pi_2(x)=\frac{2x}{\log ^2 x}\prod_{p>2}\frac{1-2/p}{(1-1/p)^2}.
\]
The integer enclosure below is for the integral expression. The analytic implication, in particular the use of distribution estimates with prescribed prime factors in Section 3, needs independent review. For comparison [P, p. 32] gives 3.20254. Stronger public reports are discussed in the refinement. It gives no positive lower bound. All power exponents at limiting levels are interpreted by first retaining fixed slack and then letting the slack tend to zero.

## 1. A pointwise weight

Write \(a=1/8, h=1/1000, b=55/200\), and write \(t=\log p/\log x\) for a prime factor. Set the following weight on left-closed intervals, including the last right endpoint at 1.

| endpoints, in units of 1/200 | [25,31) | [31,36) | [36,40) | [40,50) | [50,53) | [53,55) | [55,200] |
|---|---|---|---|---|---|---|---|
| \(w\) | 6 | 5 | 4 | 3 | 2 | 1 | 0 |

Extend \(w=7\) below \(a\) and put \(g(t,u)=(w(t)+w(u)-7)_+\). Work with \(n=p+2\le x\) for odd primes \(p\). An endpoint change by 2 costs \(O(1)\). Integers \(n\le x^b\) and integers divisible by the square of a prime at least \(x^h\) can be discarded at cost \(O(x^b+x^{1-h})\) in all unsieved counts with bounded tuple multiplicity.

On \(P^-(n)\ge x^a\), with full list of prime exponents \(t_i\), set
\[
 R=7-\sum_i w(t_i)+\sum_{i<j}g(t_i,t_j),\qquad D=(-R)_+ .
\]
Then \((R+D)/7\) majorizes the prime indicator on the retained integers. Summing \(R/7\) uses only a base sifted count, one-factor lower bounds and two-factor upper bounds, all sifting at \(x^a\). For \(D\) we use full factorizations instead. With at most two nonzero weights \(D=0\). With only three factors all of nonzero weight we have \(n\le x^{3b}\), negligible. Thus only 4 through 7 prime factors matter. Eight would require all eight to equal \(x^{1/8}\). This argument accounts explicitly for the case in which the selected primes multiply to the entire integer.

## 2. The integral for the part R

Use the dimension-one linear sieve functions **divided by** \(e^\gamma\), so
\[
 F(s)=2/s\ (1\le s\le3),\quad f(s)=0\ (s\le2),\quad
 (sF(s))'=f(s-1)\ (s>3),\quad(sf(s))'=F(s-1)\ (s>2).
\]
Let \(T(t)=\min((1+t)/2,1-3t/2)\) and \(L(t)=\min(5/8,1-3t/2)\). For \(t\le1/4\) and \(t>u>v\), take \(H(t,u,v)\) to be the maximum of
\[
 T(t),\ T(t+u),\ T(t+u+v),\ \min((5-3v)/8,1-2u),
\]
with \(T(t+v)\) also available if it exceeds \(t+2u+v\), and \(T(u+v)\) if it exceeds \(2t+u+v\). For \(t>1/4\) take \(H=T(t)\). This is a lower choice from [P, (5.7)–(5.8)] in the limit. In particular the fourth term needs to be used only where it strictly exceeds \(T(t)\), justifying its indicator in [P]. Values on boundary hyperplanes are irrelevant.

Our upper estimate for the normalized contribution of \(R/7\) is \(B+C+10^{-5}+o(1)\), where
\[
 B=\frac{F(5)}a
 -\int_a^b \frac{w(t)}{7at} f\left(\frac{L(t)-t}{a}\right)dt
 +\int_{a<u<t<b}\frac{g(t,u)}{7atu}F\left(\frac{L(t)-t-u}{a}\right)dt\,du,
\]
with zero weights omitted, and
\[
 C=\int_{h<v<u<t<1/4,\ v<a}
 \frac{g(t,u)}{7tuv^2}\left[
 f\left(\frac{5/8-t-u-v}{v}\right)
 -f\left(\frac{H(t,u,v)-t-u-v}{v}\right)
 \right]dt\,du\,dv .
\]

Here is the derivation. For a descending prefix of \(j\) prime factors with exponent sum \(s_j\), write \(S_j(y)\) for the count with these factors removed and remaining factors at least \(x^y\). Buchstab's identity gives \(S_j(y)=S_j(h)-\sum_{h\le v<y} S_{j+1}(v)\), summing over one new prime. Start separately at \(j=0,1,2\) with \(y=a\), with the original primes all at least \(x^a\). Iterate until the first term on each branch has cutoff \(h\) or the prefix reaches length 3. After ordering, the coefficient at lengths 0,1,2,3 is respectively \(1,-w(t)/7,g(t,u)/7,-g(t,u)/7\), with \(v<a\) required at length 3. The position of the cut at \(a\) uniquely identifies the starting branch.

Apply the upper sieve for even lengths, lower for odd. If the available total exponent is \(J\), the normalized density, with respect to the product of \(dt_i/t_i\), is bounded in the appropriate direction by
\[
 \frac1y \mathcal F_j\left(\frac{J-s_j}{y}\right),
 \qquad \mathcal F_j=F\text{ for even }j,\quad \mathcal F_j=f\text{ for odd }j.
\]
Indeed, the density of divisibility by an odd squarefree modulus \(d\) is \(1/\varphi(d)\), and Mertens' formula gives \(\prod_{2<q<x^y}(1-1/(q-1))\sim 2C_2 e^{-\gamma}/(y\log x)\), with \(C_2\) the product in \(\Pi_2\). The prefix prime sums give the indicated measures by partial summation. At length 0 take \(J=.49\) by Bombieri–Vinogradov. At lengths 1 and 2 take \(J=T(t)\), and at length 3 take \(J=H(t,u,v)\), using zero if the lower sieve is trivial.

For comparison only, give each branch constant reference level \(L(t)\) determined by the largest prime, with \(5/8\) for the empty branch. All descendants of the empty branch have \(t<a\), hence level \(5/8\). With this replacement the integrals collapse exactly to \(B\). Indeed the derivative in \(y\) of \(\mathcal F_j((L-s_j)/y)/y\) is \(-\mathcal F_{j+1}((L-s_j-y)/y)/y^2\), including the branch where the next lower sieve vanishes. Throughout the unexpanded single-factor and pair terms the arguments are greater than 2 and 1 respectively, as follows by checking the bins. At length 3 the cost of replacing reference by available level is exactly \(C\). At cutoff \(h\) all arguments exceed 12. The total error there is at most
\[
 (F(12)-f(12))\,h^{-1}\big(1+\log(b/h)+\tfrac12\log^2(b/h)\big)<10^{-5}
\]
by Section 5. The reference level is never assumed as a distribution theorem.

## 3. The distribution step with primes in the prefix

This is the analytic step most important to audit. We use the factorization propositions in [P] inside the proof of the distribution estimate. We do **not** identify a prefix times a tail weight with the same-sign linear sieve weight on the entire modulus.

For fixed slack work first in closed rectangular subregions strictly inside each range, freezing the total level just below the minimum available on the subregion. Use the lower sieve only when its argument strictly exceeds 2. Endpoints can be approached by subdivision. To control omitted boundary strips in positive terms, one may sieve just the tail by Bombieri–Vinogradov with total level .47 at cutoff \(h\). In fact \(t+u\le .43\) throughout the positive pair ranges, and the prefix multiplicity in a squarefree modulus is bounded in terms of \(h\). This gives an integrated upper bound by a constant times the strip's logarithmic volume, which tends to zero. Negative terms on omitted strips can be discarded.

For a prefix \(p_1>\cdots>p_j\), write \(p_i=x^{t_i}\). The relevant inequalities are
\[
 t_1+\cdots+t_{i-1}+2t_i<J\quad(1\le i\le j).
\]
For \(i=1\) this holds since \(2t<T(t)\) through .275. For \(i=2\) we require \(t+2u<T(t)\) wherever \(g>0\). In the six bins, the respective upper bounds on \(u\) are .155, .180, .200, .180, .155, .125, also subject to \(u<t\). The only limiting equality is at \(t=u=.200\). The third inequality follows from \(t+u+3v<H\) whenever a nonzero lower bound is used. In addition the tail primes are smaller than the last prefix prime. Thus each prefix concatenated with a tail in \(\mathcal D^\pm(x^{J-s_j})\) belongs to \(\mathcal D^{\rm well}(x^J)\) of [P, Definition 5.1]. Here and below we use slightly reduced levels to preserve strict slack.

For clarity, the following is a way to effect the factorization for sums of moduli. Choose a small \(\delta>0\) well below the fixed level slack, then \(\nu>0\) with \(\sqrt\nu\ll\delta\) and \(\nu<h\). Sieve primes in \([x^\nu,x^y)\) by the ordinary one-dimensional Rosser–Iwaniec linear sieve, at a tail level fixed on the rectangle, using the maximum prefix sum for \(s_j\). For variable \(y=v\) keep the actual cutoff and separate the inequality \(q<p_j\) in the mesh below. The ordinary weights are the signed squarefree products with support in [P, Definition 5.1]. For lower weights the first-prime square condition holds since the argument exceeds 2. The linear-sieve main term estimate applies to this truncated prime set. Its one-sided dimension hypothesis holds uniformly since the Mertens quotient on any interval above \(x^\nu\) is \((1+o(1))\log z/\log w\), and omission of smaller primes only reduces the quotient. Use the fundamental lemma at level \(x^{\sqrt\nu}\) on the smaller odd primes, with relative main-term error tending to zero as \(\nu\downarrow0\). For upper bounds multiply the two upper weights. For lower bounds use
\[
 U_s L_l+L_s U_l-U_s U_l,
\]
where \(s,l\) indicate small and large prime sets and \(U,L\) are upper and lower divisor sums. This is a minorant since each upper sum is nonnegative and the respective true indicators lie between lower and upper sums. Independence of the model densities for the disjoint prime sets gives the required main terms. The extra small modulus is absorbed in the slack.

In every resulting error sum the number of prime variables outside the small modulus is bounded in terms of \(\nu\). Separate these variables, including the prefix, by intervals of ratio \(1+(\log x)^{-K}\), for a sufficiently large fixed \(K\). All order, cutoff and product inequalities defining the weight can be enforced box by box. Boxes meeting an equality can be estimated trivially. Fixing all other variables, the remaining prime in such a box lies in an interval of relative length \(O_\nu((\log x)^{-K})\) and is at least \(x^\nu\). Its reciprocal sum is \(O_\nu((\log x)^{-K}+x^{-\nu})\) even over all integers. Other large prime reciprocal sums are bounded for fixed \(\nu\). The small modulus contributes \(O(\log x)\) in reciprocal sum. Since the total modulus is below \(x^{.63}\), both the progression count and model term are bounded by \(O(x\log x/d)\) for modulus \(d\). This yields negligible boundary error. A variable cutoff uses this same argument with the actual inequality between the tail prime and the final prefix prime.

For an interior box apply [P, Proposition 5.5] to one representative product of the prefix and the large tail primes. The first alternative uses \(T(t)\) and the second uses the three largest prime exponents and \(H\). For every Type II scale \(x^{2\delta}\le N\le x^{1/3+\delta}\) this assigns its prime slots to three groups satisfying [P, (5.3)]. The assignment is fixed throughout the box since all sizes vary by factors \(1+o(1)\), and the strict power slack absorbs this and the small modulus, which can be appended to the third group. After dyadic subdivision it gives
\[
 Q_1\le Nx^{-\epsilon},\quad N^2Q_2Q_3^2\le x^{1-15\epsilon},\quad
 N^2Q_2^5Q_3^2\le x^{2-40\epsilon}
\]
for a sufficiently small \(\epsilon\) compared with \(\delta\). Each group's coefficient depends only on its own product and is bounded in terms of \(\nu\) by unique factorization. This gives the **convolution** required by [P, Proposition 4.4]. There are only a fixed power of \(\log x\) boxes, absorbed by choosing the saving exponent there sufficiently large.

For the prime sequence, use the same prime-to-convolution reduction as in [P, proof of Theorem 1.3 and §5], [M, §5 of arXiv version]. In the threefold Heath-Brown identity, with the roughness cutoff \(z_0\) of [P, Proposition 4.4], a variable in the displayed range for \(N\) gives the Type II estimate just described. The assignment can depend on that scale. Restrict to the range \(x/(\log x)^A\) through \(x\), taking \(A\) sufficiently large and bounding the rest by elementary progression counts. On each dyadic shell use the bilinear scale \(MN\), with logarithmic losses absorbed by the reserved power slack. The cutoff \(z_0\) can be chosen at the top scale to ensure the support condition. For the Siegel–Walfisz condition of a single rough variable, the rough Möbius function equals the convolution of \(\mu\) with the indicator of integers having only prime factors below \(z_0\). The rough indicator similarly equals the convolution of 1 with \(\mu\) restricted to those smooth integers. In both cases the terms with smooth divisor above \(\sqrt N\) are negligible by Rankin's bound
\[
 \sum_{d>\sqrt N,\ P^+(d)<z_0}d^{-1}\ll (\log z_0)^{O(1)}\exp(-\log N/(2\log z_0)).
\]
Apply the usual Siegel–Walfisz estimates on the complementary terms and partial summation for a logarithm. Extra coprimality conditions can be included by divisor exclusion for 1 and by character sums with removed Euler factors for \(\mu\), with the usual divisor losses in [P, Definition 4.3]. In the complementary case the three Möbius variables have lengths at most \(x^{1/3}\), hence all are small, and at most two smooth variables can exceed \(x^{1/3+\delta}\). For one such variable the elementary rough-number estimate [M, Lemma 5.4] applies. For two, the remaining length is \(O(x^{8\delta})\), so [M, Proposition 5.2] applies since the moduli are below \(x^{5/8}\) and \(\delta\) is arbitrarily small. The latter bounds require no special factorization. Here are details for two truncations in the reduction. Partition the identity variables into relative intervals of width \((\log x)^{-B}\). The tuples in boxes intersecting a product endpoint \(X\) have product \(r\) in a strip of width \(O(X(\log x)^{-B})\). Before separating the modulus variables, the total absolute contribution for each such product is bounded by
\[
 (\log x)^{O(1)} \tau(r)^{O(1)}\left(\tau(r+2)^{O(1)}+(\log x)^{O(1)}\right).
\]
Indeed the progression term requires a divisor of \(r+2\), the model is summed with reciprocal totients, and the multiplicities are bounded by fixed divisor powers. Cauchy–Schwarz and the standard fixed moments of the divisor function save arbitrary log powers for sufficiently large \(B\). A grouped coefficient exceeding a sufficiently high power of \(\log x\) can likewise be removed before the bilinear estimate. For a given product its multiplicity is bounded by a fixed power of \(\tau(r)\) times a fixed log power, so another fixed moment bounds the discarded part. In Type II only the grouped complementary variable needs this truncation, preserving the Siegel–Walfisz property of the single variable. Divide the remaining coefficients by their log bounds and absorb these factors and the number of boxes by increasing the saving exponent in the distribution estimates. Contributions of prime powers of exponent at least two can be removed using the same divisor bound and their \(O(\sqrt{x}\log x)\) cardinality. This gives the averaged tail remainder needed in Section 2. Take \(x\to\infty\) first, then remove auxiliary truncations and slack.

## 4. The switched contribution

For each profile of \(r\) prime factors with bin indices \(j_1\le\dots\le j_r\) (numbered 0 through 6), write \(m_j\) for the multiplicities. Use labeled products \(P=\prod p_i\le x\), with factors in the indicated bins, and count those with \(P-2\) prime. Division by \(\prod m_j!\) gives the desired count for squarefree products. Repeated prime factors in this majorant do no harm. If
\[
 I(\mathbf j)=\int_{t_i\in\text{bin }j_i,\ \sum t_i=1}
 \frac{dt_1\cdots dt_{r-1}}{t_1\cdots t_r},
\]
the number of labeled products is \((I(\mathbf j)+o(1))x/\log x\). To see this, sum the last prime by the prime number theorem at \(x/\prod_{i<r}p_i\) when its exponent lies inside its bin, and use prime reciprocal sums for the other factors. Regions a fixed distance beyond the bin contribute negligibly, and boundary strips have arbitrarily small measure since all exponents are at least \(1/8\).

The switched upper sieve gives at most \(((10/3)I(\mathbf j)+o(1))\Pi_2(x)\) for the labeled products with prime shift. Use total level just below \(3/5\) and sifting exponent .21, giving argument in \((1,3)\) and normalized factor \(2/(3/5)=10/3\) in the limit. Ignore prime shifts smaller than the cutoff, which have negligible cardinality. The modulus decomposition is the same upper-tail construction as in Section 3, now without a prefix. If the large-prime part is 1, all three initial products can be taken as 1. Apply [P, Proposition 5.2] to its large-prime part, which lies in the upper support. For [P, Proposition 4.4] use a prime from a nonzero bin as the variable of length \(N\), between \(x^{.125}\) and \(x^{.275}\). A prime indicator restricted to an interval has the required Siegel–Walfisz property by the prime number theorem in progressions for logarithmic moduli and the trivial estimate for larger moduli. Exclusions from a further coprimality condition remove at most the number of prime divisors of that integer. The other factors have bounded multiplicity. One can restrict to \(x/(\log x)^A<P\le x\) and cover it from outside by full boxes of polylogarithmically small relative width. The excess near the upper endpoint is negligible even by bounded multiplicity. On each box use \(MN\) as scale, comparable with \(x\) up to logarithmic factors absorbed in the slack. Replacing the coprime average in that proposition by the full average costs negligibly: for each prime \(\ell\mid P\), \(\sum_{\ell\mid q,\ q\le x}1/\varphi(q)\ll(\log x)^2/\ell\), and \(\ell\ge x^a\). Thus the model density remains \(1/\varphi(q)\) on odd squarefree moduli.

The resulting contribution is bounded by
\[
 S=\frac{10}{21}\sum_{r=4}^7\sum_{\mathbf j}
 \frac{D(\mathbf j)}{\prod m_j!}I(\mathbf j).
\]

## 5. Reproducible integer enclosures

The two programs use only integer operations for the bounds. Decimal approximations in the Python progress output do not enter the comparisons.

### Linear functions

Put \(G(s)=s(F(s)-f(s))\). Then \(G=2\) on \([1,2]\), and \((s-1)G(s)=\int_{s-1}^s G(t)\,dt\) for \(s\ge2\), by differentiation. This implies positivity. Applying the differential equations on successive unit intervals now shows that \(F\) decreases and \(f\) increases. In particular \(f''(s)=(F'(s-1)-2f'(s))/s\le0\) for \(s>2\) away from the knots, with continuous first derivative there. On each smooth unit piece of either function the absolute second derivative is at most 6, by the equations and the formulas on the first pieces.

In `certify.cpp` the grid spacing is \(1/M=1/200000\), with function ordinates truncated down in units of \(1/Q=10^{-13}\). The code uses composite trapezoids on the defining integrals for \(sF(s)\) and \(sf(s)\). The new absolute error after dividing by \(s\) is bounded by the preceding grid sup error through \(s-1\), plus \(1/(2M^2)+1/Q\). All knots are grid points. Even 12 such increments are less than \(2000/Q\). The table gives \(F(12)-f(12)\le4000/Q\) including both errors. Past 12 both functions are trapped between their values there.

### Bounding B and C

For \(B\), the grid index \(i\) means \([i/N,(i+1)/N]\). Take lower endpoint bounds on the negative contribution's magnitude and upper bounds on all positive terms, using that \(L(t)-t\) decreases. Diagonal cells for ordered pairs have half area. The six bin boundaries are grid points. All rational term estimates are rounded outwards in units of \(10^{-18}\), with the factor \(1/a=8\) applied at the end.

For \(C\), `lower` computes a lower bound \(l\) on \(H\) in units of \(1/(8N)\). The minimum of \(T\) over any interval is attained at an endpoint. The two conditional terms are used only if their tests hold on the entire cell. Let \(s=(H-t-u-v)/v\), \(s_0=(5/8-t-u-v)/v\). If \(s_0\le 2\) throughout a box, its contribution is zero. Otherwise set
\[
 z=\max(2,(l-t_{\max}-u_{\max})/v_{\max}-1),\qquad
 d=(5/8-l)/v_{\min}
\]
where \(l\) here is in ordinary exponent units. Since \(f=0\) below 2 and is increasing and concave above 2,
\[
 f(s_0)-f(s)\le \min\{ f(z+d),f(\max_{\rm box}s_0)\}-f(z).
\]
Indeed \(\max(2,s)\ge z\), the increment is at most \(d\) after truncating at 2, and \(f(s)\ge f(z)\). The grid tables and reciprocal factors are rounded outwards. Equal adjacent cell indices give volume factor \(1/2\), or \(1/6\) when all three agree. On grid sizes shown below the per-cell denominator fits a signed 64-bit integer, and the larger numerator uses signed 128-bit arithmetic.

### Bounding the full profiles

In `switch.py`, subdivide the simplex with grid \(1/N\), \(N=6000\). If the left cell indices are \(k_1,\ldots,k_r\), write \(d=N-\sum k_i\). The cell's surface measure in coordinates \(t_1,\ldots,t_{r-1}\) is
\[
 N^{1-r}\frac{\sum_{i=0}^d(-1)^i\binom ri(d-i)^{r-1}}{(r-1)!},\qquad 1\le d\le r-1.
\]
This follows by inclusion-exclusion for a cube cut by a half-space and differentiation in its intercept. Each factor \(1/t_i\) is at most \(N\lceil Q'/k_i\rceil/Q'\) with \(Q'=2^{22}\). Cells above \(1-3a\) can be omitted. Polynomial multiplication collects all products of these rounded reciprocals by index sum. Packing coefficients in base \(2^{192}\) gives exact convolution with no carries since the sum of all coefficients of any one bin polynomial is at most \(Q'(1+\log 8)+6000<4Q'\), and \((4Q')^7<2^{192}\). There are 44 contributing profiles with four factors and 54 with five, with none for six or seven.

### Commands and outputs

```sh
g++ -std=c++17 -O3 -fopenmp -ftrapv certify.cpp -o certify
OMP_NUM_THREADS=4 ./certify 4000 40000
OMP_NUM_THREADS=4 ./certify 6000 80000
python3 switch.py 6000
```

| correction grid | baseline grid | upper bound B | upper bound C |
|---|---|---|---|
| 4000 | 40000 | 3.051137067225619688 | 0.049151500060014707 |
| 6000 | 80000 | 3.050982092468538936 | 0.048474808408077473 |

The first enclosure for the switched contribution is
\[
 \frac{15892255745355865763814978441974375}{163557351043847070298710634370433024}
 < 0.097166258.
\]
Using the second grid, the sum with the cutoff adjustment is at most
\[
 3.050982092468538936 + 0.048474808408077473 + 0.000010
 + 0.097166258 < 3.196634 < 3.1967 .
\]
The coarser grid alone gives less than 3.1975.

## 6. A sharper enclosure of the switched sum

Run `python3 switch_linear.py 6000` using Python 3 with python-flint.
This calculation uses exact integer polynomial multiplication and rational
arithmetic. Decimals printed for individual rows are for orientation only.

Set \(N=6000, Q=2^{40}, K=N/8\). In a cell write \(Nt_i=k_i+u_i\),
\(0\le u_i\le1\), \(k_i\ge K\) and \(\sum_i u_i=d=N-\sum_i k_i\).
Define \(c_k=\lceil Q/k\rceil\) and \(y_k=\lfloor Q/(k+1)\rfloor\).
Convexity bounds each reciprocal by its chord. Consequently
\[
 \frac1{t_i}\le\frac{N}{k_i}\left(1-\frac{u_i}{k_i+1}\right)
 \le \frac{N c_{k_i}}Q\left(1-\frac{u_i y_{k_i}}Q\right).
\]
Thus the slope in the subtracted term has been rounded down before the
nonnegative bracket is multiplied by a rounded-up constant. Put
\(z_i=u_i y_{k_i}/Q\). Since \(0\le z_i\le u_i/K\), the product of
the brackets is at most
\[
 \exp(-\sum_i z_i)\le 1-\sum_i z_i+\frac{d^2}{2K^2}.
\]
The slice measure in coordinates \(u_1,\ldots,u_{r-1}\) is invariant
under coordinate permutations, so the mean of every \(u_i\) is \(d/r\).
The slice volume is \(A(r-1,d-1)/(r-1)!\), where \(A\) is the Eulerian
number. This is the cube-section formula from inclusion-exclusion, with
\(A(m,j)=(j+1)A(m-1,j)+(m-j)A(m-1,j-1)\) and \(A(0,0)=1\).
Only \(1\le d\le r-1\) matters.

For each bin form \(U=\sum_k c_k Z^k\) and \(V=\sum_k c_k y_k Z^k\).
For a labeled profile of bins multiply their polynomials \(U+eV\)
modulo \((e^2,Z^N)\), yielding \(A_0+e A_1\).
Writing \([Z^j]\) for coefficient extraction, an upper bound for the
profile integral is
\[
 \frac{N}{Q^r(r-1)!}\sum_{d=1}^{r-1}A(r-1,d-1)[Z^{N-d}]
 \left((1+d^2/(2K^2))A_0-\frac{d}{rQ}A_1\right).
\]
The factor \(N\) is \(N^r\) from the reciprocals times \(N^{1-r}\)
from the coordinate change. Multiplying by the profile weights
\(10D/(21\prod m_j!)\) and summing gives
\[
 S<0.096948235740 .
\]
The exact rational bound is printed in `switch_linear.out`. The same 44 and 54 profiles contribute.

### Combined enclosure

Run the following two commands on the binary built in Section 5. A zero first argument skips the correction integral.

```sh
OMP_NUM_THREADS=4 ./certify 8000 120000
./certify 0 400000
```

The first run gives \(B\le3.050931295074553168\) and \(C\le0.048138875899514345\). The second sharpens \(B\) independently of \(C\). In units of \(10^{-18}\), the final outward bounds are

| term | upper numerator |
|---|---:|
| baseline \(B\) | 3050858120987723632 |
| correction \(C\) | 48138875899514345 |
| cutoff allowance | 10000000000000 |
| switched part \(S\) | 96948235740000000 |
| sum | 3195955232627237977 |

Hence the upper bound for the integral expression is \(3.195955232627237977<3.195956\). Concluding the assertion at the start of the note requires the analytic distribution argument of Sections 3 and 4. The executable checks address only the finite part of the proof.

## References

- [P] A. Pascadi, [On the exponents of distribution of primes and smooth numbers](https://arxiv.org/pdf/2505.00653), §§4–5 and Corollary 1.4.
- [M] J. Maynard, [Primes in arithmetic progressions to large moduli II: Well-factorable estimates](https://arxiv.org/pdf/2006.07088), §§5, 9 in the arXiv version.
- J. Friedlander and H. Iwaniec, *Opera de Cribro*, AMS Colloquium Publications 57 (2010), fundamental lemma and dimension-one linear sieve.
- J. D. Lichtman, [A modification of the linear sieve, and the count of twin primes](https://arxiv.org/pdf/2109.02851), §6. See also [Primes in arithmetic progressions to large moduli, and Goldbach beyond the square-root barrier](https://arxiv.org/pdf/2309.08522), §7. These provide the Buchstab and switching context. The particular weights and numerical integrations here do not use the numerical tables in those works.

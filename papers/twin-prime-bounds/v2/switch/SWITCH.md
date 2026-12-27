# A switched estimate from seven extractions

We keep the normalization, sieve functions and original seven-unit weight of [the first version](https://github.com/zeykmz/research-factory-papers/tree/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1). Sections II and III there supply the product-distribution and prefix arguments used below. We derive a switched upper bound using no external numerical price table. The use of a sieve to exponent \(1/5\) followed by a separate subtraction is inspired by [Mingus, HYBRID](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/HYBRID.md), including the placement attributed there to Ibarra. The calculation below uses a new first-stage estimate and elementary rational bounds.

## A uniform bound for the first sift

Fix one box of labelled prime products \(W\) in a contributing profile. Each prime factor is at least \(X^{1/8}\), and one chosen coordinate has exponent in \([1/8,.275)\). Its selection is fixed on the box. Let \(I\) be the integral of the product density on the unit-sum section of this box. An upper cost \(K\) for an event means an upper bound \((KI+o(1))\Pi_2(X)\) on the number of these products in the event, where \(\Pi_2(X)=2C_2X/\log^2 X\). Lower costs have the analogous meaning. Subdivision into finitely many boxes is allowed before the limit. Take \(c=1/5\), \(h=1/1000\).

For a sieve of \(W-2\) with prescribed prime divisors of exponents \(t_1>\cdots>t_j\), the same prefix estimates apply as for the unshifted prime sequence in v1. To check this carefully, restrict first to \(W>X/(\log X)^A\) with \(A\) sufficiently large. On each dyadic shell, use the chosen product coordinate as the single variable \(n\) of scale \(N\) in [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2). The scale is strictly interior to \([X^{2\delta},X^{1/3+\delta}]\) for fixed small \(\delta\). The other variables together have bounded multiplicity. The prime coefficient obeys Definition 4.3 as in v1, Section II. Use residue 2. At the empty prefix take the upper support at exponent \(3/5-50\delta\) by Proposition 5.2. For nonempty prefixes we may use Proposition 5.5 or the same selected-subset construction of Lemma 5.7 as in v1. The factorizations concern only the sieve modulus and the intermediate scale. In particular they work for products without using a decomposition of the von Mangoldt function.

The coprime-average replacement still costs \(o(\Pi_2(X))\). For each prime divisor \(p\) of \(W\), the sum of reciprocal totients over multiples of \(p\) up to \(X\) is \(O((\log X)^2/p)\). The number of representations by ordered prefix factors, large tail and small divisor is bounded in terms of the fixed small-prime cutoff, by unique factorization. Thus replacing the average gives the same independent divisibility model, multiplied by \((I+o(1))X/\log X\) instead of the unweighted prime count. This is an additive asymptotic even for a section of zero volume. Squares of primes at least \(X^h\) in \(W-2\) cost \(O_h(X^{1-h})\) by bounded multiplicity. All relative box, small-divisor and product-endpoint estimates of v1, Section II, apply.

One can handle all positive prefix boundary strips here by a simple uniform bound. If \(P\) is the prefix product, write \(W-2=Pm\). Both \(m\) and \(Pm+2=W\) are free of odd prime divisors below \(X^h\). For each such prime there are two distinct excluded residues of \(m\), because every prime dividing \(P\) is at least \(X^h\). An elementary upper sieve gives
\[
 \ll_h X/(P\log^2 X)
\]
possibilities, uniformly for \(P\le X^{5/8}\). Indeed use the even inclusion-exclusion cutoffs \(20+2i\) in bands \([X^{h/2^{i+1}},X^{h/2^i})\) and multiply their upper sums. In the independent model of density \(2/p\), each band has bounded prime-density sum, with survival probability bounded below by a positive absolute constant. The local excess relative to survival is at most \(C^{21+2i}/(21+2i)!\) for an absolute \(C\), so the product is at most a constant times the full survival probability, which is \(O_h((\log X)^{-2})\) by Mertens. The modulus support is below \(X^{.045}\) since \(\sum_{i\ge0}(20+2i)/2^i=44\). The rounding errors sum to \(O(X^{.045}\log X)\) by the divisor bound on the number of residues and its first moment. This proves the estimate after accounting for bounded multiplicity of \(W\). Summation with weights \(1/P\) makes the omitted strips negligible as their logarithmic volume tends to zero.

Now perform three Buchstab extractions on the count sifted to \(X^c\). The coefficients at prefix lengths zero through three are \(1,-1,1,-1\). On \(h<u<t<c\) the inequality \(t+2u<T(t)\) holds since \(t+4u<1\), with \(T(t)=\min((1+t)/2,1-3t/2)\). The level at lengths one and two is \(T(t)\), and the third level \(H_3\) is exactly that of v1. A nonzero third lower estimate requires \(H_3>t+u+3v\). With the constant reference level \(5/8\) the collapsed first term is \(5F(25/8)\). The first three cutoff terms change by at most
\[
 1000(F(12)-f(12))(1+\log 200+\tfrac12\log^2 200)<10^{-5},
\]
since their arguments exceed 12 even at the available levels. Consequently the first-stage cost is at most
\[
 5F(25/8)+10^{-5}+C_c-G_{4,c}-G_{5,c}-G_{6,c}-G_{7,c}.
\]
Here \(C_c\) is the triple correction in v1, Section I, with \(g(t,u)/7\) replaced by 1 and \(t<c\). There is no loss from imposing \(v<1/8\), since \(t+u+3v\ge5v\) and both lower functions vanish for \(v\ge1/8\). The same substitutions apply to the four savings. The fourth and fifth steps are as in v1, Section III. The sixth and seventh use the identical construction starting from fifth prefixes where \(H_5>\sigma_5+2t_5\). For clarity, each even step changes an upper estimate by a positive difference of decreasing \(F\) values, and each odd step changes a lower estimate by a positive difference of increasing \(f\) values. Each uses the new prime in the selected subset together with any nonempty subset of earlier positions, subject to the square tests. Inheritance from the fifth prefix is valid since \(\sigma_5+2t_6<H_5\). A seventh lower estimate is needed only for \(H_7>\sigma_6+3t_7\). Keeping the parent level at the fixed cutoff telescopes by the delay equations. The savings are disjoint successive differences, and their sum is bounded above by \(C_c\) by comparison with the constant level \(5/8\).

## Subtraction over a range of least divisors

For an available nonempty proper subproduct of exponent \(n\), let
\[
 d(n)=\min(1-n,(2+3n)/5),\quad
 e(n)=\min(3(1-n)/4,(2+3(n+c))/5).
\]
On a product box let \(D\) be the best guaranteed lower value of \(d\) among these choices, with fallback .6. Let \(H\) be the maximum of \(D\) and the corresponding guaranteed lower values of \(e\). In particular \(.6\le D\le H\le5/8\). The direct cost \(2/D\) for primality follows from v1, Section IV. For \(H>.6\) we may subtract a lower bound for products whose shift has least prime factor of exponent \(c<y<H/3\), counted in the first-stage estimate. The shifted number itself is too large to be such a prime.

When the active bound is \(H=d(n)\), or a smaller guaranteed value, split the whole modulus greedily with exponent capacities \((n,H-n,0)\). The prescribed prime satisfies the square condition by \(3y<H\), and the remaining lower support satisfies its own square tests. If the active bound is furnished by \(e(n)\), assign the prescribed prime alone to the third modulus factor. Use capacities \((n,H-n-y,y)\). These are nonnegative because \(e(n)>.6\) implies \(n<.2\). The last two conditions in Pascadi (4.15) in the limit now read
\[
 H+n+y\le1,\qquad 5H-3(n+y)\le2.
\]
They follow from \(y<H/3\), \(y>c\) and \(H\le e(n)\). The two remaining capacities split the lower tail by the square tests. In both placements work on compact interior boxes with slightly reduced total level and a still smaller loss on the first capacity. Reserve additional slack for the small-prime divisor and then remove it as in Section II of v1. The subproduct variable obeys the same Siegel–Walfisz estimate as in Section IV of v1.

By Buchstab's identity the saving against the first-stage bound is at least
\[
 \int_c^{H/3} f((H-y)/y)\frac{dy}{y^2}
 =\frac2H\int_0^{5H-3}\frac{\log(1+b)}{2+b}\,db
 \ge \frac2H\left(\frac{5H-3}{5H-1}\right)^2.
\]
Indeed \(f(s)=2\log(s-1)/s\) for \(2\le s\le4\). Substitute \(b=H/y-3\), then \(z=b/(2+b)\). The integrand including the differential becomes \(2\operatorname{arctanh}(z)\,dz/(1-z)\ge2z\,dz\). Thus the displayed elementary expression is a rational lower bound. The formula gives zero at \(H=.6\). The first-stage cost less this bonus may be minimized with the direct cost. The bonus must never be deducted again from the direct cost.

## Integer calculation

All grids have fixed rational endpoints. The unreflected code in sift.cpp uses the linear-sieve tables in v1, Section I, with spacing \(1/200000\), value scale \(10^{13}\), cutoff 12 and error 2000 units per value. It bounds \(C_c\) above using the v1 triple calculation at grid 8000, and \(G_{4,c},G_{5,c}\) below at grids 3200, 1600. The changes are the range \(t<c\) and constant weight numerator 7. The sixth and seventh lower sums in deepsift.cpp likewise use the ordinary, unreflected cells of the accompanying sixth- and seventh-term calculation at grids 1000 and 600. Equal consecutive cell indices contribute a reciprocal factorial per run. We omit all cells outside the tested ranges in lower sums, crediting zero. Each selected candidate must pass its square tests uniformly. The derivative bounds for convex decreasing \(F\) and concave increasing \(f\) above 2 are unchanged.

For a second pair of bounds on the fourth and fifth gains, mirror.cpp uses the reflection argument with grids 2400 and 1400. For clarity, the value of a level at the upper corner is used in the third-prefix activity test only after subtracting \(t+u+3v\). Each admissible affine piece of this difference decreases separately in the coordinates, and the validity of each conditional piece at the upper corner implies validity below it. The corresponding impossibility test at the lower corner follows in the same way. The bound on the sum of two parent levels at centrally reflected points takes the maximum over a repeated candidate, bounded by twice its midpoint value by concavity, and distinct candidates, bounded by the sum of their individual maxima. On the odd step include the truncation threshold \(\sigma_4+3t_5\) as one more parent candidate. For any improved candidate valid throughout the cell, the sum of its two reflected values is at least the sum of its endpoint values by concavity of \(T\). If \(d\) is a uniform nonnegative lower bound on both level increments and \(R\) a lower bound on their sum, the concave nondecreasing lower estimate for the gain as a function of the increment gives the sum of the two gains at \(d\) and \(\max(d,R-d)\) as a lower bound on that pair. Reflection is used only for distinct ordered indices. This comparison precedes rounding. Each depth uses the larger of its two certified savings, never their sum.

For the final switch on each cell use the section geometry of v1, Section IV. With grid denominator \(N\), sorted indices \(k_i\) and \(j=N-\sum k_i\), a subset of size \(m\) and index sum \(a\) among \(r\) coordinates has exponent in
\[
 [l,h_1]=[(a+\max(0,j-r+m))/N,(a+\min(m,j))/N].
\]
The code maxswitch.cpp uses \(l\) in the increasing affine bounds and \(h_1\) in the decreasing ones. The section condition is exact in the limit, and the finite-height displacement is absorbed by the fixed slack before the limit. Take the minimum of the direct prime upper cost rounded up and the screened cost less the bonus rounded down, at scale \(10^{12}\). For a saving \(s\ge0\) relative to the uniform screened price, the credited contribution is
\[
 \frac{D_\mathrm{def}\,N E_{rj}r^r s}{7p(r-1)!\prod_i(rk_i+j)}.
\]
Here \(D_\mathrm{def}\) is the old integer deficit, \(p\) is the product of factorials of equal-index multiplicities and \(E_{rj}\) is the Eulerian section numerator. This is Jensen's lower bound for the section density, with per-cell rounding down at scale \(10^{18}\). As in v1 we credit only four- and five-factor cells. The independent script sections.py evaluates the two rational prices by interval endpoints, reconstructs the Eulerian numerators by inclusion-exclusion and checks the coarse totals.

For the quoted grids the denominator products and numerators have the same bounds as in v1 and the further Buchstab calculation, with \(g=7\). The new bonus fraction uses products below \(10^{29}\), and we use signed 128-bit intermediates. The gain sums are bounded by \(C_c<.056\) as above. The final section gains cannot exceed the entire switched upper bound, which is below 0.1. These bounds are also checks against overflow in the nonnegative accumulators.

## Results and replication

| Component | Grid | Outward value |
|---|---:|---:|
| \(5F(25/8)\), upper | exact table argument | 3.211533703347000000 |
| \(C_c\), upper | 8000 | 0.055375927153383399 |
| \(G_{4,c}\), lower | 2400 reflected | 0.018311868795236487 |
| \(G_{5,c}\), lower | 1400 reflected | 0.008912804581121618 |
| \(G_{6,c}\), lower | 1000 | 0.001341905857771928 |
| \(G_{7,c}\), lower | 600 | 0.000097516866202275 |

After including the cutoff allowance, the resulting universal first-stage price rounded upwards is **3.238255534401**. A shorter replication using only the ordinary fourth and fifth gains from fine.log and no sixth or seventh gains gives 3.241902013014.

The universal price applies to the same switched products under other weights supported in the same exponent range and with a chosen coordinate as above. For an integer weight of total scale \(q\), use its actual deficit instead of the v1 deficit and replace the factor 7 in the section denominator by \(q\). Only those grids on which every relevant bin boundary is a grid point are used. For each choice of weights, first multiply the entire unsieved correction mass by the new universal price and then subtract the newly computed section savings. This replaces the old switched term in full.

As a control for the original weight, the fine grid 1000 gives savings of 0.000249779088276934 and 0.000034016180719856. The full switched term for the **v1 weight** therefore satisfies
\[
 S_{\mathrm{new}}\le
 \frac{3}{10}(.096948235740)(3.238255534401)
 -.000283795268996790
 \le .093899153011643559 .
\]
These two savings and this final value are specific to the original weight.

Use GCC on 64-bit Linux with assertions enabled. The code below reproduces the uniform price and the original-weight controls from scratch.

~~~sh
g++ -O3 -std=c++17 -fopenmp sift.cpp -o sift
g++ -O3 -std=c++17 -fopenmp deepsift.cpp -o deepsift
g++ -O3 -std=c++17 -fopenmp mirror.cpp -o mirror
g++ -O3 -std=c++17 -ftrapv maxswitch.cpp -o maxswitch
export OMP_NUM_THREADS=2
./sift 8000 3200 1600 > fine.log
./deepsift 6 1000 > g6.log
./deepsift 7 600 > g7.log
./mirror 4 2400 > m4.log
./mirror 5 1400 > m5.log
K=$(python3 verify_switch.py --cap)
./maxswitch 400 "$K" > cells400.log
./maxswitch 1000 "$K" > cells1000.log
python3 sections.py "$K"
python3 verify_switch.py
~~~

# Uniform control of the two parts of the sieve

This note checks the conversion of the signed progression estimates into main terms. It gives a bound for the error in replacing the prime measures, uniform over convex cells at a fixed depth even when their mass is zero. The arithmetic discrepancy for the prescribed products and the individual admissible placements remain hypotheses of the lemma. The audit does not certify the numerical integration.

## A coefficient identity

Fix a prefix of distinct descending prime divisors with exponents at least \(h=.001\) to base \(X\). Sift the cofactor at \(X^y\), with \(y\ge h\) no greater than the last prescribed exponent when the prefix is nonempty. Fix \(\nu<h\) sufficiently small. For the odd primes below \(X^\nu\) use the bands of the first distribution supplement. In band \(i\), with exponents in \([\nu/2^{i+1},\nu/2^i)\), put \(m_i=L+2i\), with \(L\) the greatest even integer at most \(1/(4\sqrt\nu)\). For a subset \(A\) of the small primes put
\[
 e(A)=\sum_i (|A_i|-m_i)_+ .
\]
Write \(U_s,L_s\) for the small upper and lower divisor sums. Their coefficients on \(A\) are exactly
\[
 (-1)^{|A|}\mathbf{1}_{e(A)=0},\qquad (-1)^{|A|}\mathbf{1}_{e(A)\le1}.
\]
Indeed the single-band gap consists precisely of the \(m_i+1\) terms, all positive. Subtracting it times the other upper sums adds exactly the subsets with one excess prime. The upper products dominate the nonnegative survival indicators, so the sum of these gap corrections bounds their total excess by telescoping. The logarithmic size of a supported divisor is at most \((2L+5)\nu\), using \(\sum i2^{-i}=2\) and charging the one excess only once.

For the remaining primes with exponents in \([\nu,y)\), denote by \(\mathcal A_+(d),\mathcal A_-(d)\) the subsets with descending exponents \(b_i\) satisfying
\[
 \sum_{j<i} b_j+3b_i\le d
\]
at odd or at even positions respectively. The empty subset is in both families. For \(\mathcal A_+\) assume \(d\ge y\), for \(\mathcal A_-\) assume \(d\ge2y\). Every member has the square inequalities at every position. A position with no cubic test inherits its square inequality from the preceding cubic test by order, except for the first position of \(\mathcal A_-\) which uses \(2y\le d\).

The sums \(U_l,L_l\) with these supports and signs \((-1)^{|B|}\) bound large-prime survival above and below, by induction on the number of primes. In the least-divisor decomposition the upper bound omits subtractions for \(3b>d\) and uses the lower bound on the remainder with parameters \(d-b,b\) otherwise. The lower bound subtracts the upper bound for every \(b\). These operations preserve the required level tests. If the two survival indicators are \(I_s,I_l\), then
\[
 I_s I_l-\{U_s L_l+(L_s-U_s)U_l\}
 =(U_s-I_s)(U_l-I_l)+U_s(I_l-L_l)+(I_s-L_s)U_l\ge0 .
\]
Consequently one can use a **single** coefficient \((-1)^{|A|+|B|}\) on the disjoint union
\[
 \{e(A)=0,\ B\in\mathcal A_-\}\ \sqcup\
 \{e(A)=1,\ B\in\mathcal A_+\}
\]
for the combined lower bound. The upper support is \(e(A)=0,\ B\in\mathcal A_+\). Both branches of the union separate into small and large coefficients. In particular no interaction between subsets has to be absorbed in a modulus coefficient after partitioning.

## Uniform comparison of signed prime sums

Suppose the prefix has length \(j\), belongs to a convex cell in \([h,1]^j\) and has strict ordering. Let the cutoff \(y\) and the large-tail level \(d\) be affine functions of the prefix on the cell, with \(\nu< h\le y\le1\) and \(d\le1\). Constants are allowed. This statement concerns the independent model only. For applications to the discrepancy it suffices to freeze \(d\). Use the two measures on \([\nu,1]\)
\[
 m_X=\sum_{X^\nu\le p\le X}\frac{\delta_{\log_X p}}{p-1},
 \qquad m(dt)=dt/t,\qquad D_X=\sup_I |m_X(I)-m(I)| ,
\]
where the supremum includes intervals of all endpoint types. Assume \(X^\nu>2\). Mertens' theorem gives \(D_X=O(1/(\nu\log X))\) as \(X^\nu\to\infty\), including endpoint atoms and the change from \(1/p\) to \(1/(p-1)\).

For either tail sign let \(A_k\) be the joint cell with \(k\) tail coordinates in the ordered support above. Each section in one coordinate with the others fixed is an interval, possibly empty. If \(Z(\lambda)=\sum_k(-1)^k\lambda^{\otimes(j+k)}(A_k)\), then
\[
 |Z(m_X)-Z(m)|\le
 D_X e^{T}\{ j M^{j-1}+ M^j(1+T)\},
 \qquad
 T=\log(1/\nu)+D_X,\quad M=\log(1/h)+D_X .
\]
Indeed interpolate by \(\lambda_s=(1-s)m+s m_X\), \(0\le s\le1\). The sum is finite by the level bound. Differentiate each tensor power. Integrate first in the differentiated slot against \(m_X-m\), at cost at most \(D_X\). If this is a prefix slot, the other slots have mass at most \(M^{j-1}T^k/k!\). If it is a tail slot the corresponding bound is \(M^j T^{k-1}/(k-1)!\). Strict order gives these factorial divisors even for measures with atoms by disjointness of permutations. Sum over the \(j\) or \(k\) choices, then over \(k\), and integrate in \(s\). For the empty prefix the first summand is zero.

After division by the twin-prime normalization the cost from this replacement is
\[
 O_{j,h}\big(D_X(1+\log(1/\nu))/\nu^2\big)
\]
per cell with bounded exterior coefficient and bounded normalized input mass. This uses the small-prime factor below. In particular the estimate does not require dividing by the volume of a prefix cell or a switched product section.

## Size, signs and normalization

Let \(V_s=\prod_{2<p<X^\nu}(1-1/(p-1))\). In the independent model each odd prime has probability \(g_p=1/(p-1)\). If \(C\) bounds \(\sum g_p\) per band, set
\[
 \rho=e^{2C}\sum_{i\ge0}\frac{C^{m_i+1}}{(m_i+1)!}.
\]
One may take an absolute \(C\) by Mertens' theorem, including the lowest bands. Since \(g_p\le1/2\), each local survival is at least \(e^{-2C}\). The expectation of a local gap is at most the corresponding factorial term without \(e^{2C}\), by expanding the power. Thus
\[
 V_s\le E U_s\le e^\rho V_s,\qquad
 0\le E(U_s-L_s)\le \rho e^\rho V_s.
\]
Here \(\rho\to0\) as \(\nu\downarrow0\), uniformly in \(X\).

Write \(U,L_0\) for the continuous large-prime expectations obtained by summing signed tail masses under \(m\). The least-divisor recursion gives
\[
 U(d,y)=1-\int_\nu^{\min(y,d/3)}L_0(d-t,t)\frac{dt}{t},
 \qquad L_0(d,y)=1-\int_\nu^y U(d-t,t)\frac{dt}{t}
\]
with an empty integral zero. In the normalization \(F(s)=2/s\) for \(1\le s\le3\), \(f(s)=0\) for \(s\le2\), the comparison functions
\[
 U_*=\nu e^\gamma F(d/y)/y,\qquad L_*=\nu e^\gamma f(d/y)/y
\]
satisfy the same recursions with the initial 1 replaced by their values at \(y=\nu\), by the two delay equations.

For an independent sign check define \(r(t)=(1+t)(F(1+t)-f(1+t))/2\). Then \(r=1\) on \([0,1]\) and \(t r'(t)=-r(t-1)\) above 1. Consequently \(t r(t)=\int_{t-1}^t r(u)\,du\) for \(t\ge1\). This excludes a first zero and gives \(0<r(t)\le1/\lfloor t\rfloor!\) by monotonicity and induction. Thus \(F>f\), and \(F\) decreases while \(f\) increases weakly. Indeed on the initial intervals this follows from the formulas and \(sf'=F(s-1)-f(s)>0\) for \(2<s\le3\). At a first loss of strict derivative signs above 3 the opposite delayed value still lies strictly across the gap by monotonicity up to that point. Their common limit is \(e^{-\gamma}\) by the Laplace transform of \((F+f)/2\) as in the first distribution supplement, §2. Thus \(U_*(d,\nu)\ge1,\ L_*(d,\nu)\le1\). The decrease in \(d\) by at least \(\nu\) at each step proves \(U\le U_*,\ L_0\ge L_*\).

Since \(L_*\ge0\), after the measure replacement the combined lower expression is bounded below by
\[
 V_s(L_*-\rho e^\rho U_*) .
\]
The upper one is bounded above by \(V_s e^\rho U_*\). The arithmetic density \(1/\varphi(P er)\) factors over the prescribed primes \(P\), large divisor \(e\), and small divisor \(r\), by disjointness. For arithmetic input mass \((M_0+o(1))X/\log X\), the factor common to both comparison functions after normalization is
\[
 \frac{(M_0+o(1))\log X}{2C_2}\,
 V_s \nu e^\gamma = M_0+o(1)
\]
at fixed \(\nu\), by the product identity \(1-g_p=(1-1/p)(1-(p-1)^{-2})\) and omitting 2. Here \(M_0=1\) on the prime side and equals the labelled section mass for the switched input. The additive loss from the small sieve is \(O_{h,j}(\rho e^\rho)\) on bounded input masses. No sign assumption on a finite-\(X\) lower expectation was used.

## Application to the signed branches

In [Pascadi, Proposition 4.4 and Definition 4.3](https://arxiv.org/pdf/2505.00653v2), pp. 20–21, the signed convolution has \(MN\asymp Y\), a rough Siegel–Walfisz coefficient at \(N\) and the three scale bounds in (4.15). All five sequences must be separately 1-bounded after normalization. There is no extra \(N\le Y^{1/3}\) condition in this proposition. The residue is \(-2\) on primes and \(2\) on products. At fixed \(N\) one may choose a partition of the prime slots from one representative of a relative box, with the strict power margins from the placement proof. Freeze this partition, including which group takes the small divisor. The two disjoint lower supports above require just two separate applications per choice of the remaining subdivisions. This uses discrepancy summed with signs over the prefixes. An absolute value inside the prefix sum would need a different input.

For the analytic book-keeping put \(\Phi_+(d,y)=F(d/y)/y,\ \Phi_-(d,y)=f(d/y)/y\). On a parent of available level \(J\), freeze \(d=J-\sigma\) with its prefix sum \(\sigma\). Then
\[
 \Phi_\pm(d,y)=\Phi_\pm(d,h)-\int_h^y\Phi_\mp(d-z,z)\frac{dz}{z}.
\]
An upper parent uses \(d\ge y\) and the lower integrand vanishes when \(d\le3z\). A lower parent uses \(d>2y\), giving \(d-z>z\) throughout. A zero lower estimate outside this range cannot be expanded by this formula. It may be replaced directly by a stronger admissible estimate. On an expanded branch the same parent level is used at \(h\), so later changes of level charge only the child integral. Finite induction yields additive savings along such a branch. At a choice between a new parent estimate and its former descendant expansion, take the better complete bound on that region and withdraw the other branch. Regional gains in different regions may be summed. A minimum over two global prices applies after each price includes all of its own terms. In particular a terminal subtraction from the sift at .2 need not be valid for a direct estimate with cutoff .21.

These arguments concern finite partitions. Keep all grids, chosen branches, strict interior cells and power margins fixed. With \(\nu\) sufficiently small for those margins, first let \(X\to\infty\), then \(\nu\downarrow0\), remove the margins and exhaust the cells. Prefix boundary strips require a bound for shifted divisors, and strips in the labelled product coordinates require an upper sift on product boxes. The two different bounds in the fifth distribution argument suffice. The uniform estimate here concerns only the model and gives no uniform arithmetic discrepancy for a growing number of cells.

## Exact finite check

Run the standard-library program with assertions enabled.

~~~sh
python3 transfer/model.py
~~~

The check reconstructs cubic support by two methods, checks square support, verifies the signed lower and upper inequalities on every incidence pattern of several finite test families, and compares divisor densities with independent event probabilities by integer arithmetic. The exponents are abstract integer lengths. The finite cases check the identities independently of the asymptotic prime measure or any claim about a record.

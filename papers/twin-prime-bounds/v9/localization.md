# Joint localization of a sifted shift

Here is a uniform transfer result for cells that may constrain **both** the prescribed divisors and the prime labels of a product. The proof uses the signed estimate of v8 Part V and the split sieve of v7 Part III. It gives an explicit bound on the summed loss under refinement. In particular the choice of a subproduct supplying the first convolution variable need not be fixed across a macroscopic region. It will be fixed on each small rectangle, before summing any discrepancies.

## Coordinates and target count

Fix \(h=.001,\ \lambda=3/25\) and the number \(j\) of prescribed divisors. Use either input.

* For \(c=-2\), let \(m\le X\) run over odd primes. There are no label coordinates. Write \(d\mu=1\) on the single point.
* For \(c=2\), let \(m\le X\) run over labelled products of \(r=4,\ldots,8\) primes at least \(X^\lambda\), retaining multiplicities. Use the first \(r-1\) label exponents \(b_i\) to base \(X\), and put
\[
 b_r^*=1-\sum_{i<r} b_i,\qquad
 d\mu=\frac{db_1\cdots db_{r-1}}{b_r^*\prod_{i<r}b_i}
\]
on the simplex where all these exponents including \(b_r^*\) are at least \(\lambda\). Use \(b_r^*\) for the last coordinate only in defining the target region and its limiting integrals.

Restrict \(m>X/\log^6 X\). This removal costs \(O_{j,r,h}(X/\log^6 X)\) in the actual counts since label and prefix multiplicities are bounded. In particular the actual last label exponent differs from \(b_r^*\) by at most \(6\log\log X/\log X\).

For distinct prime divisors of \(m-c\) take a decreasing list of exponents \(1\ge t_1>\cdots>t_j\ge h\), with product of the primes \(P\). Write \(d\tau=\prod_i dt_i/t_i\), including the empty list. Let \(\xi=(t,b)\) denote all free coordinates and \(D\) their number. Let \(E\) be the intersection of the coordinate domain with a Boolean combination of at most \(k\) convex sets. On \(E\) let \(w,y,d\) have Lipschitz constants at most \(L\) in the maximum norm, with
\[
 0\le w\le1,\qquad h\le y\le 1,\qquad y\le t_j\quad(j>0),\qquad 0<d\le1 .
\]
The count \(Z_X\) sums \(w(\xi)\) over these lists with \(\xi\in E\) and cofactor \((m-c)/P\) free of primes below \(X^{y(\xi)}\). No claim is made for fixed individual divisors. The parameter \(d\) is the residual level of the large-prime tail.

## Placement hypothesis and estimate

Fix \(0<\delta<10^{-5}\). For the upper sign require \(d\ge y\) and use the upper tail support. For the lower sign require \(d\ge2y\) and use **both** tail supports. These are the decreasing lists of positive exponents below \(y\) with the preceding sum plus three times the current exponent at most \(d\) at odd positions for the upper support, even positions for the lower. Include empty lists.

At each point of \(E\) assume the following for the prescribed exponents together with every such tail. They can be partitioned into three groups of loads \(a_i\) with
\[
 a_1\le n-2\delta,\qquad
 2n+a_2+2a_3\le 1-2\delta,\qquad
 2n+5a_2+2a_3\le 2-2\delta .
\]
On the prime side require this for all \(n\in[2\delta,1/3+\delta]\). On the product side require one nonempty proper subproduct of the labels at the point, with \(n\) the sum of its exponents, using \(b_r^*\). The subproduct may depend on the point but must work for every tail there. The partition may depend on the point, scale and list. For the uniform placements of v8 Part IV one can use the scale parameter \(n-2\delta\in[0,1/3]\) on the prime side. The other two loads then incur a cost \(4\delta\) in each of the last two tests, absorbed by taking \(6\delta\) below the fixed interior slack. Fixed product scales can use the separate strict placements of v5 Part IX. Multiplying the last two inequalities by \(3/8,1/8\) and adding gives \(n+a_2+a_3\le5/8-\delta\). Thus the entire large modulus has exponent at most \(5/8-3\delta\).

Let \(\sigma=+1,-1\) for the upper and lower signs, with \(\Phi_+(d,y)=F(d/y)/y,\ \Phi_-(d,y)=f(d/y)/y\) in the normalization of v7. For \(0<\sqrt\nu<\delta/100\) and sufficiently small \(\eta>0\) in terms of the fixed margins and dimension, one has
\[
 \begin{aligned}
 \sigma\left(\frac{Z_X}{\Pi_2(X)}
       -\int_E w(\xi)\Phi_\sigma(d(\xi),y(\xi))\,d\tau\,d\mu\right)
 &\le C_{h,j,r}\big[\rho e^\rho+(1+k+L)\eta\big]\\
 &\quad+O_{\delta,\nu,h,j,r}\left(\frac{\eta^{-D}}{\log X}\right).
 \end{aligned}
\]
Here \(\rho\) is the uniform small-prime relative gap of v7 Part III. This includes zero-volume convex sets. At fixed margins one may take \(\eta=(\log X)^{-1/(D+1)}\). The error then tends to zero by taking \(X\to\infty\) and subsequently \(\nu\downarrow0\), even for moving regions with \(k+L=o((\log X)^{1/(D+1)})\). The constants in the last error need no uniformity as \(\nu\) decreases.

## A uniform rectangle estimate

For an axis-parallel box \(B\) in the free product coordinates the unsifted input mass, in units of \(X/\log X\), is
\[
 \mu(B)+O_r(1/\log X)
\]
uniformly, even at the boundary of the simplex. To see this, fix the product \(m'\) of the first \(r-1\) primes. For \(m'\le X^{1-\lambda}\) the prime number theorem bounds the count of last labels by the main term \(X/(m'b_r^*\log X)\) with absolute error
\[
 O_\lambda\left(\frac{X}{m'\log^2 X}+\frac{X^\lambda}{\log X}\right).
\]
For larger \(m'\) there is no contribution. The first errors sum using the bounded reciprocal mass of the prime ranges. The number of allowable \(m'\), including labellings, is \(O_r(X^{1-\lambda}/\log X)\), by fixing all but one of these primes and using the prime counting bound on that one. This handles the second error. Replacing the reciprocal prime measures by \(db_i/b_i\) in the main term costs \(O_r(1/\log X)\) by Mertens' estimate and partial summation in each variable. The truncated \(1/b_r^*\) on any coordinate interval has bounded variation uniformly. On the prime side use the prime number theorem directly.

Consider now one rectangle \(C\times B\) in the prefix and product coordinates, with the ordering and coordinate limits retained. Freeze the level \(d_0\), and allow \(y_0\) to be constant or a constant clipped above by \(t_j\). Assume the indicated placements on the rectangle with margins \(\delta\) at the actual dyadic scales, a single designated subproduct in the product case, and the corresponding sieve range \(d_0\ge y_0\) or \(d_0\ge2y_0\). For unit weight the signed error on this rectangle is at most
\[
 C_{h,j,r}\rho e^\rho\,\tau(C)\mu(B)
       +O_{\delta,\nu,h,j,r}(1/\log X).
\]

Indeed, use the split weights before removing any signs. For each tail length \(l\), all cutoffs, strict ordering and cubic tests are intersections of half-spaces in the \(j+l\) modulus coordinates. There are only boundedly many lengths for fixed \(\nu\). The small divisor has exponent at most \(\sqrt\nu\). In each of the disjoint lower branches it has a coefficient of its own. Thus v8 Part V applies on each branch. The placement version with margins \(\delta\) still gives total large exponent at most \(5/8-3\delta/2\), hence the required modulus bound after attaching the small divisor. For the actual product input, the rectangle \(B\) imposes only separate prime intervals, since \(m\le X\) and the last label lower bound already enforce the simplex.

For clarity, [Pascadi, Definition 4.3 and Proposition 4.4, pp. 20–21](https://arxiv.org/pdf/2505.00653v2) require five separately bounded sequences, roughness and the auxiliary coprimality form of Siegel–Walfisz on the \(N\) sequence. Only the product of the three group coefficients occurs. Assigning groups separately at every modulus without first freezing the partition on a box would not justify this use. At height \(Y\asymp m\), \(\log Y/\log X=1+o(1)\). With \(\epsilon=\delta/200\), the first margin covers \(\epsilon\) and the last two cover \(15\epsilon+2\sqrt\nu\) and \(40\epsilon+2\sqrt\nu\). The small-divisor cost occurs in group three. In the product case there is no extra upper restriction \(N\le Y^{1/3}\). The dyadic convention on p. 8 is \(Q<q\le2Q\), so a singleton 1 has scale \(1/2\), an absolute constant. On the product side one includes the lower threshold \(X/\log^6 X\) among the product endpoints in v8 Part V. The Cauchy–Schwarz bound for the endpoint boxes is unchanged. The reduction for the prime sequence in v8 Part V uses partial summation and the signed threefold identity there. The arbitrary logarithmic saving in the convolution is chosen after all subdivisions at fixed \(\nu,\delta\). The discrepancy after normalization is therefore \(O(1/\log X)\). Removal of the model coprime constraint is exact for retained prime inputs. For each retained labelled product the additional model weight is \(O_{r,\nu}(X^{-\lambda}\log^2 X)\), by summing reciprocal totients over multiples of each product prime.

The interval error for the large-prime measures at fixed \(\nu\) is \(O_\nu(1/\log X)\), also for the moving final cutoff, by the coordinate section estimate of v7. Mertens' product formula gives
\[
 V_s=\prod_{2<p<X^\nu}(1-1/(p-1))
     =\frac{2 C_2 e^{-\gamma}}{\nu\log X}\big(1+O_\nu(1/\log X)\big).
\]
After the measure replacement the upper continuous expectation is at most \(V_s e^\rho \nu e^\gamma\Phi_+\). The lower one is at least \(V_s\nu e^\gamma(\Phi_- -\rho e^\rho\Phi_+)\). These comparisons follow by the recursion and the one-excess small-prime coefficient in v7 Part III. For the band sum bound \(C_0\), one can take
\[
 \rho=e^{2C_0}\sum_{i\ge0}\frac{C_0^{m_i+1}}{(m_i+1)!},\qquad
 m_i=2\left\lfloor\frac1{8\sqrt\nu}\right\rfloor+2i.
\]
Using \(0\le\Phi_\pm\le2/h\) proves the rectangle estimate. Its small-prime error is proportional to the mass of the rectangle. An unweighted \(O(\rho)\) error per rectangle would not suffice under refinement.

## From rectangles to joint cells

Use a regular grid of side at most \(\eta\) and at least \(\eta/2\). Take disjoint half-open boxes, with the last endpoints included. For any box meeting \(E\), choose a limit point \(\xi_*\) in its closure along a sequence in the intersection on which \(y\) tends to its supremum \(y_*\). Let \(d_*\) be the corresponding limit of \(d\). Lipschitz continuity ensures these extensions exist. On the product side pass to a subsequence with constant designated subproduct. Every strictly ordered tail with largest exponent below \(y_*\) satisfying the indicated support at \(d_*\) has a placement at the limit point. In fact shrink all its exponents by a common factor tending to one from below. Each shrunken tail is admissible along the sequence eventually. Pass to the limit in the finitely many possible partitions, first along the sequence and then in the shrinking factor. This argument uses arbitrary positive tail exponents in the hypothesis, without a fixed lower cutoff at this step.

Keep the tail exponents unchanged when moving away from the limit point. The prescribed loads change by at most \(j\eta\) in each group. The product scale changes by at most \(2(r-1)\eta+O(\log\log X/\log X)\), including the displacement in the last label and the dyadic endpoints. This applies to scales of retained inputs. As in v8, discard product endpoint boxes before applying the convolution estimate, so only scales with retained inputs are needed. The perturbation of either of the last two tests is at most \((7j+4r)\eta+o(1)\) in the product case and \(7j\eta\) in the prime case. Thus the margin \(2\delta\) at the limit point gives at least \(\delta\) throughout the box for small enough \(\eta\) and large \(X\). The chosen subproduct is fixed across the box. The argument also handles an empty tail and an empty prefix.

For an interior box wholly in \(E\) use the following bounds.

* Above, take the supremum of \(w\), the infimum of \(y\) and level \(d_*\). Reducing the sifting cutoff enlarges survival. The upper tail support at this frozen level is contained in the one just tested.
* Below, take the infimum of \(w\), level \(d_*\), and cutoff \(\min(y_*,t_j)\) for \(j>0\) or \(y_*\) for \(j=0\). This increases the cutoff relative to the actual requested one. It avoids reusing the last prescribed prime. Both tail supports are covered by the limit argument and \(d_*\ge2y_*\).

These are comparisons on the actual counts, before applying signed sums. The resulting integrand differs from \(w\Phi_\sigma\) by \(O_h(L\eta)\) on this box. Indeed the delay equations give bounded one-sided derivatives on the relevant compact ranges. The cases of a moving threshold and a zero lower ordinate at 2 are included.

For a box meeting \(E\) and its complement, use zero below. Above use unit weight throughout the box, cutoff \(h\) and upper level \(h\). This upper support is contained in the upper support at the limit point. Retain the basic ordering and domain restrictions. The rectangle estimate now bounds the **absolute count** on the crossing box by a constant times its mass plus \(O_{\delta,\nu,h,j,r}(1/\log X)\).

The total mass of crossing boxes is \(O_{h,j,r}((1+k)\eta)\). For a convex set, charge each contact with its boundary to a largest component of a supporting normal and its sign. For each fixed projection box onto the other axes, two contacts with that charge differ by at most \((D-1)\eta\) in the distinguished direction, by the two supporting inequalities. Hence the number of boxes is \(O_D(\eta^{1-D})\) per convex boundary. Domain faces obey the same bound, and all densities are bounded. For \(D=0\) use just the single rectangle. Summing over \(O_{j,r}(\eta^{-D})\) boxes proves the claimed estimate. In particular it requires no variation bound on the function choosing an admissible partition or subproduct.

## Removing the margins

Two elementary estimates also apply **outside** the hypothesis on placements. They concern the actual sifted counts. Fix a sufficiently small constant \(h=.001\).

1. At fixed prescribed product \(P\le X^{5/8}\), write \(m=Pz+c\). The cofactor \(z\) and \(Pz+c\) both avoid odd primes below \(X^h\), the latter by the input conditions. Each such prime excludes two distinct residues of \(z\). This bounds the number of possible inputs by \(O_{h,r}(X/(P\log^2 X))\).
2. At fixed product of the first \(r-1\) prime labels \(m'\le X^{1-\lambda}\), write \(m=m'p\) on the product side. The last prime \(p\) and \(m'p-2\) avoid the same small primes. In the second assertion this follows because the prescribed primes and every factor of the sifted cofactor are at least \(X^h\). Thus the number of possible last labels is \(O_h(X/(m'\log^2 X))\). Each input has boundedly many choices of prefix. This estimate needs no placement of an empty prefix and no distribution theorem.

For these upper estimates first enlarge the ranges of the free variables to \(1\le z\le(X+2)/P\) and \(1\le p\le X/m'\), respectively, retaining only the two residue exclusions at each odd prime below \(X^h\). A short interval of possible last labels may lie next to the simplex boundary. In the enlarged ranges the length \(T\) in the free variable is at least a constant times \(X^{.120}\). Use the even band truncations \(20+2i\) of v5 Part IX at cutoff \(h\). They support divisors up to \(X^{.044}\). With local densities \(2/p\) their main term is at most a constant times \(T\prod_{2<p<X^h}(1-2/p)\ll_h T/\log^2 X\), by the summable factorial relative errors of the bands. The local survival factors are bounded below since \(2/p\le2/3\) and each band has bounded sum. The total residue-counting error is \(O(X^{.044}\log X)\) by the sum of the divisor function. This is absorbed by the same bound for \(T\).

Summing the first estimate in reciprocal prime coordinates bounds strips in the prescribed exponents. Summing the second in the first \(r-1\) label exponents bounds strips in the projected product section. For example a strip of width \(\theta\) about a fixed nonconstant affine function costs \(O(\theta+1/\log X)\) after normalization, by fixing all but one coordinate with nonzero coefficient and applying Mertens' estimate. For an actual product test involving the last label, enlarge its strip by \(O(\log\log X/\log X)\) before projection. The familiar proper subset sums and individual label boundaries remain nonconstant there. A test proportional to the total exponent is not transverse and this argument makes no such assertion about it.

Consequently one can first keep the numerical grids and all finite decisions fixed, remove fixed narrow strips about the relevant prefix and label faces, and retain the strict power margins on the remaining compact pieces. Apply the estimate with \(X\to\infty\), then \(\nu\downarrow0\). Finally approach the limiting levels from below and shrink the strips. All ordinates stay bounded at fixed \(h\). If a lower estimate is unavailable, use zero before any proposed descendant expansion. An earlier choice that is retained on an equality set of positive volume still has to be counted there. Joint strips are controlled by the rectangle argument where margins are common. The two elementary estimates separately suffice for the independent prefix and label faces used when passing to the limiting estimates in this series.

This argument uses Pascadi's convolution theorem as an external input. It gives no control on the sum of absolute progression discrepancies over prescribed tuples. The absolute strip bounds apply to the original nonnegative counts only.


# Independent check of the three-term estimate

The second implementation reconstructs the ordinates by doubled interior prefix sums. It reverses the order of the two outer loops in the baseline, starts the third correction at the smallest prime exponent and solves the support inequalities for the largest, then evaluates the exterior cost on individual fine sections. No prior code is included.

With \(Q=10^{12},M=200000\), the trapezoidal enclosure used here follows from the within-panel kernel \(x(h-x)/2\) for step \(h=1/M\). Its maximum is \(h^2/8\). Integrate the delayed lower function starting at 2, and the delayed upper function starting at 1. Their derivative variations on these respective ranges are at most 1 and 2 by concavity and convexity. The knot at 2 is an integration endpoint for the lower function. Thus the quadrature error in the scaled numerator is at most \(Q/(4M^2)=6.25\). At a nontrivial step the integrated length is at most \(s-2\), so an inductive allowance 25 on the delayed values gives \(s\) times the new absolute error at most \(s+6.25+25(s-2)\le25s\) for \(s\le12\). The initial branches have only rounding error. The end node bounds later arguments by monotonicity and \(F>f\).

For the baseline, lowering the available residual at a right endpoint weakens the negative term and enlarges the positive one. For the third correction the test \(T(x)>x+2y\) is equivalent to \(x+4y<1,\ 5x+4y<2\). Its validity at the upper corner suffices throughout the box. At any ordinate threshold \(c\ge2\), the test \(A>t+u+(1+c)v\) for each available candidate \(A\) persists under coordinate decreases, since its affine slopes are at most \(1/2\). The subtracted ordinate therefore has a lower bound at the upper corner. The reference ordinate and density have upper bounds at the lower corner. This check counts 224,642,899 active cells, including ties with the factorial volume divisor.

For the exterior term the second implementation evaluates \(R\) on complete weight profiles. In every profile with negative \(R\), it enumerates sorted individual indices \(k_i=\lfloor1000t_i\rfloor\) and \(j=1000-\sum k_i\) in \(1,\ldots,r-1\). The last position may be restricted to the required residual interval. The contribution to the mass is
\[
 \frac{1000(-R)\,E(r-1,j-1)}{(r-1)!\prod_\ell m_\ell!}
 \prod_{i=1}^r\frac{\lceil Q/k_i\rceil}{Q},
\]
where the multiplicities count equal **fine** indices. The Eulerian numbers in increasing order of \(j\) are \(1,4,1\) and \(1,11,11,1\). This enumeration directly includes all permitted placements of distinct fine indices inside tied coarse bins. There are 1,567,829 four-factor and 7,083,081 five-factor positive sections. Their counts at each \(j\) agree with the v9 section counts. The exact rational mass coincides with the polynomial result.

The three upper numerators are \(3049112845227181922,\ 54990411284795996,\ 94620286274017956\). Including the one-unit cutoff charge gives **3.198723542785995875**. This checks the numerical control with the same analytic inputs. The script verify.py requires Python 3, a C++17 compiler named g++ and GMP with its C++ interface.

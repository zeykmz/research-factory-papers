# A limit on reweighting and a sharper twin-prime bound

Let \(\pi_2(X)=\#\{p\le X:p,\ p+2\text{ both prime}\}\) and let
\[
 \Pi_2(X)=2C_2 X/\log^2 X,\qquad
 C_2=\prod_{\ell>2\ {\rm prime}}(1-1/(\ell-1)^2).
\]
Using the analytic inputs of [v10](https://github.com/zeykmz/research-factory-papers/tree/f52972b0075422d19ddebd0240c9e5dbf0ec4869/papers/twin-prime-bounds/v10), we obtain
\[
 \limsup_{X\to\infty}\pi_2(X)/\Pi_2(X)\le 3.157460738656992458 .
\]
The estimate allows the possibility that only finitely many twin primes exist. We make no claim of worldwide priority. The manuscript has had no external peer review.

## Two results

We keep the principal sum, the switch on complete products, and the partial-cell estimates of v10. We replace **only** the treatment of triples of distinct prime factors of \(p+2\) with exponents in \([.120,.140)\), each exponent taken to base \(X\). There are two steps.

1. With twenty intervals of length .001 and a fixed rule for the cost of excess subtractions, **every** nonnegative real array of triple weights has net deduction at most \(0.000037706093423479\). The rule uses the left endpoints in the reciprocal density, the exact ordered triple integrals, and the same exterior price \(10/3\) throughout. Part III gives a rational dual certificate.
2. The exponents on each limiting product section sum to one. Exploiting that constraint in the density, with the same twenty intervals and the same price, gives a certified deduction of at least \(0.000037914582991876\). Even the less precise grid argument of Part VI gives \(0.000037914443968391\), above the first ceiling.

The ceiling concerns one specified numerical estimate. It places no restriction on other sieves, other product prices, other partitions, or the actual distribution of primes.

## Replacing the earlier term

Use units of \(10^{-18}\). The earlier endpoint 3157467306812154816 already includes the v9 net deduction 31346427829518. Restore it before using the new deduction. The three prescribed factors give at least 38440041578574 units, and the additional payment is at most 525458586698. Thus
\[
\begin{aligned}
 3157467306812154816 &+31346427829518 \\
 &-38440041578574+525458586698\\
 &=3157460738656992458.
\end{aligned}
\]
The changed sum is on survivors sifted to \(X^{.120}\). Its third prescribed factor has exponent at least .120. The third integral improved in v10 was produced by the least-prime decomposition of the constant, single and pair terms, with third exponent below .120. That earlier contribution stays intact. On complete products the additional payment is made **after** including the entire old deficit. Part IV verifies this pointwise, including products with many overlapping triples.

## Analytic dependence

We use [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2), the split sieve of v7 Part III, signed distribution and modulus placements of v8 Parts IV and V, and localization of v9 Part IV. Part V gives the use of these estimates for the ordered triple integrals and Part IV gives the exterior estimate. All limits in counting primes are taken with the coefficient array fixed. Neither the polynomial evaluation nor the rectangular mesh supplies a distribution estimate. For comparison Pascadi gives 3.20254 on page 32 and the [Mingus working manuscript](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) gives 3.176883 with the same normalization.

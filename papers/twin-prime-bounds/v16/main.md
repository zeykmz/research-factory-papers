# A further upper bound for the count of twin primes

Write \(\pi_2(X)=\#\{p\le X:p,\ p+2\text{ prime}\}\) and \(C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})\), with \(\ell\) prime. The two estimates in this paper are
\[
 L_2=\limsup_{X\to\infty}\frac{\pi_2(X)\log^2X}{2C_2X}
 \le \mathbf{3.156042929040122825}
\]
and, using a shorter argument, \(L_2\le\mathbf{3.159624045825177364}\). Both bounds concern an asymptotic upper count. Neither implies that infinitely many twin primes exist.

## How the two proofs differ

The [compact calculation](https://github.com/zeykmz/research-factory-papers/tree/de1eef4cdaca9a3e0bcffe449882201091321821/papers/twin-prime-bounds/v14/compact) starts with a weighted count over primes. A polynomial in indicators of factors can be negative on certain composites. To compensate, one must count products of labelled primes whose shift by minus two is prime, with a weight equal to the deficit. The two proofs differ primarily in how this payment is bounded.

* **Shorter proof.** Start with the shorter bound in [version 15](https://github.com/zeykmz/research-factory-papers/tree/89813aee73dec510c9f098756e51cb3c2848e5cd/papers/twin-prime-bounds/v15). Part II replaces the uniform payment by the better of two bounds on each section. One isolates only the least factor of the shift. Subtract 2463565713407567 from 3162087611538584931, in units of \(10^{-18}\).
* **Extended proof.** Start instead at 3156082527322025954 from the extended calculation of version 15. Parts III and IV continue a subtraction on the product side. They contribute 25442486429212. Part V changes the eighth step on the original prime side and contributes a further 14155795473917. The total decrease is **0.000039598281903129**. The saving from Part II is inapplicable here.

## Inputs and scope

Both calculations use the signed reduction and split linear sieve of the compact proof with [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20). Use the upper and lower ordinates normalized by \(F(s)=2/s\) on \([1,3]\), \(f(s)=0\) through 2. All limiting levels are approached from below with fixed slack before passage to the limit. On a product section apply the signed estimate to a unit coefficient, then restore the external nonnegative deficit as in the [normalization check](https://github.com/zeykmz/research-factory-papers/tree/8d46b4d1ca8bd52a2c115ef37a8b00da2cdee65b/papers/twin-prime-bounds/audit-v15). The comparisons are internal checks of a research preprint. No external validation or worldwide priority is claimed.

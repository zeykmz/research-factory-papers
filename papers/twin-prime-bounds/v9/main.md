# A three-factor weight for the twin-prime upper bound

Let \(\pi_2(X)\) count primes \(p\le X\) for which \(p+2\) is prime. Write
\[
 C_2=\prod_{\ell>2\ \mathrm{prime}}\left(1-\frac{1}{(\ell-1)^2}\right),
 \qquad \Pi_2(X)=2C_2X/\log^2 X.
\]
With the analytic inputs below, the bound obtained here is
\[
 \limsup_{X\to\infty}\frac{\pi_2(X)}{\Pi_2(X)}\le 3.157477696567040249.
\]
The decrease from [v8](https://github.com/zeykmz/research-factory-papers/tree/84754cf700cbb597172ff388ecf4e7ff882b11dc/papers/twin-prime-bounds/v8) is **0.000234218149201967**. This result is compatible with finitely many twin primes.

## The new term

Consider the number \(p+2\) after sifting it to \(X^{.120}\). For every triple of its prime factors with exponents in \([.120,.140)\), subtract a weight depending on their three exponents. A number can have up to 56 such triples. We sum all their weights before computing the shortfall in the majorant. Only products of seven or eight primes need an additional payment. Part III bounds this payment by computing the volumes of 232 sections in two ways. Part IV gives a localization argument that applies both to the triple and to the payment.

## Arithmetic

Every entry is an integer in units of \(10^{-18}\). The last column gives the signed change relative to v8. A positive change makes the bound weaker.

| Contribution | Signed amount | Change |
|:---|---:|---:|
| Elementary baseline | 3048924828741099645 | −217071357605417 |
| Delay correction | 39460883328171 | 0 |
| Original third upper cost | 49937523182154069 | 0 |
| Initial cutoff | 1 | 0 |
| Prior deductions except fourth replacement | −31578735832100122 | 0 |
| Fourth replacement | −367610993211566 | −103521026509889 |
| Remove excess strip, net | −8131487019588 | −8131487019588 |
| Deficit on full products | 90561708500619157 | 125852149762445 |
| New triple deduction | −31350345195749 | −31350345195749 |
| Excess on full products | 3917366231 | 3917366231 |
| **Total** | **3157477696567040249** | **−234218149201967** |

The fourth replacement uses one choice per pair of bins. The switched estimate uses a separate choice on each of 29 regions, with the competing credits recomputed. The two choices concern different sums. We give both a direct ledger and a reconstruction from the changes.

## Scope and comparison

We use [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2), the split sieve of v7 Part III and the signed estimate of v8 Part V. The previous manuscripts in this series are incorporated by reference. Their texts, data and programs accompany this version. The finite checks test the arithmetic and recorded decisions. The analytic arguments remain open to review.

Pascadi gives 3.20254 on page 32 and 3.203 in Corollary 1.4. A [working manuscript by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) gives 3.176883. These comparisons use the same normalization. This preprint has no external peer review or confirmation of worldwide priority.

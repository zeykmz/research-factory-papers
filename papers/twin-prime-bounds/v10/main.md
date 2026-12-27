# Integrating the eligibility regions in a twin-prime upper bound

Let \(\pi_2(X)\) count primes \(p\le X\) with \(p+2\) prime. Put
\[
 C_2=\prod_{\ell>2\ \mathrm{prime}}\left(1-\frac1{(\ell-1)^2}\right),
 \qquad \Pi_2(X)=2C_2 X/\log^2 X .
\]
With the analytic inputs of [v9](https://github.com/zeykmz/research-factory-papers/tree/83f73c21b6cfc2f6cd90d2fbbc3c025f0681e65c/papers/twin-prime-bounds/v9) we obtain
\[
 \limsup_{X\to\infty}\frac{\pi_2(X)}{\Pi_2(X)}
 \ \le\ 3.157467306812154816.
\]
This bound is compatible with finitely many twin primes.

## Three computations

We give two shorter proofs of weaker upper estimates so that the arithmetic can be checked in stages. Each row stands on its own. The estimates in the first two rows must not be added to the last.

| Numerical argument | Upper coefficient |
|:---|---:|
| Endpoint sums and one price for full products | 3.198723542785995875 |
| Same estimates with fourth and fifth terms | 3.176432354971420521 |
| Full v9 computation with a more precise third term | **3.157467306812154816** |

Parts II and III check the first row with two implementations. Part IV uses only two modest grids in addition. Neither short calculation invokes the new boundary integration, the triple weight, the full regional switch, or any term after the fifth. They share the analytic distribution, placement and sieve arguments with the strongest estimate.

## Proof of the third row

The v9 majorant on integers \(p+2\) sifted to \(X^{.120}\) uses a single-factor weight \(w\), pair coefficient \(G(t,u)=(w(t)+w(u)-1)_+\), a triple weight and two charges on complete factorizations. The only change is to the numerical upper estimate for the third term produced by expanding the **single and pair weight with its constant term**. The triple weight in v9 Part III is a separate sum. All exponents are to base \(X\).

Parts V and VI bound the third term more precisely on cells where one of two groupings of the modulus is available on only part of the cell. There are 5,927,178 cells with a positive recovery. Two choices would give a positive recovery on 12,889 of them. We take the larger integrated lower bound there. Part VII reconstructs the original truncated third cost without importing the previous numerical kernels. Part VIII checks the reflected-cell method used for later terms.

Use units of \(10^{-18}\). Before rounding, the old third upper cost on the retained range is \(1248218274147042719003/25000\). The new lower sum for excess cost is \(32467984016980337/3125\). It uses only \(v<.120\). In particular the v9 strip deletion starting at \(.120\) is applied just once. All earlier withdrawals and upper roundings can be left in place. Subtraction of the floor gives
\[
 3157477696567040249-10389754885433
 =3157467306812154816 .
\]

## Inputs and comparisons

We use [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2), the split sieve of v7 Part III, modulus placements and signed distribution in v8 Parts IV–V, and localization in v9 Part IV. The earlier manuscripts and proof data are included in the archive. Pascadi gives 3.20254 on page 32. A [working manuscript by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) gives 3.176883. These are comparisons of upper coefficients in the same normalization. This research preprint has no external peer review or certification of worldwide priority.

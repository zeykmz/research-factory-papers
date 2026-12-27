# A sharper upper bound for twin primes from disjoint cells and product moments

Let \(\pi_2(X)\) count primes \(p\le X\) with \(p+2\) prime, and set \(C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})\) over primes. With the distribution input and the limiting argument of [v12, Parts II–IV](https://github.com/zeykmz/research-factory-papers/blob/2b2803a990db13aca2d5c2f8b0d64ec7770ab57d/papers/twin-prime-bounds/v12/paper.pdf), our revised estimate is
\[
 \limsup_{X\to\infty}\frac{\pi_2(X)\log^2 X}{2C_2 X}\le 3.156344640767440690.
\]
The main input on arithmetic progressions is [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20). We use its signed formulation with five separate sequences. The proof does not take an absolute value at each prescribed prefix.

## Three replacements

Start at \(3156479631190354386\), the numerator of the v12 estimate at scale \(10^{18}\). Keep the same step weights and the additional payment for triples made in v11. The following changes affect two distinct parts of the decomposition.

| Change | Decrease in the numerator |
|:---|---:|
| Reopen the disjoint part of the 63 omitted blocks | 134098012582992 |
| Integrate the first stopping charge on affine pieces | 542191259511 |
| Bound the mass of the original deficit through degree four | 350219071193 |
| **Total** | **134990422913696** |

Part II changes only the ordinary gains on prime inputs. On the other side, the common charge for the original deficit is a gross multiple of a mass minus lower estimates of credits. Part III increases these credits. Parts IV and V reduce the upper bound for the gross amount at the same cap. Thus the latter two changes are additive. In integer units,
\[
 \begin{aligned}
 \text{new switch}&=90897919961477325-330061483622115\\
 &\quad-21503580428289=90546354897426921,\\
 \text{new total}&=3156479631190354386-134098012582992\\
 &\quad-90547247307757625+90546354897426921\\
 &=3156344640767440690 .
 \end{aligned}
\]
The computation also starts directly from v11, removing the earlier switched charge and applying the full revised lower deduction once. No additional credit is taken from the separate five-factor calculation in v12.

## What has been checked

The archive contains the earlier papers' computational sources and ledgers. The new calculations can be replayed from those inputs. Two traversals agree on the 247 restored rows. The two mass calculations agree on 22 exact rational terms. A third calculation gives a wider enclosure by a different expansion. The enclosure applies only to the gross mass term. Errors in an inherited analytic argument would not be detected by this agreement.

[Pascadi, p. 32](https://arxiv.org/pdf/2505.00653v2#page=32) gives 3.20254 and a [working manuscript by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) reports 3.176883 with the same normalization. This preprint is unrefereed. The comparison establishes neither priority nor infinitude. A finite number of twin primes would also satisfy our inequality.

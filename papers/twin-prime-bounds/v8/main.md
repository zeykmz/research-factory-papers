# Lowering the sifting threshold for twin primes

For \(\pi_2(X)=\#\{p\le X:p,p+2\text{ prime}\}\), put
\[
 C_2=\prod_{\ell>2\ {\rm prime}}\left(1-\frac1{(\ell-1)^2}\right),
 \qquad \Pi_2(X)=\frac{2 C_2 X}{\log^2 X}.
\]
Using the distribution estimate and sieve inputs specified below, we obtain
\[
 \limsup_{X\to\infty}\pi_2(X)/\Pi_2(X)\le 3.157711914716242216.
\]
The decrease relative to [v7](https://github.com/zeykmz/research-factory-papers/tree/0a84b22ba2bcf1dcd0b80839b9e0e700a3dc3d8d/papers/twin-prime-bounds/v7) is **0.000878800893834965**. This inequality is compatible with finitely many twin primes.

## The tradeoff

We sift \(p+2\) to \(X^{3/25}\). Compared with \(X^{1/8}\), the new threshold retains more integers with a small factor. We reduce their weight individually and pay the resulting deficit on each complete factorization. At the new cutoff all three baseline formulas cross a transition of the linear sieve. Using the elementary formulas alone would undercharge the baseline by about \(0.00003946\). We isolate this correction, with its signs, and give two independent enclosures. A separate fourth-factor estimate is available even on some triples where the original lower estimate was zero. It requires a positive intermediate lower estimate. Its net contribution is \(0.000264089966701677\).

## Arithmetic

Use units of \(10^{-18}\). The following upper contributions are rounded up, including one unit for the initial cutoff comparisons.

| Upper contribution | Numerator |
|:---|---:|
| Elementary baseline | 3049141900098705062 |
| Signed delay correction | 39460883328171 |
| Initial third correction | 49937523182154069 |
| Cutoff | 1 |
| Switched estimate for deficits | 90435856350856712 |

Subtract the following compatible lower contributions, rounded down. The selected active term is already net of withdrawals. The fourth-factor term is incremental over the preceding alternatives.

| Principal deduction | Numerator |
|:---|---:|
| Ordinary terms of depths four through seven | 29464265194199893 |
| Earlier inactive improvements | 663218636106502 |
| First remaining factor on inactive triples | 39063533678412 |
| Fourth factor after a positive replacement | 264089966701677 |
| Selected active terms and other fifth terms, net | 164517213931015 |
| Short last factors and depths eight and nine | 1234643295104065 |
| Depths ten and eleven | 13027959080235 |
| Total | **31842825798801799** |

The switched estimate uses \(K=3.232508270266\) from v4. The rounded gross charge is 90801961897519187. The four- and five-factor deductions of 344032512049576 and 22073034612899 are already included. Two complete enumerations reproduce these figures from the v4 regional data and slot table.

## Analytic inputs and scope

We use [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2) for convolutions, the linear sieve comparison of the original supplement and v7 Part III, and the product localization of v5 Part IX with the change in Part IX here. Parts IV and V give direct placement and signed distribution arguments. We use the earlier estimates by reference throughout. Their proof texts, source data and programs accompany this version in the nested source archive.

Pascadi's Corollary 1.4 gives 3.203 in this normalization. A separate [working manuscript by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) gives 3.176883. Our comparison does not establish worldwide priority. This manuscript is unrefereed. The finite verifications do not independently prove the external analytic results or certify their application.

# From cell estimates to the upper coefficient

All entries in this section are in units of \(10^{-18}\) unless otherwise specified. Keep the previous positive weight \(G\) on each pair of leading bins. The ordinary and short final generators include a factor \(1/7\) in the cell integral, so reprice the integer payment by \(7G\). For \(i,j\) the lower indices at denominator 200, the multiplier is
\[
 7G=\frac{7\max(0,W_{5i}+W_{5j}-100000)}{100000}.
\]
Here \(W_s\) is the weight numerator at exponent \(s/1000\), including \(100000\) for \(s<120\). In the large second-exponent calculation this reweighting is already included and the rounding is per leading pair.

## Ordinary and short final intervals

On ordinary cells compare the v14 payment and the improved one. Both are lower bounds for the same integral. Increase the old payment only on cells having no intersection of positive volume with any v6 selected cube. The first two payment columns include all cells and the third gives the change after excluding intersections. On the short final interval the columns cover only the retained cells. Take the entire second payment. With \(E_D\) the eligible ordinary increase and \(S_D\) the new short payment, the exact integers are as follows.

| Depth | Ordinary mesh | \(100000 E_D\) | Short mesh | \(100000 S_D\) |
|---:|---:|---:|---:|---:|
| 4 | 4800 | 89051448192216531 | — | 0 |
| 5 | 2000 | 1407447571081122606 | 1600 | 337511230206424064 |
| 6 | 1000 | 2900292512330657815 | 800 | 2380822462925430370 |
| 7 | 800 | 1960971851331258262 | 600 | 9681719974047189509 |

The earlier net density adjustment before its floor was \(U=114480333502947837859/100000\). Write \(E=\sum E_D,\ S=\sum S_D\). The previous ledger has already subtracted \(\lfloor U\rfloor\). Restore that integer and subtract \(\lfloor U+E+S\rfloor\). In particular the increase on intersecting ordinary cells, 25315825088749195 divided by 100000, is omitted. The unrounded short sum is \(12400053667179043943/100000\).

## Two starting points

Write \(J=26315050899287\) for the eight separate sums of Part V. Starting from v14 we obtain
\[
 3156296420543426384 +1144803335029478
 -1332381505530621-J=3156082527322025954.
\]
For a second computation, start at v11, replace the earlier product charge by its v13 value, and replace the third integral after accounting for the earlier adjustment on its moving faces. This gives
\[
 \begin{aligned}
 &3157460738656992458-90561708500619157+90546354897426921\\
 &\quad-4161175344360-1332381505530621-J=3156082527322025954.
 \end{aligned}
\]
In this check the fractions before flooring are reconstructed directly from the earlier grid rows, and \(J\) is recovered from the first-coordinate totals.

The shorter calculation begins with the compact principal integrals, one unit for the small cutoff and the product mass at price \(10/3\). It takes the complete ordinary payments \(P\) at the four depths and the new region \(J\), omitting the short payments and all regional substitutions. It gives
\[
 3192793240744559534-30679314155075316-J=3162087611538584931.
\]
The two alternatives use different earlier inequalities. Neither is deducted from the other.

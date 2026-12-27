# Extending the earlier bound without overlapping deductions

This part uses the majorant, levels and accounting in versions 9 through 13. All previous computational sources are in the nested archive. A reader interested only in the stand-alone estimate can end at Part XIV. The units throughout this section are \(10^{-18}\).

## The third integral

The first change is to the full integral \(C\) in [v9, Part II](https://github.com/zeykmz/research-factory-papers/blob/23d76b4f77780d197f03049835b8c9492e25dbf6/papers/twin-prime-bounds/v9/principal.md). It has the same \(h,a,H,H_0,G\) and the same \(v<a\) as in Part VI. The extra triple weight is a separate term, as are all the subsequent gains. The old third charge before removal of the strip was 49937523182154069. The strip's contribution to this charge was \(879221627235951993/100000\). Its removal was combined with the withdrawal of later gains using a final downward rounding for the net saving. In particular the amount left for the charge was at least
\[
 49937523182154069-\frac{879221627235951993}{100000}
 \ \ge\ 49928730965881709.
\]
The last integer agrees with the upper estimate obtained directly on the retained region in v10. Version 10 subsequently subtracted 10389754885433 on the moving faces. Hence the amount eligible for replacement is 49918341210996276. The complete estimate in Part VI is 49914180035651916. We decrease the numerator by **4161175344360**. This keeps the old strip withdrawals in place and uses the face contribution only once.

## Ordinary lower sums

The same continuous differences in levels appear at depths four through seven in the earlier argument. On each ordinary cell let \(A\) be the baseline whole-cell floor used in v10 and \(P\) the larger floor used in v12–13, at coefficient \(1/7\). Let \(V\) be the maximum of \(P\) and the new floor from the product of one-dimensional means. Thus \(0\le A\le P\le V\). The new calculation takes the **same terminal candidates and prior estimators** as those used to compute \(P\). In particular the distinct-index check, the corner activity tests and rounding of the prior price precede the density refinement. On every leading block the first price column reproduces the sum of the v10 complete grid and the v12 increments before exclusions. This also checks the grid range after removal of the strip.

When a v6 cube has been selected, keep the existing withdrawals and do not upgrade any intersecting ordinary cell. For a grid interval with lower index \(i\) and denominator \(N\), positive overlap with a selected interval \([a/800,(a+1)/800]\) is equivalent to
\[
 \left\lfloor800i/N\right\rfloor\le a\le
 \left\lfloor(800i+799)/N\right\rfloor .
\]
The first generator tests this in all three coordinates. The second projects the selected intervals back onto each grid and removes duplicate hits. Boundary contact alone has measure zero. The withdrawal lemma in [v13](https://github.com/zeykmz/research-factory-papers/blob/23d76b4f77780d197f03049835b8c9492e25dbf6/papers/twin-prime-bounds/v13/cross/note.md) leaves the prior floor credited on disjoint cells and retains any excess cost of withdrawal on intersecting cells. Thus only \(V-P\) on the disjoint cells is used here.

The other inactive third and fifth replacements are confined to the corresponding regions of inactivity. A zero lower ordinate on an inactive fifth prefix leaves no ordinary fifth improvement and no ordinary continuation to six. The short terminal gains at these depths have last exponent below .020. They contribute outside these grids. At any later depth the inherited level is unchanged, since only integration of the earlier estimates has changed. The positive gains supported on the original products and the separate triple correction in v11 are unaltered.

## Charging only the difference

Multiplication by \(7G\) is constant on each leading block. Let \(U\) denote the old contribution from upgrading \(A\) to \(P\) on the disjoint cells. Recompute it from the v12 full changes less the v13 union of excluded changes. Let \(E\) denote the new contribution from upgrading \(P\) to \(V\) on those cells. The third price column gives \(E\) after reweighting.

| Depth | Denominator | Nonzero blocks | \(100000E\) at this depth |
|---:|---:|---:|---:|
| 4 | 4800 | 570 | 383847816096260362 |
| 5 | 2000 | 665 | 1743651642865967443 |
| 6 | 1000 | 701 | 1605125245665001256 |
| 7 | 800 | 711 | 673280162367399461 |

In total
\[
 U=\frac{110074428635953209337}{100000},\qquad
 E=\frac{2202952433497314261}{50000}.
\]
The amount \(6405141507808813/12500\) from intersecting cells is omitted. The old deduction was rounded down. Reverse it and deduct the floor of the new total. The net decrease is
\[
 \lfloor U+E\rfloor-\lfloor U\rfloor
 =1144803335029478-1100744286359532
 =44059048669946 .
\]
The two changes affect separate bounds for terms of a single continuous inequality. Consequently the revised numerator is
\[
 3156344640767440690-4161175344360-44059048669946
 =3156296420543426384 .
\]
As an additional check, start from the v11 numerator, replace the gross and net charges on the product side as in v13, apply the combined density deduction, and replace the third charge. This gives
\[
 \begin{aligned}
 &3157460738656992458-90561708500619157+90546354897426921\\
 &\quad-1144803335029478-4161175344360=3156296420543426384.
 \end{aligned}
\]
The stand-alone deduction in Part I never enters this last computation.

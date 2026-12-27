# Reinstating deductions on cells disjoint from the selected cubes

This check starts from the unweighted differences of floors in v12. It changes no level, integration measure, interpolation, mask choice or clipping convention. In the 63 omitted leading blocks, discard every ordinary cell whose first three intervals overlap any of the 3,490 selected v6 cubes in positive volume. The rest of each block is eligible for exactly the same change of numerical enclosure as in v12. In particular the third coordinate still ends at .120 and the terminal coordinate starts at .020.

## Checking overlap in reverse

A lower index \(a\) at denominator 800 meets a lower index \(i\) at denominator \(N\) in positive length precisely when
\[
  Na<800(i+1),\qquad 800i<N(a+1).
\]
Start at \(\lfloor Na/800\rfloor\) and increment while the second inequality holds. Apply this rule to all three axes of a selected cube. The leading pair stays in the same block of side \(1/200\), since 800 and every \(N\) are multiples of 200. Preserve only nonincreasing indices. On ordered tuples, a pair of adjacent intersected intervals is either already correctly ordered or equal. In the latter case ordering leaves a simplex of positive volume. Common faces have zero measure.

For every leading pair of fine indices, sort the resulting third indices and remove repetitions **before** pricing. In the two middle grids, directly summing the charges per selected cube would count overlapping ordinary cells more than once. The checks below concern geometry before activity and positivity tests. A separate test enumerates all subintervals of the common refinement and projects them to the ordinary grid.

| Depth | Grid | Common denominator | Intersections | Unique triples | Repetitions |
|---:|---:|---:|---:|---:|---:|
| 4 | 4800 | 4800 | 737280 | 737280 | 0 |
| 5 | 2000 | 4000 | 92574 | 57674 | 34900 |
| 6 | 1000 | 4000 | 27552 | 8620 | 18932 |
| 7 | 800 | 800 | 3490 | 3490 | 0 |

For each excluded triple, sum every continuation in the v12 second implementation, still using the difference between the two cell floors. Subtract this integer from the v12 raw difference on its leading block. On a block hit by no selected cube the v12 change has already been taken, so the additional amount is zero.

There is no need to reverse the old v6 withdrawals. Their full cost remains in the bound. On a touched old cell of unit unrounded amount \(x\), the withdrawal covers the old unit floor by \(\lfloor g_0x\rfloor/g_0\ge\lfloor x\rfloor\) for the positive integer old weight \(g_0\). On each untouched cell this update replaces the old unit floor by the new one. It takes no difference on the touched cells, even if the withdrawal there exceeded the original unit floor. All terms on the block have the same multiplier \(7G\).

| Depth | Removed difference | Remaining difference | Nonzero blocks |
|---:|---:|---:|---:|
| 4 | 800914322144 | 3813383117714 | 62 |
| 5 | 1801678496678 | 12913570445964 | 62 |
| 6 | 1386107117243 | 9115525585133 | 62 |
| 7 | 523181773870 | 12257860285360 | 61 |

After multiplication by \(7G\) on each block, the additional amount before rounding is \(13409801258299129243/100000\) in units of \(10^{-18}\). Combining it with the unrounded v12 density deduction gives \(110074428635953209337/100000\). Taking one floor of this combined value gives \(1100744286359532\). After reversing the previously credited integer \(966646273776540\), the net additional deduction is \(134098012582992\).

## Direct calculation and withdrawal check

For the forward traversal in open.cpp, start instead at a fine triple inside a flagged block and test every possible v6 coordinate from \(\lfloor800i/N\rfloor\) through \(\lfloor(800i+799)/N\rfloor\). Skip the triple on the first selected Cartesian product, then evaluate the v12 aligned kernel on all remaining continuations. This gives the same 247 positive rows as the reverse traversal, including agreement at every leading pair.

The separate program withdraw.cpp uses the v6 kernel to recompute both old amounts on intersecting cells. It checks the floor inequality cell by cell and reconstructs the withdrawals in 49, 44, 41 and 34 leading blocks. The last count can exceed the number of blocks carrying a removed increment, since an old payment can be positive with zero improvement. In all there are 105976149 positive old payments. The old excess rounding loss, \(6905292246559/300000\) in numerator units after reweighting, remains fully charged.

## Reproduction

Run from the current release root with the earlier versions nested under prior. For separate source trees, supply the paths with --v12, --v9 and --v6. The output directory may be empty or contain matching files. With --check DIR the script also compares the remaining increments against grid4.txt through grid7.txt in DIR.

~~~sh
OMP_NUM_THREADS=1 python3 -B cross/cross.py --v12 prior --output OUT
python3 -B cross/check_geometry.py prior/prior/prior/prior/prior/prior/prior/third/selected.txt OUT
~~~

The final line of cross.py reports the floor when the additional amount is taken on its own, followed by its exact value. Use the latter for the combined calculation.

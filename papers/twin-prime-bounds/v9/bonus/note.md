# Choosing the switched fourth estimate by region

The switched calculation in switch/note.md gives the intermediate upper price **0.090561867748577476** at the v9 weights. With those same weights the price used here is **0.090561708500619157**. All integer prices and savings in this part have scale \(10^{18}\) unless marked otherwise.

## Placement and choice

On the inactive region for \(W-2\), let \(t>u>v\) be the prescribed prime exponents, \(\sigma=t+u+v,\ D=\sigma+2v\), and \(J>D\) the alternative third level already chosen. The fourth exponent is \(q<v\). For an upper child at \(B>J\) the extra density relative to that parent is
\[
 \frac{F((J-\sigma-q)/q)-F((B-\sigma-q)/q)}{tuvq^2}.
\]
Keep the same third estimate and every charge for earlier choices. Restrict both fourth calculations to \(t<.200\). They use identical support in the continuous variables, the same upper bound formulas for \(J\), and the unit coefficient appropriate to the switched count.

The two-entry placement of fourth/note.md applies here. In fact for the upper suffix at level \(B-\sigma-q\), the first two entries are bounded by \(\min(q,(B-\sigma-q)/3)\) and the third by \((B-\sigma-q)/5\). At each successful test, only the first two can exceed the narrowed width \(w\). The tested independent capacities therefore accommodate the prescribed prefix and every actual suffix entry exceeding \(w\). Reflection and the square tests give the full assignment at every scale through \(1/3\). A fixed small prime coordinate of the labelled product supplies such a scale on each small rectangle as in switch/note.md. The choice of assignment may depend on the actual tail. Freezing its positions on the relative box gives the signed estimate with the same margins. The older six upper-child masks remain available in this calculation.

For each inactive hundredth region \(R\), write \(A_R\) for the sum of the first four columns of switch/matrix.txt after the three indices. Let \(C_R\) be the final column, using the six masks at grid 16000 and fourth step 4. Let \(D_R\) be the complete two-entry estimate at grid 8000 and fourth step 4, including the earlier masks there. Use
\[
 J_R=A_R+\max(C_R,D_R).
\]
Both meshes align with every boundary of \(R\). Every credited box is inactive throughout and the comparisons to the third estimate are integral comparisons on that region. A change of mesh in the fourth estimate leaves the corner averages for the direct terms intact. Each region selects one complete fourth estimate. These disjoint selections require no subtraction between grids and can be fixed before the limiting argument. The exterior deficit is nonnegative and constant on each labelled section.

## Accounting and replay

The two-entry grid wins in 13 of 29 regions. Retaining the original in the other 16 preserves \(11592038077508\) units. The two original sums \(625746079097599\) and \(736123419786472\) thus give the mixed fourth deduction \(747715457863980\). The inactive sum is \(2422971756890954\). Adding the unchanged active sums gives \(34282856481134504\), so the price before section credits, rounded upward to twelve places, is \(3.231367129212\).

Recompute every subproduct slot as \((U_{R,\ell}-J_R)_+\). Using a competing slot withdraws the entire regional estimate, including the selected fourth sum. Recompute direct, chord and terminal comparisons with the revised price. The gross price falls by \(3430995341219\) units, of which \(3271747382900\) are offset by lost credits. After this withdrawal the net saving is \(159247958319\).

| Product length | Positive sections | Selected credit |
|---:|---:|---:|
| 4 | 1567829 | 315842258392338 |
| 5 | 7083081 | 20719421537023 |

The gross price is \(90898270180548518\) units. Subtracting the two selected credits gives \(90561708500619157\). This replaces the entire intermediate switched contribution.

The rows of regions.txt contain the two lower indices on mesh \(1/200\), the third lower index on mesh \(1/100\), the positive triple count and the unweighted deduction. All 84 rows aggregate by the first two indices to the 52 corresponding rows of fourth/matrix.txt, including the counts. Halving the first two indices with integer floors gives the hundredth regions. The rows of changes.txt give the three region indices, \(C_R,D_R\) and the increase. The file sector3.log contains the complete revised inactive sums, with the original direct-grid header. The two pricing implementations must both match result.log.

Run from this directory with Python 3.10 or later and GCC with OpenMP and signed 128-bit integers. The verifier derives the two grid programs in a temporary directory by restricting the first range and retaining the additional bin index in the counters. Only the expected total changes in the independent price program. The second command tests a smaller grid. The third also rebuilds the production rows, the v4 slot table and the two full price calculations. The option --table PATH reuses a digest-checked little-endian table.

~~~sh
python3 -B verify.py
OMP_NUM_THREADS=3 python3 -B verify.py --checks
OMP_NUM_THREADS=3 python3 -B verify.py --full
~~~

# Checking the continuation against the grid

For coordinates with mesh \(1/N\), scale levels by \(8N\). For a candidate selected sum from \(x\) to \(x+c\) the scaled level is \(T_N(s)=\min(4(N+s),8N-12s)\). Its loss from \(5N\) is \(\max(4w,-12w)\) with \(w=N/4-s\). For complementary square maximum \(m\), the test \(T_N(s)>8(s+m)\) is exactly
\[
 s\le\min\left(N-2m-1,\left\lfloor(2N-2m-1)/5\right\rfloor\right).
\]
The right side is the array called bound on its feasible range. If an entry is negative, every positive selected sum fails. Complementary positions in the original order contribute their previous complementary sum plus twice the new entry. Selecting a position adds to the selected sum alone. Both updates can only worsen feasibility. Thus a partial list with no room for even the least possible additional selected position can be discarded when building future masks. Its present candidate must be evaluated before discarding the list.

For three positions the initial masks are \(1,3,7\) and the two conditional masks \(5,6\), numbering the first position by the lowest bit. The special affine minimum has scaled loss \(\max(3k_3,16k_2-3N)\) at the low corner. At four the earlier masks 4 and 7 are omitted, giving the allowed earlier masks \(1,2,3,5,6\). From five through seven use every nonzero earlier mask. For parent upper bounds include any conditionally available option passing at the low corner. A discarded option cannot have passed elsewhere. At the high corner retain only options that pass throughout. Although \(T_N\) may increase when a coordinate increases, it grows at most four units per step while the activity threshold grows at least eight. Thus a high-corner activity witness works throughout an ordered cell. The tests are required at position three and, for depths six and seven, position five.

For a parent and its reflection, bound the sum of levels by the greater of twice the best midpoint and the sum of the two largest individual upper bounds for distinct candidates. This follows by considering the cases of coincident and different maximizers. This is the reflected estimate in the ordinary v3 moment calculation, with unit pair weight as in v7 and the third cutoff .120 used in v12. The loss convention in the new grid changes the maximum to a minimum. It keeps the same recursion for unrounded levels. The terminal lower estimates need only a subset of the valid masks. They cannot be used in place of the entire parent maximum at the next depth. Ties in the ordered indices restrict the integration volume, with the same activity and eligibility tests.

## Counterexamples to three shortcuts

Use exponents in units of \(1/200\) and levels in units of \(1/1600\). The positive pair condition holds at each displayed tuple. The tests can be repeated by direct subset enumeration in examples.py.

* At \((38,37,13,8,5)\) the levels are \(961,984,984\). The fifth difference is zero. Starting it at \(961\) instead would credit \(f(4.4)-f(3.825)>0\) before the reciprocal factors.
* At \((38,37,14,13,6)\) the levels are \(958,958,976\). The fifth threshold is \(960\). Discarding every fifth child that is inactive at the inherited level misses a valid gain.
* At \((38,35,15,14,7)\) the fifth level is \(955\), below the threshold \(984\). Appending 6 would require an upper ordinate at inherited argument \((955-8\cdot115)/(8\cdot6)<1\). At \((37,36,18,14)\) the analogous problem occurs already at four, since the third level \(948\) is below \(8(37+36+18+2\cdot14)=952\).

The script mask_check.py instruments the grid in a temporary directory. On the mesh of denominator 200 it reconstructs the full list of parent candidates by direct subset enumeration before every visited terminal slice. It compares the upper bound, reflected sum and high-corner witness, and checks both activity requirements when applicable. At every terminal evaluation it checks the single and reflected child bounds and the existence of the selected mask. This is a diagnostic of the finite calculation.

| Depth | Parent slices tested | Terminal evaluations tested |
|---:|---:|---:|
| 4 | 9557 | 11630 |
| 5 | 54837 | 39194 |
| 6 | 126255 | 29236 |
| 7 | 122358 | 17789 |

The default run is independent of earlier datasets. Both tests use assertions.

~~~sh
python3 -B examples.py
python3 -B mask_check.py
~~~

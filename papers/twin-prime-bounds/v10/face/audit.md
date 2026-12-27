# Independent check of the two eligibility tests

All values in this check are changes to the principal upper charge \(C\). The exterior pair coefficient stays nonnegative and constant on each contributing block. The negative triple term of v9 starts at \(v=.120\), while the present cells have \(v<.120\). The v9 truncation at \(v=.120\) and the present recovery are disjoint.

## Which integral was bounded

In a final, strictly ordered cell, the routine lower8 in v7 takes the maximum of lower estimates for single candidates admitted over the whole cell. Its early saturation check uses a lower bound on the same list and the endpoint estimate \(f(12)\). Restricting the list of fixed candidate means cannot increase their maximum. In all cases the lower estimate is at most the normalized mean of \(g(H_b)\), with \(g,H_b\) as in the eligibility calculation. For the ordinary corner bound the exact measure on \(x,y,r\), \(r=1/(Nv)\), is proportional to \(1/((i+x)(j+y))\). A fixed candidate after the lower extension is decreasing in \(x,y\), hence replacing each reciprocal probability density by uniform can only decrease its mean. Separate concavity gives the three chord bounds. The maximum is over the individual means, so no concavity of the maximum is needed.

The v7 upper estimate for \(g(5/8)\) and lower estimate for \(g(H_b)\) bound the normalized mean of the nonnegative difference from above. Multiplication by the v7 upper mass and rounding upward therefore still bound its integral. The additional lower sum against **actual** mass for \(g(H_0)-g(H_b)\) may be subtracted from that upper amount. The density lower bound uses the three upper endpoints. It does not multiply a lower saving by an upper mass. None of these operations changes \(H_0\), the starting level of a descendant, or an earlier comparison on the inactive region.

For fixed formulas the numerator of the argument decreases in every coordinate. Only positive numerators above \(2v\) matter. Thus the lower corner supplies an upper argument for all the admitted candidates. Round it up, using zero up through 2 and omitting the cell at or beyond 12. The upper corner supplies a lower argument for the extra candidate throughout its eligible subset. Round down and clip at 12. Monotonicity is used for the actual solution, with opposite allowances on the two tabular estimates. The comparison with v7 covers all table values. The allowance 2000 exceeds the certified 11 units of v5 Part VII.

## Exhaustion by the complementary exponent

Take \(m\) to be the index of the complementary prime. Let \(x\) denote the selected pair's index sum, containing \(k\). For each \((w,h)=(1,N),(5,2N)\), enumerate integer slacks \(1\le r\le 2w+4\) and recover \(x=(h-4m-r)/w\), requiring integrality. Require eligibility at the lower corner and failure at the upper corner. If both arms cross for the same candidate, give the first arm ownership. For each permitted \(k\), sort \(m,x-k\) as \(i>j\) and test the original bounds. If both candidates cross, give the candidate \(i+k\) ownership of the cell and still evaluate both alternatives. Take the larger integral lower bound once. This addresses both kinds of overlap separately.

The original two refinements cannot skip any such fine cell. Each ancestor contains the two extreme corners and inherits the crossing by monotonicity. Its lower indices pass the necessary inequalities by rounding down. Ties at the coarser mesh are refined, and the ordered children include each strictly sorted descendant once. The recovery omits tied fine indices even if the two leading **block** indices coincide. The checker tests the ancestor inequalities for each positive fine cell.

## Volumes and results

For one constraint \(w(a+c)+4b<r\) on three unit offsets, use the triangular density of \(s=w(a+c)\). The volume equals
\[
 \frac1{4w^2}\int_0^{2w}\min(s,2w-s)\min(4,\max(0,r-s))\,ds .
\]
Every knot is integral. The integrand is quadratic or simpler between successive integers, so endpoint and midpoint values with Simpson weights give the integral exactly. Integer division is checked before storing \(600\) times the volume.

The two ceilings for \(a+c\) are \(p-4b\) and \((q-4b)/5\). The first minus the second is \((3N-16(m+b))/5\). When \(16\mid N\), this changes sign only at an integer offset \(b\). Throughout the open unit cell one ceiling is tighter, hence the intersection volume equals the smaller individual volume. The control omits a candidate where both constraints cut the interior. The full calculation keeps it by this argument. Both rules take the larger saving over the two candidate pairs.

| \(N=32000\) | Positive cells | Both pairs cut | Both profitable | Sum at unit \(1/7\) | Weighted floor |
|---|---:|---:|---:|---:|---:|
| Omit simultaneous cuts within a pair | 5917986 | 16408 | 12865 | 4320992810854 | 10378055735579 |
| Exact intersection | 5927178 | 16410 | 12889 | 4326496055558 | 10389754885433 |

Both give 83 nonempty pair blocks, all with positive weight. The exact weighted recovery in the second row is \(32467984016980337/3125\). The block weights agree with the inherited v8 values below .250 and their application reproduces the old rounded \(C\). The diagnostic comparison with v7 finds no recovered cell numerator exceeding the corresponding previously charged integer. This diagnostic supplements the integral argument.

The program planes.cpp uses the first row by default and the second with -DEXACT_PLANES. With -DCHECK_V7 and the original grid directory on the include path it also checks every sieve ordinate and the original terminal value at each positive cell. The verifier chooses the comparison mode from the recorded production sum. Run from the directory containing verify_face.py.

~~~sh
python3 -B verify_face.py
python3 -B verify_face.py --full --replay
~~~

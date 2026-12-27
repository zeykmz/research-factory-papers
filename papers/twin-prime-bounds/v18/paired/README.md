# Independent paired-density calculation

The ordinary and short-final grids use exactly the v15 mesh, sieve levels, cutoff tests, masks and weights. Each cell is visited once in decreasing index order. The kernel recalculates the preceding whole-cell price and a second lower bound on the same integral. It retains the larger whole-cell floor. The final difference is a replacement for the amount previously entered in the ledger. The goal of this calculation is to decrease a coefficient in an asymptotic upper estimate for the twin-prime count. It supplies no infinitude result.

## Derivation

The relevant earlier estimates are in v14/compact/grids and v15/grids. The notes here give the algebra used by lift.cpp.

1. simplex.md describes the v15 uniform parent witness, mean surplus and simplex price.
2. paired.md derives the sharper parent bound, the retained upper wall, the two mass branches and the estimate for a final tied run.
3. argument.md proves the nonlinear versions of both branches. For the second branch one must first split the paired mass by the reflected sum on each pair of earlier offsets. Simply replacing the earlier density by its mean on the remaining integrand need not be valid.
4. short_ranges.md supplies separate bounds on short-final sums. The file ranges.py checks the integer sizes with unbounded arithmetic.

In the distinct case the input is a nonnegative surplus over a pointwise lower ordinate, bounded above by the difference from a uniform upper ordinate. It has two lower mean estimates. Their maximum determines the mass used for a one-branch bound. The second alternative reserves part of that mass for a different lower estimate using the reflected pair, and uses only the unreserved mass for the other term. The two resulting prices and the original whole-cell price are alternatives. Ties in the earlier indices disable reflection. If the last index ties its predecessor, use only the symmetric run estimate.

For each earlier level the quantity minimum in lift.cpp is a lower witness on the whole ordered cell. An eligible mask at the upper corner remains eligible throughout. The selected-sum function is concave, so the smaller value at the two endpoints bounds that candidate from below. The special third formula takes its minimum at the upper corner. The maximum of the individual lower bounds is still a lower bound for the maximum. It exceeds or equals the old corner value minus four times the number of earlier indices. It is strictly below the ceiling \(5N\), since each nonempty sum ranges over an interval of positive length and the special formula subtracts a positive amount from the ceiling. Thus the improved allowance in upper() is positive. The program also retains the preceding allowance as an independent option.

## Parameter and file conventions

| Name | Depth | Denominator | Terminal lower index | Terminal upper index |
|---|---:|---:|---:|---:|
| grid4 | 4 | 4800 | 96 | preceding index |
| grid5 | 5 | 2000 | 40 | preceding index |
| grid6 | 6 | 1000 | 20 | preceding index |
| grid7 | 7 | 800 | 16 | preceding index |
| short5 | 5 | 1600 | 2 | 31 |
| short6 | 6 | 800 | 2 | 15 |
| short7 | 7 | 600 | 2 | 11 |
| test4 through test7 | 4 through 7 | 200 | 4 | preceding index |
| small4 through small7 | 4 through 7 | 200 | 2 | 3 |

These ranges precede the additional activity, mask and level pruning. The first three indices obey the v15 rules including \(k_3<.120N\). In short-final mode the first index is below \(.200N\) and all earlier indices are at least \(.020N\). The last exponent in these runs is at least .001. The two final ranges are disjoint up to faces of zero measure. No charge from a test run enters the result.

Every nonzero row has five integers. The first two are leading bin indices at denominator 200. The third and fourth are sums of old and new whole-cell floors, including the factor \(1/7\) and in units of \(10^{-18}\). The fifth is the sum of the increases on retained cells only. The last line consists of the depth, grid denominator, ordinary cutoff index and the three column sums. The file small4.txt has only this footer.

For each of the 3490 selected v6 triples \((a,b,c)\) of denominator 800, the projection in one coordinate starts at \(i=\lfloor Na/800\rfloor\) and continues as long as \(800i<N(a+1)\). These are exactly the intervals satisfying \(800(i+1)>Na\) and \(800i<N(a+1)\). Intersect in all three coordinates and merge repeated triples. The .log file gives the denominator, the number of affected leading index pairs, then the triple counts before and after deduplication. The selected cubes touch 63 leading bin pairs at denominator 200.

* On the ordinary domain both price sums include the selected-cube intersections. Only the fifth column excludes them.
* On the short-final domain all columns exclude the selected-cube intersections. The fifth column therefore equals the fourth minus the third.
* Each observed v15 price must match the old sum over the same leading bin, with omitted zero rows treated as zero. The old and new grids are directly comparable because they use precisely the same cells and previous floor. A new positive floor in an old zero cell is permitted.

## Accounting

Use the frozen v9/weights.txt. Multiply each integer column by \(7\max(0,W_{5i}+W_{5j}-100000)\) with the entries below 120 equal to 100000. The sum is an integer numerator with denominator 100000. Let \(d\) be the sum of the fifth-column numerators over all seven production grids and let
\[
 U=114480333502947837859+6357763382935255214+12400053667179043943.
\]
This numerator contains the density and short-final credit through v15. Restore \(\lfloor U/100000\rfloor\) and subtract \(\lfloor(U+d)/100000\rfloor\). All other v15 charges stay fixed. In particular do not take the short-final price a second time. The ledger checks this also from v14 with the v15 side rows.

A separate reduced estimate uses only the ordinary prices and the previously established side contribution. It replaces the old full ordinary sum by the new full ordinary sum. Its exclusion convention differs from the extended calculation. The two estimates cannot be combined by adding their changes.

## Reproduction

Use Python 3.11 or later with assertions enabled, Bash, GCC with signed 128-bit integers, OpenMP and C++17. The production run is limited to three OpenMP threads. No floating approximation enters a result. Each square root is initialized in floating point and then corrected in both directions by checking integer squares.

From this directory, with the version directories as siblings of its parent, the quick checks are

~~~sh
python3 -B ranges.py
python3 -B ledger.py --coarse
python3 -B ledger.py
python3 -B check.py --selected ../../v6/third/selected.txt
~~~

The last command builds both denominator-200 modes with undefined-behaviour checks and a single worker. It recomputes the threshold index by comparing all 97 scores and verifies the new convexity, logarithmic and reflected-product bounds with exact powers. These tests concern the new arithmetic. The earlier mask, chord and placement proofs remain prerequisites.

For a full recomputation use

~~~sh
bash replay.sh
~~~

This runs the source in a fresh temporary directory, compares all ordinary and short-final tables and projection diagnostics byte by byte, then verifies both ledgers. Set V15 and V6 to absolute version-directory paths if using another layout. The complete ledger also reads v9 and v14 via the sibling or nested prior layout. To start a new resumable calculation away from the reference outputs, copy lift.cpp, validate.py and run.sh to an empty working directory and pass the same version paths to bash run.sh. Existing nonempty tables are checked and skipped. A successful writing process moves a .partial file into its final name.

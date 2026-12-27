# Integer replay and a negative control for the parent allowance

Use the following commands from the v15 directory with Python 3.11 or newer and assertions enabled. The full replay uses a GCC-compatible C++17 compiler with OpenMP and the undefined-behavior sanitizer. Set CXX to change the compiler.

~~~sh
python3 -B exact/replay.py --negative-only
python3 -B exact/replay.py > /tmp/ordered-payments.log
cmp /tmp/ordered-payments.log exact/replay.log
~~~

The script reads either the nested archive or the sibling version directories. It imports the explicit subset and sieve-table reconstruction from v14/compact/checks/attack.py. The negative control needs only this earlier calculation. The full replay also reads the v6 selection and v15/grids. It instruments a temporary copy of layer.cpp and runs one thread. No source files are overwritten.

## Why a high corner alone can fail

Take \(N=200,D=4\) and lower indices \((23,22,14,12)\). In units of \(1/(8N)\) the parent witness at the high corner is \(H_{\circ}=988\), while at the three low endpoints the actual parent level is 980. Both values are supplied by selecting the first two entries. At the terminal upper endpoint 13, take positions 1, 3 and 4. Their sum is 50 in grid units. The only complementary test passes since \(8(50+2\cdot22)<1000=T_N(50)\). This attains the level cap. The ordinate gain there equals
\[
 F(404/104)-F(424/104).
\]
With \(M=200000,\ Q=10^{13}\), use the upper grid index for the first argument and the lower for the second, then subtract 4000 table units. This gives the lower bound \(56180813284/Q\). Omitting \(4K\) from the two parent formulas in the surplus estimate would give an upper bound of \(53739127995/Q\), strictly too small. The failure persists on a neighborhood inside the cell by the strict placement tests and continuity there. The implemented allowance gives \(120799434811/Q\).

## What is reconstructed

At \(N=200\) the replay checks the full set of positive payments emitted by the ordinary and short calculations. It reconstructs high-corner masks, terminal choices, the pointwise, reflected, secant and aligned estimates, the upper bound on the gain, both density expressions and both integer floors. For every positive mean surplus it evaluates all 97 threshold options and checks the chosen value against the original orthant estimate by clearing denominators. It independently maps the 3490 selected cubes to 146 triples, rebuilds each leading row and verifies all three payment columns and the footer. Both stored signed ordinate arrays are checked for monotonicity.

| Domain | Positive payments | Positive surplus | Positive extra numerator | Larger final payment |
|---|---:|---:|---:|---:|
| Ordinary | 71448 | 53920 | 53920 | 53920 |
| Short | 1849 | 1560 | 1558 | 1537 |

At short depth four there are no positive payments on the control grid. The control checks cover emitted cells and do not establish a value for any omitted credit. They supplement the continuous estimates and the two production traversals.

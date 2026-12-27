# Short final cells below the old cutoff

Use the v14 means and density calculation with one change to the index set. All \(K=D-1\) preceding indices \(k_1,\ldots,k_K\) are at least \(N/50\), the third is below \(3N/25\), and the first is below \(N/5\). For \(D=5,6,7\) use \(N=1600,800,600\), respectively. Take the terminal index \(r\) from 2 through \(N/50-1\). Thus \(r/N\ge h=.001\) and the terminal bin never ties a preceding bin. Discard every cell whose first three intervals overlap a selected cube in positive volume. This last restriction is optional in the shorter calculation and harmless there.

## Local estimates

Set \(s=\sum_{a\le K} k_a\). At each earlier odd position verify activity by the all-high corner using candidates valid throughout. To bound the previous level from above we must allow **every** eligible earlier mask, including masks used in calculating differences on a different mesh. In direct.cpp a partial selection which would fail even after adding the smallest possible next selected entry may be discarded. The minimum is 2 at every stage in this mode, even if intervening entries can only be prescribed at larger indices. This also retains a mask whose sole later addition could be the small terminal entry. All terminal masks used are individually certified on the entire cell. The second program layer.cpp retains all partial selections. Both implement the same restrictions on terminal choices at the final step.

The estimates of v14 Parts XI–XIII use the lower bound \(k_i\ge4\) for the earlier reciprocal factors. The terminal coordinate has its own inverse-square measure, with mean correction \(1+1/r\). Here it needs only \(r>0\), since ties with the terminal coordinate cannot occur. The clipping, upper argument, secant, harmonic shift, opposite pairs and aligned estimates apply on the full terminal interval. On a wider ordinate span both programs use the wide integer formula. The new estimate for the surplus uses \(s+K\ge5K\), also unaffected. The high-corner lower witness for the preceding level uses no terminal coordinate.

## Accumulation

We give a separate bound since the ordinary terminal sum \(50/N\) need not cover this range. Let \(i,j\) be the leading indices on the grid of denominator 200, so \(4\le j\le i<40\). Set
\[
 U=(i+j+2+(K-2)\min(24,j+1))N/200,\qquad
 r_0=\max(2,\lfloor(4N-8U)/56\rfloor).
\]
Then \(s\le U\). The parent upper level \(H\) is at least \(4N\) in units of \(1/(8N)\), since \(T(t_1)\ge1/2\). Both traversals start at least at \(\max(2,\lfloor(H-8s)/56\rfloor)\). The reciprocal sum in one of the two leading bins is at most \(1/i\) or \(1/j\). The remaining \(K-2\) indices, retaining their internal multiplicities, contribute at most \((\log6)^{K-2}/(K-2)!\). Use the bound \(4.1\) from the preceding calculation and telescope the terminal sum. Before the factor \(10^{18}\), the row total is at most
\[
 \frac{82N}{70ij}\,\frac{(9/5)^{K-2}}{(K-2)!}
  \max(0,1/r_0-50/N).
\]
The maximum over the production and test grids is \(9963/4025<5/2\), using the rational expression displayed. A single cell contributes at most \(82N/(420(N/50+1)^K)<1\). The file ranges.py checks both inequalities by rational arithmetic. All intermediate row sums are nonnegative and fit signed 64 bits. As for the ordinary grids, the final sum is checked separately in unbounded integers.

On a short final row the first two payments are both on the retained cells. Only the second enters the result. The third, equal to their difference, is a check. On the ordinary grids both payments cover the complete cells, and the third column of payments is their difference restricted to the retained region. These two conventions are tested separately.

## A check on the parent allowance

On the ordinary grid \(N=200\) with indices \((23,22,14,12)\), substituting \(H_{\circ}=988\) for \(H_{\circ}-4K\) in both formulas would bound \(Q\Delta\) by 53739127995. At the first three low endpoints and the terminal high endpoint the parent is 980 and the child is 1000. Here \(Q(F(404/104)-F(424/104))\ge56180813284\), violating that bound. The implemented estimate gives 120799434811. The file exact/replay.py verifies these integers and the positive payments at \(N=200\).

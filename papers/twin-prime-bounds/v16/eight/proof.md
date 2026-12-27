# An eighth step with a larger set of placements

The new term is confined to \(t_1<.200\). We change the admissible placements at the eighth step only, leaving the actual inherited levels at the previous seven steps untouched. Some of the new witnesses use only the earlier positions. This does not license their use to claim a larger gain at an earlier step.

## Which part of the old inequality is replaced

Use the notation, normalization and signed expansion of [v15](https://github.com/zeykmz/research-factory-papers/blob/89813aee73dec510c9f098756e51cb3c2848e5cd/papers/twin-prime-bounds/v15/regions.md). The coefficient is \(G=(w(t_1)+w(t_2)-1)_+\) in the original units. Let \(E\) consist of seventh prefixes satisfying
\[
 .200>t_1>\cdots>t_7\ge.020,\qquad t_3<.120,\qquad G>0,
 \qquad H_j>\sigma_j+2t_j\quad(j=3,5,7).
\]
Remove all prefixes with the first three exponents in one of the 3490 selected v6 cubes. This rule is fixed before integrating the eighth entry. It also gives a permissible restriction in the shorter calculation, which allows any measurable subset of the active region defined by the finite cuts here.

On \(E\), replace the old eighth-step improvement by the new one below, and **stop at eight**. Do not take the old improvements at steps eight to eleven there. On its complement use the original chain. Thus in the continuous inequality only the lower estimates at steps four through seven are kept over their previous domains. For steps eight through eleven, keep the old integrals restricted to prefixes off \(E\), and insert the new eighth integral over \(E\) once. This is the least-prime identity applied separately on the two seventh-prefix domains. It makes no comparison of the new eighth improvement to the sum of four old continuous improvements.

The numerical lower sums already charged at depth eight or later require \(t_1\ge .200\). This follows from v7/grid/integration.md for the later depths from v4, v8/tails/note.md for \(t_2<.180\), and v15/side/proof.md for \(t_2\ge.180\). The v6 replacements were removed from \(E\). Other substitutions on originally inactive third or fifth prefixes are excluded by the activity conditions. All ordinary cells on this prefix use the same levels through seven even if a lower sum on a coarser mesh gave them zero. The density changes at those positions estimate the existing integrals and change no level. This proves compatibility with the two ledgers of v15.

## Continuous estimate and placement

Use the exact inherited \(H_3,\ldots,H_7\) in the v14 compact continuation. For \(j=3,5,7\) require \(H_j>\sigma_j+2t_j\) with \(\sigma_j=\sum_{i\le j}t_i\). Continue the negative seventh term by the least-prime identity with cutoff \(h=.001\), keeping the seventh estimate at the same level on the boundary term. The delay equation accounts exactly for this continuation. The new positive eighth term starts with argument \((H_7-\sigma_8)/t_8>1\).

For any nonempty subset of the eight entries, let \(A\) be its exponent sum. Stop the initial segment at the largest selected position. Take the ordered complement \(b_1,\ldots,b_p\) within that segment and put \(M_c=\max_l(\sum_{s<l}b_s+2b_l)\), zero if empty. Define
\[
 J=\min(T(A),1-M_c),\qquad T(z)=\min((1+z)/2,1-3z/2).
\]
The prescribed-subset placement of v14 applies at any level strictly below \(J\) and above \(H_7\). Indeed \(H_7\ge T(t_1)>1/2\), and the two required inequalities are precisely the two in this minimum. The full square inequalities up to seven follow from the starting pair support, the three activity conditions, order and inheritance. The eighth follows from seventh activity and order. All subsequent upper-support sieve factors satisfy the square tests by the cubic tests at odd positions and order. Hence the assignment extends also when the chosen initial segment stops before position eight. No improvement of an earlier parent is inserted. The negative estimates at earlier depths still require both supports as in the split sieve. The same compact localization and prefix strip bounds apply, since \(\sigma_8<H_7\le5/8\), the cutoff is at least \(h\), and only finitely many new comparisons are used.

Set \(H_8=\max(H_7,\max J)\) with this maximum taken only at the eighth step. The additional nonnegative integral has density
\[
 G\left[F\left(\frac{H_7-\sigma_8}{t_8}\right)
       -F\left(\frac{H_8-\sigma_8}{t_8}\right)\right]
 \frac1{t_8}\prod_{l=1}^8\frac{dt_l}{t_l}.
\]
The previously credited eighth-depth cells have \(t_1\ge.200\). All ordinary seventh and earlier terms at the current prefix have terminal exponents at least .020. Inactive third and fifth replacements are excluded by activity. The v6 selected cubes are excluded explicitly. No simultaneous changes to the inherited levels on this region can be assumed without reviewing the comparison again.

## Cell rules

Write \(x_i=\lfloor Nt_i\rfloor,\ z=x_8,\ s=\sum_{l\le7}x_l\). A cell on index \(x\) can meet only v6 bins numbered from \(\lfloor800x/N\rfloor\) through \(\lfloor(800x+799)/N\rfloor\). Reject actual recorded cubes in the Cartesian product of these three lists even when ordering could have removed the overlap.

Use units \(1/(8N)\) for levels. For each mask let \(a,b\) be the lower and upper integer selected sums, and \(c,d\) the lower and upper complementary maxima in index units within the chosen initial segment. At the next position a selected entry increases \(a,b\) by its two endpoints. An unselected entry updates both complementary maxima by the sums of previous unselected entries plus twice the current entry. For the eighth-step candidates record the lower value
\[
 V=\min(4(N+a),8N-12b,8N-8d).
\]
Take the largest over all masks, including those formed earlier. This is a pointwise lower bound on the best additional candidate.

To upper-bound the full old parent, retain every unconditional mask at three, plus the special minimum, and every potentially eligible old mask through seven. At three the unconditional selections are the first one, two or three entries. The conditional selections are the two pairs containing the third entry. At four through seven include the newest position and a nonempty earlier subset, excluding \(\{3,4\},\{1,2,3,4\}\) at four. Conditional eligibility implies \(a+2c<N,\ 5a+2c<2N\). Allow the mask whenever these necessary tests pass. Its old level is bounded above by
\[
 \min(5N,4(N+b),8N-12a,8N-8c).
\]
The last bound follows from \(A+M_c<T(A)\) and \(2T(A)\le1+A\). Omit it for the unconditional masks. The special minimum has upper value \(\min(5N-3x_3,8N-16x_2)\). Denote the maximum of the upper values at seven by \(P\).

For activity at each earlier odd position use the all-high corner value of any unconditional or everywhere eligible old mask. The latter must satisfy \(b+2d<N,\ 5b+2d<2N\). Use the special minimum at its own high corner as well. If the best such value exceeds \(8(\sum_{l\le j}(x_l+1)+2(x_j+1))\), activity holds throughout, since each candidate minus that threshold is nonincreasing in every coordinate. The activity bound itself need not be an absolute level lower bound. All three tests are required.

## Floor calculation

For \(V>P\) bound the initial argument from above by \((P-8s-8z)/(8z)\) and the argument increase from below by \((V-P)/(8(z+1))\). Round the initial argument up and the increment down at mesh \(1/200000\), skip starts at or above 12 and cap the end at 12. Use the v14 third-coordinate table rule, with scale \(10^{12}\) and 25 units of error at each node. By convexity and decrease of \(F\), the stored decrease minus 50, clipped to zero, is a lower integer \(q\). The delay-equation proof of this error bound is repeated in the additional second-exponent calculation.

Start with \(A=2^{68}(100000G)\) and floor \(2A/(2x_l+1)\) successively for \(l=1,\ldots,7\), then divide down by the product of tied-run factorials. This uses the reciprocal midpoint lower integral on each interval and symmetry on tied cells. The terminal inverse square integrates to \(N/(z(z+1))\). Credit \(\lfloor10NAq/(z(z+1))\rfloor\), sum over a leading pair and divide down by \(2^{68}\). The numerator fits signed 128 bits since \(A\le 2^{68}10^5/(N/50+.5)^7\) and \(q\le2\cdot10^{12}+50\). The running pair total is checked before each addition. In the forward program the predivision sum stays below \(2^{126}\), checked before each addition. After division by \(2^{68}\), fewer than \(2^{16}\) pairs each contributing less than \(2^{58}\) fit signed 128 bits. In the reverse program the running sum is tested against \(2^{125}\), and the final total is checked before each addition. The two table accumulators in the reverse traversal fit signed 64 bits. Both stored ordinates are nonnegative and at most \(2Q\), by induction in the trapezoidal recurrence starting with \(2/s\) or zero. The larger initial constant \(4MQ\) receives at most \(9M\) increments of at most \(4Q\), and the zero accumulator at most \(10M\). Both bounds are \(40MQ=8\cdot10^{18}\).

For pruning, an eighth-step candidate selecting a single entry is at most .600. For any candidate of length at least two, \(b\ge a+2\), so the largest possible cell lower value is \(5N-8\) by the two affine arms and integrality of \(N/4\). Thus any previous upper bound at least \(5N-8\) excludes a positive payment by this particular rule. At the last coordinate the two arm inequalities are solved directly to restrict \(z\) for each mask. All exclusions made solely for speed discard nonnegative differences.

## An earlier selection used only at the eighth step

At \(N=400\), take \((76,41,39,37,8,8,8,3)\). The three high-corner activity witnesses are \(1928,1964,1964\) and the respective thresholds \(1912,1792,1936\), all in units of \(1/(8N)\). The old seventh upper level is 1964. Select positions \(2,3,5,6\), stopping the initial segment at six. In units of \(1/N\) the selected sum lies between 96 and 100, and the complement maximum lies between 152 and 154. The old strict test fails even at the low corner, where \(8(96+152)=1984=T_N(96)\) with \(T_N(a)=8N T(a/N)\). The two eligibility inequalities can only worsen as the entries increase. At the new step we have instead the lower bound
\[
 \min(4(400+96),3200-12\cdot100,3200-8\cdot154)=1968>1964.
\]
For this cell every tested selection including position eight has a lower estimate at most 1964. The example distinguishes an earlier selection as an eighth-step witness from an earlier improvement of the inherited level. It is a control cell and is never added to the production sum.

## Using two meshes without overlap

Let \(R=[.185,.200)\times[.075,.125)\) refer to the first two exponents only. At denominator 600 its indices are \(111\le i<120,\ 45\le j<75\). At denominator 800 they are \(148\le i<160,\ 60\le j<100\). Thus no leading cell of either mesh straddles a boundary. Both calculations use the v9 heights, which change only at multiples of .005 for exponents below .200. Both output a row for a leading pair if its sum is positive before the last division by \(2^{68}\), retaining rows that then round to zero.

| Calculation | Rows | Positive cells before rounding | Lower units of \(10^{-18}\) |
|:--|--:|--:|--:|
| 400 comparison only | 1,548 | 1,667,366 | 682060387149 |
| 600 whole region | 4,362 | 187,710,194 | 7715441766973 |
| 600 restriction to \(R\) | 270 | 73,690,885 | 4192404040539 |
| 800 restriction to \(R\) | 480 | 1,276,489,803 | 10632757747483 |

The third row is an exact subset of the stored second row calculation. Discard it before inserting the fourth. The result is
\[
 3523037726434+10632757747483=14155795473917.
\]
This uses only the already weighted per-pair lower integers. There is no fitted extrapolation. The mesh at 200 gives no positive term with the same cell inequalities.

## Independent checks

The forward traversal increments the indices, records selected sums and computes possible intersections by listing all v6 bins that might meet a cell. The reverse traversal decrements the indices within each pair, records the sum and two endpoints of the square maximum on the **omitted** set, and projects each v6 cube onto the new mesh. Its reciprocal mass is carried along the recursion, with tie factorials applied after the seventh coordinate. Its last interval is searched starting at the high end. The independent example check projects exclusions also on a common denominator and reconstructs the displayed mask by enumerating all nonempty subsets.

The additional endpoint test temporarily inserts a direct subset calculation into the forward code. It checks all weakly ordered corners on a sample of 99 positive cells, including parent and child comparisons. This is a finite check. The interior estimates still use the inequalities above.

From this directory with Python 3.11 or later, GCC supporting C++17 and OpenMP, and assertions enabled, run

~~~sh
python3 -B example.py
python3 -B oracle.py
python3 -B eight.py --checks
OMP_NUM_THREADS=3 python3 -B eight.py --full
~~~

The last command recomputes all four stored tables by both traversals. The checks mode runs the 200 and 400 controls with undefined-behavior checks. The plain command eight.py compares the exact rectangle and the stored rows without compiling.

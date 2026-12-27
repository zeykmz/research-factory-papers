# Independent evaluation of the reflected moment grids

The target is the v7 sum at unit pair numerator, keeping the third exponent below .120 as in v9. The code does not import the production generators, their headers, or their ordinate arrays. It computes the four depths separately. Old files enter the comparison only after the new calculation. This is a check of the numerical lower sums, conditional on the integration rules of v3 and the analytic sieve estimates.

## Selection by distance from the maximum

Let the grid denominator be \(N\) and measure levels in units of \(1/(8N)\). Set
\[
 c=N/4,\quad B=5N,\qquad \ell(s)=\max(4s,-12s).
\]
For a selected sum \(x\) the level \(T(x)=\min(4(N+x),8N-12x)\) has loss \(B-T(x)=\ell(c-x)\). If the selected set has \(n\) entries, its possible sums fill \([x,x+n]\) on the rectangular cell. The least loss is
\[
 L=\max(0,4(c-x-n),12(x-c)).
\]
Twice its midpoint loss is \(\ell(2(c-x)-n)\). The high endpoint loss is \(\ell(c-x-n)\). For the extra three-coordinate level \(\min(5N-3v,8N-16u)\), put \(a=3v,b=16u-3N\). The corresponding expressions are \(\max(a,b),\max(2a+3,2b+16),\max(a+3,b+16)\).

Keep the two least values of \(L\) with repetitions, the least doubled midpoint loss, and the least high-end loss of a choice admissible throughout the cell. With \(A\) the smallest \(L\) and \(P\) the smaller of the doubled midpoint minimum and the sum of the two least \(L\)'s, the bounds on the parent and on a reflected pair are \(B-A,2B-P\). The sum of two least losses accounts for distinct choices. A common choice uses the midpoint bound. When earlier indices tie the inherited rule takes \(P=2A\) for the terminal evaluation.

The selected sum \(x\) and the complementary square maximum \(m\) obey the strict test \(T(x)>8(x+m)\) exactly when
\[
 x\le b(m)=\min\left(N-2m-1,\left\lfloor\frac{2N-2m-1}{5}\right\rfloor\right).
\]
Store \(b\) once. Keep both corner values of \(m\) for each partial selection. Every future candidate must select a further entry at least \(N/50\), and the complementary square maximum cannot decrease. Therefore remove the selection whenever \(x+N/50>b(m)\) at the low corner. The initial triple is explicitly enumerated. Later entries either extend the selected sum or update the complementary maxima. The two exclusions at depth four concern only the candidates at that depth. Their partial selections can still lead to candidates at higher depths.

## Last coordinate

Let \(K=D-1\) be the preceding length, \(s\) the sum of its lower indices, and \(z\) the terminal index. A new candidate selects \(z\) and at least one preceding coordinate. Write \(x\) for the preceding selected sum and \(n\) for the number of selected positions including \(z\). In addition to the upper-corner complementary condition \(z\le b(m_{\rm high})-x-n\), require
\[
 -\left\lfloor(P-1)/12\right\rfloor
 \le 2(c-x-z)-n\le \left\lfloor(P-1)/4\right\rfloor .
\]
This is the strict doubled midpoint test \(\ell(2(c-x-z)-n)<P\) of the inherited lower estimator. It restricts each state to an integer interval. Intersect with the inherited limits on \(z\) and take the two lower envelopes
\[
 U=\min\max(L_1,L_2),\quad V=\min(L_1+L_2),\quad
 L_1=\ell(c-x-z),\quad L_2=\ell(c-x-z-n).
\]
The two minima may use different selections. If \(V\ge P\) no reflected or pointwise gain can be positive, because \(2U\ge V\) and \(P\ge 2A\). The inherited rule skips a cell if neither increment is positive even when the reciprocal-coordinate method might have helped.

At odd depth set \(a=B-8(s+3z)\), \(b=a-8(K+3)\), \(E=\min(A,b)\), \(R=\min(P,b+\min(A,a))\) to account for clipping. At even depth use \(E=A,R=P\). The first increment is \(d=(E-U)_+\). The second is \(\max(d,R-V-d)\) on distinct indices and \(d\) otherwise.

Reconstruct the tables of \(f,-F\) on a grid of denominator 200000 with value scale \(10^{13}\) from the endpoints and twice the strict interior sum of each trapezoidal integral. Use the v3 reciprocal-coordinate mean bound with parent levels \(B-A,2B-P\), child levels \(B-U,2B-V\), and the original 4000 and 4001 allowances. Evaluate the child chord as a weighted sum of both ordinates, rounding toward negative infinity even for the negative function. Compare the two lower integrals before division, counting the factorials of ties. The terminal routine returns the rounded sum in units of \(10^{-18}\).

## Comparison

The output rows specify the two leading indices on the grid of width .005 and the integer sum. A last line records depth, full denominator, first permitted index and total. Compare these rows and all missing pairs against v7/grid after subtracting precisely v9/slab. The weighted sum printed by verify.py is rational before final rounding. Separate rounding conventions in an existing endpoint ledger must be preserved.

Use Python 3 and GCC with C++17, signed 128-bit integers, OpenMP, and assertions enabled. Thread count is capped at two. The switches --coarse, --strips and --full regenerate respectively the 200-grid comparison, the discarded production strip, and all three calculations. The explicit --v7 and --v9 paths refer to the roots of the corresponding reproduction trees.

The verifier defaults to the archived depths. A specific nonarchived depth can be regenerated with --depth D --full. Limit the source to the indicated denominators or smaller multiples of 200, and use the terminal cutoff .020.

For the signed chord at the production denominators, if it is evaluated, the width of the rounded argument interval is at most
\[
 200000\left((12D+8K)/(8z)+13/(z+1)\right)+2.
\]
Indeed, the upper argument is at most 12 and before division the two numerators differ by at most \(12D+8K\) level units. With \(z\ge16\), this gives a width below 450000. The convex chord numerator has magnitude at most the width times \(2\cdot10^{13}\), so it fits in signed 64 bits. A signed 128-bit fallback handles wider intervals on coarse grids. The final multiplier and divisor use signed 128-bit arithmetic throughout.

# Weight transfer for the first-tail deduction

Keep the pointwise increment and all support restrictions of the first-tail proof. Subdivide the lower sum by the first two coordinates into squares of side \(1/200\). The grids \(N=1000\) and \(N=128000\) refine every weight interval in this region. Let \(t,u\) be the lower endpoints of one such square and \(B\) its summed numerator in the original units of \(10^{-18}\). The original weight \(g/7\) has
\[
 g=4-1_{t\ge.2}-1_{u\ge.125}>0.
\]
The new weight is \((W(t)+W(u)-d)_+/d\), with \(d=1572\) and \(W\) the integer numerators in weights.txt, continued as \(d\) below .125. Both weights are constant in the square up to null faces. The replacement numerator on this square is
\[
 \left\lfloor B\frac{7(W(t)+W(u)-d)_+}{dg}\right\rfloor .
\]
This remains a lower bound since the ratio is nonnegative and constant. The old upper bound on every earlier placement is independent of the weight, so the same pointwise subtraction applies. Use this **instead of** the original first-tail deduction, with all earlier estimates reweighted consistently.

The file matrix.txt lists the nonzero groups by \(N\), lower endpoints in thousandths, positive cell count and original numerator. Summing back across the second variable and on each side of \(t=.2\) recovers both counts and numerators of the first-tail calculation. The file result.txt gives \(N\), side (0 below .2), count, original numerator and reweighted numerator. Only the fine sum is used.
\[
 11226250167928+29992428650341=41218678818269 .
\]
This gives an additional deduction of **0.000041218678818269** for the new weights.

From this directory run the following commands. The first checks the weights, the two sets of totals and all coarse groups by independent rational corner evaluations. The second also repeats the fine enumeration.

~~~sh
python3 verify.py
OMP_NUM_THREADS=4 python3 verify.py --full
~~~

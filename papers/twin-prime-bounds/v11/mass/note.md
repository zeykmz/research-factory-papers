# Charging a triple coefficient on twenty small intervals

Fix the v9 step weights and write \(D=100000\). The small intervals are
\[
 [(120+i)/1000,(121+i)/1000),\qquad 0\le i<20 .
\]
An input row \(i,j,k,C_{ijk}\) has \(19\ge i\ge j\ge k\ge0\) and nonnegative integer last entry. Omitted triples have coefficient zero. The weight for each occurrence is \(C_{ijk}/D\). Equal indices can refer to different primes in the same interval. The exterior calculation applies to any fixed such array, including arrays for which the payment occurs at product lengths other than seven and eight.

## What is charged

Keep the pair terms and the original deficit payment of v9. For a sorted profile of \(r\) prime labels let \(W_\ell\) denote their integer single heights. Put
\[
 R_D=D-\sum_\ell W_\ell+\sum_{\ell<j}(W_\ell+W_j-D)_+ .
\]
Let \(P\) be the sum of the integer coefficients over all three-element subsets of the **positions** of the small labels, ordering the indices for lookup. The additional integer payment is
\[
 E_D=(P-\max(R_D,0))_+ .
\]
Indeed, after the old payment the majorant on a survivor has value \(\max(R_D,0)/D\). Subtracting \(P/D\) and adding \(E_D/D\) leaves it nonnegative. For a surviving prime the value remains one. This pays for all overlaps of triples on a single integer. No marginal bound for one triple is being multiplied by a count of all triples.

Use the product localization estimate of v9. The removal of inputs below \(X/\log^6 X\) and of repeated surviving primes is harmless for each fixed array, since there are at most eight labels. The gain requires at least three labels in the small intervals. Three small labels alone cannot meet the limiting section. Hence every charged product has \(4\le r\le8\) and contains a fixed labelled prime of exponent in \([.120,.140]\). This supplies a proper convolution variable for the uniform upper placement of v8 Part IV. At a level tending to .600 from below and cutoff .300 the upper sieve cost tends to \(2/.600=10/3\). The same price applies to every charged length. In particular no improvement from competing subproduct choices is assumed. Localization gives zero limiting contribution to profiles meeting the limiting section only at an extreme vertex.

## Exact rational upper sum

For each small position use its unit interval in thousandths. For every remaining position keep its original v9 interval starting at or above 140. For a sorted tuple of these labels let \(\ell_i\) and \(b_i\) be the lower endpoints and widths in thousandths. Write \(h=1000-\sum_i\ell_i\) and let \(M\) be the product of the factorials of multiplicities of identical labels. For \(0<h<\sum_i b_i\) set
\[
 V(h)=\sum_{A\subseteq\{1,\ldots,r\}}(-1)^{|A|}
                 \left(h-\sum_{i\in A} b_i\right)_+^{r-1}.
\]
Otherwise take \(V(h)=0\). By simplex inclusion and exclusion, \(V(h)/(r-1)!\) is the labelled slice volume in thousandths projected onto the first \(r-1\) coordinates. Integrating the full labelled slice before division by \(M\) handles ties, since the payment is invariant under all permutations inside a repeated label. Bound each reciprocal by its value at the left endpoint. The contribution to an upper mass at length \(r\) is then
\[
 \frac{1000\,E_D\,V(h)}{D(r-1)!\,M\prod_i\ell_i}.
\]
The factor 1000 comes from the \(r\) reciprocal factors and \(r-1\) integration variables. If \(U_r\) is the sum at length \(r\), the cost in units of \(10^{-18}\) is
\[
 \left\lceil \frac{10^{19}}3\sum_{r=4}^8 U_r\right\rceil .
\]
All arithmetic in this formula is exact. The endpoint replacement is an upper bound on the density, and only the last cost is rounded.

## Grouping and independent enumeration

The Python implementation first keeps the small labels in the four old bins of width five. It enumerates 52,236 coarse profiles whose closures meet the section. On each such profile the threshold \(q=\max(R_D,0)\) is fixed. For each coarse triple take the maximum fine coefficient in it. Summing those maxima over small positions bounds \(P\) above, so a profile can be discarded when that sum is at most \(q\). The small-coordinate sum must also permit a positive slice volume.

For each remaining coarse group of \(m\) small labels, enumerate sorted refinements only once across all exterior completions. Group them by the sum of the small fine indices. In each group sort by \(P\), with weights \(a\) equal to the reciprocals of the small endpoint products and small multiplicity factorials. A binary search and two prefix sums evaluate
\[
 \sum_{P>q} aP-q\sum_{P>q}a .
\]
The remaining factors and the slice volume depend only on the exterior labels and the fixed index sum. Integer common denominators can be used for each group, since the multiplicity product divides \(m!\) and each endpoint divides the least common multiple of the possible endpoints. The same construction applies to the exterior factors. For each \(m\) there are at most \(\binom{19+m}{m}\) small tuples before pruning, and at most \(4m+1\) different offset sums within a fixed coarse group. With \(F\) retained small tuples and \(B\) coarse profiles the sorting and threshold queries take \(O(F\log(F+1)+B(4m+1)\log(F+1))\) comparisons at fixed \(m\), in addition to the bounded-degree sums and cached volume calculation.

The independent C++ program traverses sorted fine labels directly, keeping at least three small positions. The lower sum of the prefix plus the number of outstanding labels times the next lower endpoint must be strictly below 1000. The last upper endpoint must bring the upper sum strictly above 1000. These tests give 3,918,989 positive-volume sections across the five lengths, including only 36,269 with eight small labels. On each it uses the original position-wise payment. It computes the same integer volume by starting from the Eulerian numbers of the unit-cube sections, then convolving with \(1+z+\cdots+z^{b_i-1}\) for each wider interval. This partitions the coordinate intervals into unit cells. The volume calculation uses signed 64-bit arithmetic. For all intermediate smaller widths the volume numerator is at most \((1000-120r)^{r-1}<10^{15}\), and each sliding-sum update combines at most three such terms. Products, coefficient sums and the final rational arithmetic use GMP integers.

## Controls and reproduction

Expanding the v9 coefficients to twenty bins and retaining the old reciprocal endpoints reproduces both old rational masses exactly and gives the original payment 3917366231. Retaining the same coefficients and using fine endpoints instead gives 3593115724. The latter is a control on the change in quadrature only. These controls use the original density. Add --ratio to verify.py for the improved density in Part II.

Run from this directory with Python 3.10 or later. The independent check uses GCC with C++17 and GMP. Replace COEFFICIENTS by the path to the desired four-column file. The optional --v9 PATH selects a v9 source tree. The first command uses only the Python standard library. The second also exercises zero, sparse, mixed and large constant arrays, including payments at every possible length.

~~~sh
python3 -B verify.py COEFFICIENTS --control
python3 -B cross.py COEFFICIENTS --tests
~~~

For direct use, compile direct.cpp with -O3 -std=c++17 -lgmpxx -lgmp and pass the v9 weights file followed by the coefficient file. The optional final argument coarse changes only the reciprocal endpoints of the small labels.

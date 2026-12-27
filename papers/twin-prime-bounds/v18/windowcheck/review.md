# Independent interval calculation of the switched first extraction

The serial calculation in interval.cpp reproduces the prices of window.cpp and add.inc via ordered lists of intervals. It uses the same input weights and mathematical choices. It rederives the coverage rule without a packed bit array, integrates the delay equations by prefix sums, and compares selected sections with a third, direct test. The baseline arm search adapts the ordering argument of v16/brief_cross/merged.cpp.

## Conditions and strict margins

Use thousandth units and \(J\in\{599,604,609,614,619\}\), with
\(L=2J-1000,\ U=\lfloor(2000-2J)/3\rfloor,\ S=1000-J,\ w=U-L\).
A slot \(p\) represents the closed interval \([p,p+1]\). In the first term the prescribed exponent is \(t\in[i,i+1]\) with \(40\le i\le208\). Restrict the arithmetic lower estimate to \(3t<J\), which includes the first lower square test. On the other part of the bin use zero. This agrees with the model extension since \(f\) vanishes through 2.

For an available labelled sum \(l\le n\le h\le S\) the integer slots
\[
 h-w\le p\le l-2,\qquad S-l-w\le p\le S-h-1
\]
are sufficient for the first and third capacities respectively, using each interval as a separate alternative. For every real \(P\in[p,p+1]\) they give \(1\le n-P\le w\) or \(0\le S-n-P\le w\). The middle slots \(L\le p\le U-1\) give a residual between zero and the width for the exact middle endpoint as well. In the short slots \(0\le p\le w-1\) the whole entry is at most \(w\). Testing all four endpoint pairs suffices by affinity.

For explicit strict margins replace \(J\) by \(J-e\), \(0<e<1\), narrow the middle range by \(e/4\) at each end from its new unfloored endpoints, and take first capacity \(n-e/16\). The three independent capacities change relative to \((n,(2000-2J)/3,S-n)\) by
\[
 (-e/16,\ 5e/12,\ 13e/16).
\]
Their width increases by \(13e/6\). The reserved unit protects the first group, the third capacity remains positive even for \(h=S\), and no valid residual exceeds the enlarged width. Conversion to capacities of total \(J-e\) gives distribution margins at least \(e/16,e/8,5e/8\) in thousandths. Choose the localization margin strictly smaller than half the smallest after conversion to unscaled units. Exhaust compact interiors of \(3t<J\) to retain the lower square condition before taking \(e\) to zero. The bounded integrand converges also at the inactive threshold.

An empty tail always fits because \(t\le209<U\) and there is a label with upper endpoint at most 251. If \(t\) lies in a short slot, the entire tail is short. If \(t\) fills a group within the width, the other two residuals suffice by the square tests. For a nonempty tail let \(s\le t\) be its first exponent. A short \(s\) leaves the prescribed entry in the middle group and all tail entries within the width. If \(s\) uses an outer group, put \(t\) in the middle group. If \(s\) uses the middle interval then \(L\le s\le t<U\), so \(t\) can instead be used there at once. A qualifying sum \(t+s\) places both in the same group or both within the short range. Thus each successful test covers all continuations by the independent-capacity lemma.

The designation can change with \(s\). The justification is the extension in adaptive.md. More explicitly, fix the split parameter and tail length \(\ell\). After freezing the residual level and cutoff in the original free-coordinate boxes, intersect the ordered tail support with boxes of side \(\delta/(100(1+\ell))\). Choose a representative tail, a designated subset of labels and a modulus assignment once on each resulting nonempty box. In each distribution exponent the additional loss is bounded by \(7\ell\delta/(100(1+\ell))\). The free-coordinate mesh and eventual shell changes can be made small enough to retain the transfer margins. Each new cut is on the large modulus coordinates alone. Applying the signed estimate on these finitely many boxes and reuniting the model integrals preserves the proof without inserting a selector into any of the five sequences. This reasoning requires no choice depending on the congruence outcome.

## Independent coverage calculation

Sort the distinct subset intervals by \(l\), then \(h\). Their widths are 1 or 2, so \(h\) is nondecreasing. The first-group intervals follow that order and the third-group intervals follow the reverse order. Merge both lists with the middle interval and the initial short range. Record their complement as closed integer gaps. Only nonnegative indices through \(2\lfloor(J-1)/3\rfloor+1\) matter for a decision at this level.

For an unmarked \(i\), failure means some unmarked index \(q\le i\) has \(i+q\) or \(i+q+1\) unmarked. If \([a,b]\) is its gap and \([c,d]\) the gap of a missing sum index, such an integer exists exactly when
\[
 \max(a,c-1-i)\le\min(b,i,d-i),
\]
equivalently
\[
 \max(a,c-1-b,\lfloor c/2\rfloor)\le i\le d-a .
\]
The algorithm uses these ranges to omit an initial segment of rejected indices. For each remaining index in a gap it scans sorted gaps in pairs. A missing sum occurs precisely when some gap meets \([i+a,i+\min(b,i)+1]\) for a gap starting at \(a\le i\). The sum pointer moves only forward because successive left endpoints increase. Every marked index is accepted automatically. Levels are processed from 599 up to 619.

For comparison, add.inc first computes a missing-bit mask and a second mask for the complement of the conjunction of two consecutive bits. Shifting the latter by \(i\) puts the conjunction at \(i+q,i+q+1\) opposite the gap bit at \(q\). The last block includes \(q=i\), each nonzero shift reads at most the next word, and the highest relevant bit is 417. The zero-shift case avoids shifting by the word size. Since all interval endpoints are integral, marking adjacent slots certifies the whole two-unit sum interval, even if the label choice changes at their common endpoint.

## Independent endpoint prices and arithmetic

Each nonempty proper subset for four or five labels is a singleton, a pair or the complement of one. For a subset of size \(m\) with lower-index sum \(v\) on the section \(\sum x_i=j\), the exact range is
\[
 [v+\max(0,m+j-r),\ v+\min(m,j)].
\]
Complementation replaces \([l,h]\) by \([1000-h,1000-l]\). We evaluate all these ranges, including large upper endpoints, before applying the capacity test. The original extraction maximizes the minimum of \(4000+6(l+i)\) and \(9990-10(h+i)\) in units of \(1/10000\) along with its prescribed and direct options. The first arm binds for \(l+i\le373\), the second for \(l+i\ge374\), for either width. A descending sweep in \(i\) therefore needs only the neighbors of the moving split. The direct level 6000 is a fallback and enters the extraction only when exceeded.

For the delay table, let \(A,B\) be the scaled upper and lower ordinates and \(M=200000,\ Q=10^{12}\). Instead of accumulating doubly weighted adjacent terms, the program keeps unweighted prefix sums. At index \(i\), with \(d=i-M\), the lower numerator for \(i\ge2M\) is
\[
 2\sum_{k=M}^{d-1} A_k+A_d-A_M.
\]
The upper numerator for \(i\ge3M\) is \(4QM+2\sum_{k=2M}^{d-1} B_k+B_d-B_{2M}\). Divide by \(2i\) and round down. Endpoints use opposite index roundings and the error allowance of 25 in table units. Beyond 12 use the lower value at 12 from below and the upper value at 12 from above. The two table values at 12 both equal 561459483566 before applying the allowance.

A constant level \(H\) contributes the nonnegative part of the lower left endpoint minus the upper right endpoint of \(F(H/t)/t\). The identity follows by differentiating and continues through \(3t=H\). The maximum of the complete original extraction, the new extraction and the direct credit is taken separately on each labelled section. No two alternatives are added. The program computes the final multiplier from \(r^r\), the section volume numerator, the full deficit, the coordinate factors and the factorials of equal-index runs.

The table sums, all section products and cumulative price sums use signed 128-bit integers. Even the bound \(2\cdot12M\cdot2Q+4QM\) for a delay numerator is below \(2^{64}\). All scaled prices are below \(4\cdot10^{12}\), and the corresponding product numerator is bounded by \(4\cdot10^5\cdot11\cdot3125\cdot10^9\cdot4\cdot10^{12}<10^{32}\). The denominator is at least \(10^5\cdot6\cdot480^4\), so summing fewer than \(10^7\) sections is safe before a checked conversion to signed 64 bits. The endpoint products \(1000(2Q+25)\), the direct-price numerator \(20000Q\) and all intermediate bills fit signed 64 bits. A list has at most 30 distinct subset ranges, hence at most 62 complement gaps after merging both outer lists and the middle interval.

## Reproduction and scope

From this directory run Python 3.10 or newer with assertions enabled. The default paths assume a sibling window directory and the original v14 weight file two levels above. Override these with \(\texttt{--expected}\) and \(\texttt{--weights}\) as needed.

~~~sh
python3 -B replay.py
python3 -B replay.py --pilot
python3 -B replay.py --full
python3 -B replay.py --sanitize
~~~

The production program uses one CPU thread. The 34 pilot rows agree with the corresponding original outputs. The full run matches all **710** original rows byte for byte. During that run, a direct enumeration of slots and sum pairs checked 9,439 entire section decisions, including 7,711,663 first-index and level combinations. The improved extraction exceeds both old alternatives before the section floor on 3,557,511 sections.

| Labels | Sections | Positive credit before flooring | Original extraction | Direct | Selected |
|---:|---:|---:|---:|---:|---:|
| 4 | 1,567,829 | 1,540,826 | 2,328,551,153,869,427 | 1,682,718,093,383,814 | 2,586,833,934,729,681 |
| 5 | 7,083,081 | 7,083,081 | 134,762,303,898,532 | 125,568,465,008,375 | 137,072,003,416,035 |

The selected total is **2723905938145716** units of \(10^{-18}\). It replaces the old single-extraction credit of **2463565713407567** on the corresponding alternative proof only. The difference is **260340224738149** units. The verification establishes consistency of the discrete prices with the stated assumptions. It does not independently establish the external analytic estimate or validate any unexamined part of a combined result.

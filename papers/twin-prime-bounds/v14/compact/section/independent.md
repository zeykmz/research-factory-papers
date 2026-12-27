# Independent evaluation of the third integral

The two programs use the same mathematical bounds on a mesh of denominator \(R\). They differ in the enumeration of affine pieces, ordinate summation, grid traversal, orientation of face tests and integer evaluation. They share the analytic assumptions behind the integral.

## A complete arrangement of the lines

In sections.cpp put \(N=2R\), and write \(w=Nv\). On each horizontal rectangle the exact coordinates for choosing a candidate are the midpoints in the first two positions, or both upper endpoints for a tied rectangle. The tests for availability of the last two candidates always use both upper endpoints. Store the possible arms of \(8N(H_0-t-u)=a+bw\) separately. Every slope lies in \(\{-12,-3,0,4\}\). The crossing of a rising and falling arm of \(T\) is at \(N/4\) minus its fixed selected sum. For the special minimum the switch is at \((16Nu-3N)/3\). Intersect each interval with the support, its eligibility condition and \(w<a/(24-b)\). The last inequality is the activity condition.

There are two single arms and four pairs of arms. Sort all endpoints and all pairwise intersections lying in both open intervals. The 72 slots suffice for at most \(20+45\) coordinates. Adjacent distinct coordinates enclose an open interval on which the order is constant. At the midpoint choose the largest active value, continuing the previous winner through ties whenever possible. Merge consecutive intervals with the same winner. When a new winner is needed, equal formulas can use the first in the given order. No particular tie rule affects the validity of the lower estimate.

In face.cpp the sweep starts at the left endpoint of a winning arm, ordered by value and then by right slope. It advances to the earliest strict overtake or the end of the arm. The second program uses twice the scale for the positions. In both programs the scale is divisible by the slope differences, the denominators of the eligibility and activity cuts, and the denominators of the switches. The two resulting integer totals agree for every leading weight block.

## Independent arithmetic checks

The second program constructs the two tables by a running sum of doubled interior terms. For interpolation with residual \(r/d\) in an ordinate interval it uses the identity
\[
 \left\lfloor\frac{(d-r)y_0+ry_1}{d}\right\rfloor
 =y_0-\left\lceil\frac{(y_0-y_1)r}{d}\right\rceil .
\]
The right side allows signed differences. The two eligibility tests use either the integer endpoint of the admissible interval or a direct comparison of levels. The second program accumulates in 128 bits, including the row sums.

For \(R\le60000\) the larger position scale is 30240. The Jensen adjustment uses at most an additional factor 1024. In an active evaluation the scaled affine numerator is at most \(5N\cdot30240\cdot1024\), so multiplication by 200000 stays below \(3.72\cdot10^{18}\). A denominator \(8w\) in the same units is below \(3.6\cdot10^{12}\). Multiplication of an ordinate, the numerator and \(1024N\) in a primitive uses fewer than 114 bits. Since the argument exceeds 3 on each evaluated open interval, the physical intercept in \(a'/v+b'\) is greater than \((3-b')v\ge .0025\) at its left endpoint. Hence the endpoint primitive divided by the ordinate scale is at most \(2/v+2|b'|/.0025+1<3300\), using the ordinate bound and the small rounding allowances. The same bound covers a right endpoint extended constantly after activity stops. Even 65 intervals with four corners and two arms apiece give less than \(1.72\cdot10^{18}\) scaled units in total before averaging. The final fee products use signed 128 bits. Bounding the gap by the two upper reference pieces and the bin factor by \((2R+1)^2\), the numerator is below \(10^{33}\). The first program adds nonnegative fees. Its 64-bit row and overall sums are bounded by the total recomputed in wider arithmetic.

## Reproduction

Run check.py in this directory to inspect the three sets of rows, the support and the counts of ordered pairs. It includes 32 tests of primitives in the elementary range through argument 4, four tests at the moving faces and a small run with undefined behavior checks. From the compact directory, replay.py --full also compares both generators with the complete large tables. The tests of the elementary range use direct rational bounds on a logarithmic series. The proof for higher arguments uses the delayed equations.

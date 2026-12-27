# Independent check of the switched terminal subtraction

The two computations in independent.cpp use a common section traversal. They are alternatives on the same sections. Both retain the prescribed-factor estimates for \(t<1/5\) and compare only the subtraction beginning at \(1/5\). The input is the unmodified v9 weight file. This check takes the signed distribution, split sieve and old product-side estimates as hypotheses.

## Profiles and old alternatives

On each section with \(r=4,5\) and \(j=1,\ldots,r-1\), enumerate the nondecreasing indices of sum \(1000-j\) directly. After the first two or three loops the sum of the two remaining labels is known. Each penultimate label between its predecessor and half this sum supplies exactly one last label. The code has no recursive index or assumption about the deficit of an unfinished tuple. The partial deficit after two labels is \(\min(0,W_1+W_2-10^5)\). The remaining singleton and pair terms give the full deficit at every tuple. Reject nonpositive values.

A subproduct of at least four labels has exponent at least .480 and cannot yield an old direct level above .600. Enumerating the singletons, pairs and triples suffices. Use \(D\) in units of \(1/60000\). Retain only those with
\[
 3231367129212D<2\cdot10^{12}\cdot60000,
\]
equivalently \(D\le37135\). The direct credit then cannot be positive. The old chord rule also requires two nonnegative rounded endpoint credits. Their smaller unrounded level is precisely the guaranteed level for this subproduct, at most \(D\). Thus a positive chord is impossible here. Keeping this strict gate permits a further terminal saving on the v13 regional alternative. On the omitted profiles charge zero improvement.

For a pair range \([l,h]\) the width is one or two. The full option permits these pairs together with all eligible singletons as child choices. In computing the child prices one may discard \(l\ge360\), since \(h+q+1\ge397\) already gives a level below .605. The extra common choice using \(t+u\) in the second group has guaranteed level \(\min(36000+30q,41160-90q)\) in these units. If it reaches .605, its two remaining groups can be based on a smallest label \(n\le1/4\). Indeed \(t+u\le(2-2K)/3\), so \(K-t-u\ge(5K-2)/3>1/4\). The two tests are then \(2K-(t+u)\le1\) and \(2K+3(t+u)\le2\). For a pair or singleton designating \(u\) alone in the third group, the middle capacity is at least \(2K-1\ge.210>5/24\).

## Bin bounds and their units

Use \(u_0=q/1000,\ u_1=(q+1)/1000\) and \(a_s=(12000+10s)/60000,\ b_s=a_s+1/6000\). Write the levels \(J,K\) here in real units. For \(q\ge107\) the largest upper argument is at most \((.625-.200-.107)/.107<3\). On the included region both arguments are at least one. Thus the exact difference before the reciprocal \(u\) measure is
\[
 2/(J-t-u)-2/(K-t-u).
\]
For \(K>J\) it is increasing in \(t+u\). Use its value at \(t=.2,u=u_0\) and multiply by \(1/(q+1)\). The old term is rounded down and the new expense up.

For \(35\le q<107\) let \(x=(J-t-u)/u\), \(x_0=(J-.2-u_0)/u_0\) and \(d_0=(K-J)/u_0\). When \(K>J\) the convexity and decrease of \(F\) imply
\[
 F(x)-F(x+d_0u_0/u)\ge
 \frac{u_0}{u_1}\big(F(x_0)-F(x_0+d_0)\big).
\]
Indeed \(x\le x_0\), decreasing the start increases the drop at fixed step, and the drop as a function of step is concave through zero. Integrating the lower bound with \(du/u^2\) introduces \((1/u_0-1/u_1)u_0/u_1=1000/(q+1)^2\). Evaluating the two endpoint ordinates at scale \(10^{12}\), subtracting or adding the respective 25-unit errors, and multiplying each by \(10/(q+1)^2\) thus gives prices at scale \(10^{10}\). The left argument goes up to the mesh and the right argument goes down. Their range lies in \([1,12]\). The delayed trapezoids here sum the two endpoints and twice each interior node. The bound of 25 units follows from the same scaled quadrature error \(10^{12}/(4\cdot200000^2)=6.25\) as in v14.

Individual scaled prices near \(q=35\) can exceed signed 32-bit range. The program first subtracts the same integer from both rounded prices, the lower price at level \(5/8\) in that bin. The subtraction takes place in signed 64 bits. Every resulting integer in the finite price tables is checked to be nonnegative and below 1500000000 before conversion. A missing placement uses the latter number as a sentinel. Only positive differences enter the bin sum. If \(K\le J\), monotonicity and directed rounding give no gain.

Each interval \(s\) has either \(J\ge3b_s\) or \(J<3b_s\). The former intervals come first since each candidate increases by at most 6 level units per interval, whereas \(3b_s\) increases by 30. The extra bins \(195,\ldots,199\) are used only on that initial segment. Elsewhere any missing comparison above \(m=\min(t,(J-t)/2)\) is charged the full upward penalty, and intervals without a qualifying label for that penalty are skipped. The lower sum for \(q\le194\) is safe since \(u_1\le.195<(.600-5/24)/2\). The last positive part is taken before integrating over \(t\). The lower reciprocal length \((b_s-a_s)/b_s\), together with the change from \(10^{10}\) to \(10^{12}\), gives the factor \(100/(1201+s)\).

Finally let \(P\) be the summed downward integers at scale \(10^{12}\), \(\Delta\) the positive deficit at scale \(10^5\), and \(V_j\) the Eulerian numerator. The section volume contributes \(V_j/(r-1)!\) and the exponent scale contributes \(1000\). The final payment in \(10^{-18}\) units is
\[
 \left\lfloor
 \frac{10^9\Delta V_jr^rP}{10^5(r-1)!\prod_i(rk_i+j)\prod_a m_a!}
 \right\rfloor .
\]
The active payment uses its own downward division. It is contained in the total.

## Bounds and tests

Since \(\sum_{i<j}(W_i+W_j-10^5)_+\) dominates both zero and \((r-1)\sum_iW_i-\binom r2 10^5\), the deficit is at most \((r-2)50000\). The checked price bound and the 165 bins give \(P\le1030391340500\). The largest numerator bound has 103 bits and every denominator fits signed 128 bits. Even using all positive profiles and these loose bounds, the sum of both lengths is below \(5350710611582871748<2^{63}\). The largest upward penalty numerator is bounded by \(120000\cdot10^{10}\cdot1500\). All running sums are nonnegative.

Run from this directory with Python 3.11 and GCC with signed 128-bit arithmetic.

~~~sh
python3 -B check.py
bash run.sh
bash run.sh --ubsan
~~~

The source uses one worker. Both builds treat warnings about array bounds as errors. Set WEIGHTS to the v9 weight file if the version directories have another layout. The checks compare the 710 rows of each calculation with the saved files and the alternate traversal when it is present.

| Method | Positive deficit sections | Sections with gain | Active part | Full gain |
|---|---:|---:|---:|---:|
| Pilot | 8650910 | 3587289 | 13152594813726 | 21337330668712 |
| Full | 8650910 | 3610334 | 14955093354690 | 25442486429212 |

The full gain replaces the pilot gain. Only the last column enters an estimate retaining the older regional credit on these sections.

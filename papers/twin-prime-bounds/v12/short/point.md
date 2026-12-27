# Two pointwise deductions

## Continuous terms

Let \(t_1>\cdots>t_D\), \(\sigma_j=\sum_{i\le j}t_i\) and \(G=(w(t_1)+w(t_2)-1)_+\). Write \(H_3\) for the available third level in the elementary calculation and \(H_j\), \(j=4,5\), for the maximum of the preceding level and the admissible new levels. Require \(t_1<.250,\ t_3<.120,\ t_D\ge .020,\ H_3>\sigma_3+2t_3\). For a new level select position \(j\) and a nonempty subset of the earlier positions. At four disallow the selections \(\{3,4\}\) and \(\{1,2,3,4\}\). With selected sum \(A\) and ordered complement \(b_i\), require
\[
 A+\sum_{l<i}b_l+2b_i<T(A),\qquad T(A)=\min((1+A)/2,1-3A/2).
\]
The new level is \(T(A)\). These are the prescribed-subset placements proved here.

With \(\phi=-F\) at depth four and \(\phi=f\) at five, the gain is
\[
 \int \left[\phi\left(\frac{H_D-\sigma_D}{t_D}\right)
       -\phi\left(\frac{H_{D-1}-\sigma_D}{t_D}\right)\right]
   \frac{G}{t_D}\prod_{i=1}^D\frac{dt_i}{t_i}.
\]
Indeed expand the active third lower count at its fixed level by the least-prime identity. Its fourth upper term admits the inherited level by third activity, so raising it to \(H_4\) yields the first difference. Expand that upper term at \(H_4\) and raise its fifth lower ordinate to the one at \(H_5\). The second difference therefore starts from \(H_4\), even where no numerical credit was taken for the first. An inactive fifth lower ordinate is zero. No fifth term is expanded. Both differences are nonnegative, so the two integration grids may be chosen independently.

## One lower value on each cell

Use indices \(k_i=\lfloor Nt_i\rfloor\), levels in units of \(1/(8N)\), and \(T_N(x)=\min(4(N+x),8N-12x)\). For any selection with lower sum \(x\) and cardinality \(c\), an upper level bound is \(\min(5N,4(N+x+c),8N-12x)\), and a lower bound is the smaller endpoint level. A conditional mask failing at the low corner is unavailable throughout. One passing at the high corner is available throughout. Indeed the level can increase by at most 4 per unit, while the square test increases by 8 per selected unit and is nondecreasing in all other coordinates. The same monotonicity applies to third activity, required at the high corner. Use all potentially eligible masks for the parent upper level \(H\) and only uniformly eligible ones for the new lower level \(V\).

Write \(z=k_D,\ K=D-1,\ s=\sum_{i<D}k_i\). For a terminal mask with earlier selected sum \(x\), cardinality \(c\) including the last position, and upper complementary square maximum \(m\), put \(y=x+z+c\). Its eligibility and a strict improvement over \(H\) follow from
\[
 4(N+x+z)>H,\quad 8N-12y>H,\quad y+2m<N,\quad 5y+2m<2N .
\]
Intersect these integer intervals in \(z\) and maximize the lower bound \(\min(4(N+x+z),8N-12y)\) over the successful masks. The extra eligibility test for an empty complement may discard credit.

Put \(a=(H-8s)/(8z)-1,\ E=H\). At depth five replace \(a\) by \(\max(2,a)\) and \(E\) by \(\max(H,8(s+K+3(z+1)))\). The initial argument, clipped at 2 for depth five, is at most \(a\). The argument increment is at least \(d=(V-E)_+/(8(z+1))\). At depth four the initial argument exceeds 1 by third activity. Hence the pointwise gain is at least \(\phi(a+d)-\phi(a)\), by monotonicity and concavity on the appropriate range.

Use the preceding elementary table with \(M=200000,\ Q=10^{12}\) and error 25 per entry. Round \(a\) up on this mesh, \(d\) down, truncate the terminal argument at 12, and discard cells starting at or above 12. Let \(J\) be the resulting scaled difference less 50, or zero if negative. The pair numerator is \(g=10^5G\), constant on these cells. Denote by \(p\) the product of the factorials of tied runs of indices. Reciprocal factors take their minima, so the contribution in units of \(10^{-18}\) is at least
\[
 \left\lfloor \frac{10NgJ}{p(z+1)^2\prod_{i<D}(k_i+1)}\right\rfloor .
\]
The tied runs only restrict the cell volume. The corner tests and every credited inequality hold throughout the ordered portion. Each numerator and denominator fits a signed 128-bit integer using \(N\le3200\), \(D\le5\), \(g\le10^5\), \(J\le 2Q\). The running total is checked against \(10^{18}\).

## Reproduction and two prices

Use a C++17 compiler with signed 128-bit integers and assertions enabled. Supply the v9 weight list unchanged on standard input. The two processes run serially, each on one thread.

~~~sh
g++ -std=c++17 -O3 point.cpp -o point
./point 4 2000 < weights.txt
./point 5 1200 < weights.txt
~~~

The output gives the depth, denominator, count of positive values of \(J\) before final division, and integer lower sum.

| Depth | Grid | Positive cells | Lower sum in units of \(10^{-18}\) |
|---:|---:|---:|---:|
| 4 | 2000 | 203282998 | 11214390842884579 |
| 5 | 1200 | 608703014 | 8465026788435369 |
| Both | | | 19679417631319948 |

Using \(B\le3049112845227181922\), \(C\le52447736819282454\) and the original v10 deficit charge \(94620286274017956\), all in the same units, gives
\[
 3101560582046464376+94620286274017956+1
 -19679417631319948=3176501450689162385 .
\]
Thus even the original price gives an upper coefficient of \(3.176501450689162385\). Replacing that single charge by \(93857359406041217\) from the improved mass estimate gives \(3.175738523821185646\). The two charge estimates are alternatives. The unit in each sum covers the inherited cutoff.

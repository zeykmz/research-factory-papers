# Integrating the third correction along the last coordinate

The upper bound obtained here is
\[
 C\le 0.049914180035651916.
\]
It replaces the complete third-level charge on \(h<v<a\), including the conditional choices of level. Relative to the earlier bound of \(0.049928730965881709-0.000010389754885433\) it saves \(0.000004161175344360\). Applying the former conditional saving or removing the strip above \(a\) a second time would count the same change twice. Any subsequent Buchstab improvements must apply to the original continuous integrand, independently of this numerical enclosure.

## Integral and shape

Put \(h=.001,\ a=.120,\ H=5/8\) and \(T(z)=\min((1+z)/2,1-3z/2)\). The first line of base/weights.txt is the denominator 100000. Start with height one and change the numerator at each breakpoint in thousandths to the second entry in its row. Write \(G(t,u)=(w(t)+w(u)-1)_+\).

For a level \(K\) define \(\Psi_K=f((K-t-u)/v-1)\). We bound
\[
 C=\int_{h<v<u<t<.250,\ v<a}
 G(t,u)(\Psi_H-\Psi_{H_0})\frac{dt\,du\,dv}{tu v^2}.
\]
Here \(H_0\) is the maximum of
\[
 T(t),\quad T(t+u),\quad T(t+u+v),\quad \min((5-3v)/8,1-2u),
\]
and the following eligible candidates. For \((p,r)=(t,u),(u,t)\), allow \(T(p+v)\) when \(T(p+v)>p+v+2r\), equivalently
\[
 v<E(p,r)=\min(1-p-4r,(2-5p-4r)/5).
\]
These choices and the domain are inputs from the analytic reduction. The numerical argument uses only their formulas. Each level is at most \(H\). For each candidate the inequality \(K>t+u+(1+s)v\), for fixed \(s\ge2\), persists on decreasing any coordinate, as do the eligibility tests. Thus \(\Psi_K\) is nonincreasing in each coordinate, using zero for an unavailable candidate. This also holds for the maximum. The difference of the two ordinates is nonnegative, even when the formulas are extended outside the ordering region.

The sieve functions have \(F(s)=2/s\) on \([1,3]\), \(f(s)=0\) through 2 and \((sF)'=f(s-1),\ (sf)'=F(s-1)\) thereafter on their respective branches. For \(D(s)=s(F(s)-f(s))\) the identity
\[
 (s-1)D(s)=\int_{s-1}^sD(z)\,dz
\]
holds above 2 by differentiation and the value at 2. It precludes a first zero. The delay equations then preclude a first reversal of the decreasing \(F\) and increasing \(f\) above 2. Indeed the delayed opposite ordinate would give a strictly signed derivative at such a point. Differentiating again gives \(sF''=f'(s-1)-2F'\) and \(sf''=F'(s-1)-2f'\) on the delayed branches. Hence \(F\) is convex from 1 and \(f\) is concave from 2. The latter assertion requires the lower limit 2.

## Exact integration in v

On an affine arm write \(J=K-t-u=\alpha+\beta v\), \(x=J/v\), where \(\beta\in\{0,1/2,-3/2,-3/8\}\). A positive contribution requires \(x>3\), hence \(\alpha>0\). If the arm starts inactive it contributes zero throughout. Otherwise put
\[
 P(v)=\frac{xF(x)}{\alpha},
 \qquad P'(v)=-\frac{f(x-1)}{v^2}.
\]
Continue the numerator by 2 for every \(x\le3\), including \(x<1\). This accounts for the zero part of the arm. The integral from \(l\) to \(y\) is \(P(l)-P(y)\). Enclose the endpoints in opposite directions and clip any negative lower estimate to zero.

## Pair cells and boundaries

Use a mesh denominator \(R\) divisible by 1000, with
\(R/1000\le j\le i<R/4\). Let \(t_0=i/R,\ u_0=j/R\) and \(t_1,u_1\) their upper cell endpoints. Weights are constant on each cell. Only positive \(G\) is needed and the executable checks \(t_1+4u_1\le1\) there.

For \(i=j\), extend \(v\) up to \(\min(a,u_1)\). Integrate the reference at \((t_0,u_0)\) and subtract the integral of the maximum at \((t_1,u_1)\). The ordered area with the reciprocal density is at most \(1/(2ij)\). These operations bound the cell above by monotonicity and nonnegativity.

For \(i>j\) first take the rectangle in \(t,u\) with \(h\le v\le B=\min(a,u_0)\). When \(u_0<a\) a further region has \(u_0\le v\le u\le u_1\). Bound its integral before multiplying by \(G\) by
\[
 \frac{R}{2ij^3}
 [\Psi_H(t_0,u_0,u_0)-\Psi_{H_0}(t_1,u_1,u_1)].
\]
The factor follows from the triangle of area \(1/(2R^2)\), the length \(1/R\) and the largest reciprocal densities. This accounts for the whole ordered boundary, including the first row where \(B=h\).

## Main rectangle

Take independent normalized densities proportional to \(1/t,1/u\) within the cell. Their unnormalized mass is \(L_iL_j\), where
\[
 L_i=\log(1+1/i)\le B_i=\frac{2i+1}{2i(i+1)}
\]
by the chord of the reciprocal. Apply \(B_iB_j\) only after the subtraction, to the nonnegative upper bound for the net mean.

For \(v\le(H-t_1-u_1)/3\) the entire reference argument lies in the concave range. Jensen's inequality permits evaluation at the two means. Each mean is at least \(1/(RB_i)\) or \(1/(RB_j)\), so these harmonic means give an upper estimate. Above that cut take the reference at \((t_0,u_0)\). Both estimates use the primitive. With \(n=2R\) and \(A=5n-16(i+j)\), the harmonic residual multiplied by \(8n\) is
\[
 A-16+\frac8{2i+1}+\frac8{2j+1}.
\]
Round it upward to a multiple of \(1/1024\). The concavity cut uses the exact upper corner.

To lower-bound the subtracted mean, choose one candidate at each \(v\) using the cell midpoint. Restrict conditional candidates to \(v<E(p_1,r_1)\), so the choice is available throughout the rectangle. Use the largest midpoint level and ignore inactive intervals. For each chosen candidate retain only the part where both affine arms satisfy \(K-t_1-u_1\ge3v\) at the upper corner. This gives a baseline function \(b(t,u,v)\), equal to the chosen ordinate on the retained part and zero elsewhere. It is pointwise at most \(\Psi_{H_0}\).

At fixed retained \(v\) the same candidate is used throughout the cell. Its argument is a minimum of affine functions, everywhere at least 2. Its ordinate is consequently separately concave and nonincreasing. Under reciprocal densities its mean is at least its uniform mean by the nonnegative covariance of two decreasing functions in one variable, applied successively. Two chords give the average of the four corner ordinates as a lower bound for the uniform mean. Integrate each corner on the retained interval, splitting at that corner's own change of arm. Only the chosen candidate is evaluated in the corners. A chord inequality for a maximum of concave functions would require further justification.

## Recovering part of the moving faces

Fix one of the conditional candidates and let
\[
 l=\max(h,E(p_1,r_1)),\qquad y=\min(B,E(p_0,r_0)).
\]
Skip empty intervals. On \((l,y)\) the baseline above never uses this candidate. An upper bound for \(b\) there is the maximum ordinate at \((t_0,u_0,l)\) with the four unconditional choices and the other conditional choice only if \(E(r_1,p_1)>l\). These include every choice that can enter the baseline on the interval. A lower bound for the new candidate wherever eligible is its formula at \((t_1,u_1,y)\), evaluating that formula even if eligibility fails at this endpoint. Let \(\delta\) be the positive part of this lower bound minus the upper bound for \(b\).

For fixed \(t,u\), put \(m=\min(y,E(p,r))\). On \(l<v<m\) we can add \(\delta\) to the baseline. If \(m>l\), the gain in the integral is at least
\[
 \delta\frac{m-l}{lm}\ge\delta\frac{m-l}{ly}.
\]
This comparison uses the integrated reciprocal square. The function \(m\) is concave and nonincreasing in each variable, so its normalized mean is at least its four-corner average \(\bar m\). Taking the positive part after averaging gives the extra lower bound
\[
 \delta\frac{(\bar m-l)_+}{ly}.
\]
Both faces can move on overlapping intervals. Take the larger of their two credits. The pointwise baseline remains the same for both comparisons.

## Sweep, table and rounding

In face.cpp the vertical coordinate is \(w=nWv\), with \(W=15120\). A line has \(8nJ=A'+bw/W\), \(b\in\{0,4,-12,-3\}\). Its active range ends at \(A'W/(24-b)\). The cap changes at \(p+v=1/4\), and the special minimum at \(3v=16u-3\). All endpoints, eligibility cuts and line crossings are integral in this coordinate because \(W\) is divisible by the required denominators, including 5, 20, 24, 27, 36 and every nonzero slope difference. For the rounded harmonic reference both \(w\) and the intercept are further scaled by 1024. The moving-face estimate uses denominator \(5R\) separately.

The sweep retains the better of the two constant midpoint candidates, and at most eight other arms. Starting at each left endpoint choose the largest current value, breaking ties toward the greater slope. Stop at the chosen arm's end or the first point where a competitor takes over, including a later start. This is sufficient since each comparison is affine. For a gap the program checks that no later active arm exists. The diagonal case uses the same sweep at the upper corner with its own eligibility tests.

Set \(M=200000, Q=10^{12}\). The table uses delayed trapezoid sums for \(sF,sf\) at step \(1/M\), followed by division by \(s\) and flooring in units of \(1/Q\). The integrated functions have slope variation at most 2 by the shape properties, since their initial slopes are \(-2,1\). On one panel the trapezoid error is at most the slope variation times \(1/(8M^2)\) by the integral remainder. The scaled error over an entire integration interval is at most \(Q/(4M^2)=6.25\). A node error of 25 units follows by induction from
\[
 s+6.25+25(s-2)\le25s\quad(2\le s\le12).
\]
The first term covers flooring and elementary initial values cost at most one unit.

For \(3<x<12\) interpolate the stored \(F\) linearly, floor, then add 26 for an upper bound or subtract 50 for a lower bound. Convexity gives the upper direction and the lower error due to interpolation is at most \(6Q/(8M^2)=18.75\) by the second derivative bound from the delay equations. For \(x\ge12\) use \(F(12)+25/Q\) above and \(f(12)-25/Q\) below, using stored ordinates. Direct queries of \(f\) on the boundary strips and faces round the argument by monotonicity, apply the 25-unit allowance, and use the same bounds beyond 12. Through 2 they return zero.

Primitive endpoint values are directed in units of \(1/Q\). Round the sum of four lower integrals divided by four down. Round the extra face credit down and the ordered boundary charge up. Finally multiply the separate nonnegative upper bounds by the appropriate masses and \(G\), rounding each upward in units of \(10^{-18}\). The conversion factor is 10 when the numerator of \(G\) uses denominator 100000. Every net cell charge is checked for nonnegativity.

The program uses signed 64-bit coordinates and signed 128-bit products. For \(n\le120000\) the largest scaled reference numerator for a table index is at most \(5nW\cdot1024 M<7.75\cdot10^{18}\). Other arms need at most \(9nWM\). For an active primitive \(x/(x-\beta)\le1.2\), hence its scaled value is below \(2.41\cdot10^{15}\) since \(v\ge h\). The constant continuation uses \(\alpha\ge(3-\beta)h\). Nine arms give at most 18 endpoints and 36 pair crossings, hence at most 56 intervals with at most eight corner integrals apiece. Their sum fits signed 64 bits. The largest primitive numerator is bounded by \((2Q+26)(5nW\cdot1024)n\cdot1024<5\cdot10^{34}\). The main weighted numerator is below \(5\cdot10^{15}\cdot10^6\cdot125001^2<10^{32}\). Initial table sums are below \(10^{21}\). Quotients and running totals have additional range checks.

## Reproduction

Run the following commands in this directory with Python assertions enabled and a C++17 compiler supporting signed 128-bit integers.

~~~sh
python3 -B check.py --full
g++ -std=c++17 -O3 face.cpp -o face
./face 60000 < ../base/weights.txt | cmp - f60000.txt
~~~

The Python check verifies the weight digest and support, all ledger sums, 32 primitive tests on the elementary branch, and four examples at moving faces. The primitive tests use the power series for \(\log((1+z)/(1-z))\) with a rational remainder. They include inactive arms and arms crossing the endpoint 3. The small mesh and these probes run with the undefined-behavior sanitizer. Omit `--full` to skip recalculating the two larger ledgers. Use `--ledger` to check just the stored data, and `--weights PATH` to specify a shared weight file.

Rows contain the two lower bin indices in units of \(1/200\) and the weighted integer charge. Each ledger has 1201 positive rows. The final line gives the mesh denominator, positive-weight cells, cells charged, sweep intervals and total units.

| Mesh | Positive-weight cells | Cells charged | Intervals | Upper units |
|---:|---:|---:|---:|---:|
| 1000 | 29385 | 29385 | 87933 | 50514628463633826 |
| 20000 | 11717140 | 11717140 | 35463825 | 49915822729226402 |
| 60000 | 105442620 | 105442620 | 319278305 | 49914180035651916 |

Each mesh gives a separate finite bound. No rate of convergence is assumed.

## Both thresholds can move on the same interval

At \(R=60000\), the test in overlap.py examines 105430980 off-diagonal positive-weight cells. Both conditional candidates give positive credits on 170783 cells, with overlapping open bands in 2475 cases. For example, take \(i=11250,\ j=11234\). In units of \(1/300000\) the bands are \((18805,18814)\) and \((18805,18830)\). The separately guaranteed credits in units of \(10^{-12}\) are 350471110 and 976036583. The computation takes 976036583. The two lower bounds alone would not justify their sum.

The independent sweep also finds 11759 bands with a negative corner term in the signed average. Replacing such corner terms by zero before averaging need not preserve the lower bound from concavity. The code retains the signed terms and takes the positive part only at the end.

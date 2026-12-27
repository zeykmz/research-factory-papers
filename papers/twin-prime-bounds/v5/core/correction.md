# A residual certificate for the linear sieve tables

For \(1\le s\le12\), use the normalization in the baseline calculation. Set \(M=200000,\ Q=10^{13}\). The two arrays store integer approximations to \(QF(j/M)\) and \(Qf(j/M)\) for \(M\le j\le12M\). We prove absolute errors less than 4 and 11 in these units, respectively. The check uses integer arithmetic and covers all 4,400,002 entries.

## Independent differential equation enclosure

Let \(D=8,\ S=10^{30}\). Use panels \(s=(m+x)/D\), \(D\le m<12D,\ 0\le x\le1\). For either scaled solution \(Y=SF\) or \(Sf\) the equation takes the form
\[
 \frac d{dx}\big((m+x)Y(x)\big)=Z(x).
\]
Here \(Z\) is the other scaled solution on panel \(m-D\) if that panel is available and zero otherwise. In the initial range of \(F\), any available delayed \(f\) is zero. The initial values at \(s=1\) are \(2S\) and 0. The equations hold in each open panel and integrate to the endpoints.

Construct a polynomial \(P=\sum_{j=0}^{24}p_j x^j\) with integer coefficients. Its constant is the preceding polynomial's value at 1, or the initial value. Let \(R=\sum r_j x^j\) approximate \(Z\) by the delayed polynomial with known error \(E_d\), using zero polynomial and zero error if absent. The choice
\[
 p_{j+1}=\left\lfloor\frac{r_j-(j+1)p_j}{m(j+1)}\right\rfloor
 \quad(0\le j<24)
\]
keeps the residual small. The proof uses the recomputed residual, including the highest degree. Set \(p_{25}=0\) and
\[
 A=\sum_{j=0}^{24}|(j+1)(p_j+mp_{j+1})-r_j|.
\]
This bounds \(|((m+x)P)'-R|\) on the entire panel. If the error at the left endpoint is at most \(E_l\), integrate the difference equation to obtain
\[
 |Y(x)-P(x)|\le\frac{mE_l+x(A+E_d)}{m+x}
 \le E_l+\left\lceil\frac{A+E_d}m\right\rceil .
\]
Use the last integer as the panel bound and as \(E_l\) on the next panel. Induction starts with zero error. The largest bound on any panel is \(3417154601/S\) after undoing the scale.

At every local grid argument \(x=j/(M/D)\), evaluate \(P\) by Horner's rule, flooring at each multiplication by \(x\). The resulting integer \(p\) satisfies \(p\le P(x)\le p+24\), including for negative intermediate integers. With panel bound \(E\), the exact scaled ordinate lies in \([p-E,p+E+24]\). Subtract the integer table entry times \(S/Q\) from both endpoints. Exhaustive comparison gives
\[
 \max |QF-F_{\rm tab}|\le 3.80329084380577646,\qquad
 \max |Qf-f_{\rm tab}|\le 10.25106101904045383.
\]
The table integers in `certify.py` are generated from doubled interior sums. The optional `--source` check compiles the supplied table builder and compares the two complete arrays byte by byte. These arrays serve only as the values being tested. The differential equation enclosure uses neither the trapezoid error nor any table entry.

## Each use of the error allowance

For \(G=s(F-f)\), differentiation gives \((s-1)G(s)=\int_{s-1}^sG(y)\,dy\) on \(s\ge2\), with \(G=2\) on \([1,2]\). A first zero is impossible. Initially \(F'<0\) and \(f'>0\) on their nonconstant ranges. At a first vanishing derivative the monotonicities up to that point imply \(f(s-1)\le f(s)<F(s)\le F(s-1)\), forcing both signs to be strict by the equations. At the starting knots the required one-sided signs follow from the initial formulas.

On smooth pieces \(sF''=f'(s-1)-2F'\) for \(s>3\) and \(sf''=F'(s-1)-2f'\) for \(s>2\). Thus \(F\) is convex and \(f\) is concave on \([2,\infty)\). Their first derivatives match at interior knots of these ranges. The bounds \(-2\le F'\le0,\ 0\le f'\le1\) and the initial formulas give absolute second derivatives at most 6 away from knots.

All following allowances are in units of \(1/Q\).

- In `tables` the adjacent monotonicity test allows twice the error because two table entries are compared. The bound 22 suffices. The separate absolute jump test is unchanged. The endpoint entries coincide at 5614594835671, so the printed upper bound on \(Q(F(12)-f(12))\) is 22.
- In `rlow` and `Rhigh` the chord uses weights summing to 1. The tabular error is at most 11. An extra unit covers signed integer truncation. Extend \(f\) below 2 by \(s-2\) for the lower chord, using \(f'(2+)=1\). The extension is concave and below the true function there.
- In `rup` the chord for \(f\) above 2 needs curvature allowance \(6Q/(8M^2)=187.5\). The code adds \(11+190\), leaving more than one unit for division, even if a tabulated increment has negative sign.
- For arguments at least 12, monotonicity and \(F>f\) put either function between the final tabular \(f\) minus 11 and the final tabular \(F\) plus 11. This also justifies the early return from `lower8`, whose condition guarantees \(H\ge t+u+13v\) throughout the box.

No other operation uses `ERR`. The only change in `sharper.cpp` from the included v3 core `precision.cpp` is the substitution of 11 for 2000.

## Truncation and integration

The cutoff \(h=1/1000\) at lengths zero through two is a separate approximation. Active pairs have \(t+u\le.43\), and all nonempty levels are at least .5. The empty levels are .49 and .625. Thus the minimum cutoff argument is at least 70. The identity for \(G\) inductively gives \(G(s)\le2/(m-1)!\) whenever \(s\ge m\ge1\). Compare both functions in the common interval \([f(70),F(70)]\). The loss is at most
\[
 1000(1+\log277+\tfrac12\log^2 277)\,\frac2{70!}<\frac{50000}{70!}<10^{-50}.
\]
The check uses a finite lower sum for \(\exp(6)>277\). One unit at scale \(10^{18}\) still covers this cost.

In the reference comparison a triple enters with coefficient \(-g/7\). Replacing its reference lower estimate by the one at \(H\le5/8\) therefore adds the nonnegative correction \(f(s_0)-f(s_H)\), where \(s_A=(A-t-u-v)/v,\ s_0=s_{5/8}\). For \(t>1/4\) both levels equal \(T(t)\), so the changes in weights there do not affect the triple correction.

Keep the v3 triple quadrature. In a full ordered box with indices \(i>j>k\), normalize the measure \(dt\,du\,dv/(tuv^2)\). Writing \(t=(i+x)/N,\ u=(j+y)/N,\ r=1/(Nv)\), the density is proportional to \(1/((i+x)(j+y))\), uniform in \(r\). Put \(M_i=(2i+1)/(2i(i+1))\). The upper bound on total mass is \(N M_iM_j/(k(k+1))\). Jensen's inequality applies to the first function if the entire box is above the knot. The upper argument
\[
 \left(5N/8-1/M_i-1/M_j\right)\frac{2k+1}{2k(k+1)}-1
\]
uses \(\mathbb E(i+x)=1/\int_0^1 dx/(i+x)\ge1/M_i\). Across the knot take the largest argument. Boxes entirely below it contribute zero.

For the subtracted function, each available candidate is a minimum of affine functions with each slope at most \(1/2\). Conditional candidates are admitted only when the upper corner passes their test, whose margin decreases in each variable. For any fixed candidate \(A\), the argument \(s_A\) is separately concave in \(x,y,r\) and decreasing in \(x,y\). Composition with the increasing concave extension preserves these properties. Changing each reciprocal probability density to uniform can only lower its mean, by the nonnegative covariance of decreasing functions. Three chord inequalities then give a lower bound by the mean of the eight corner values for that same candidate. Take the maximum of these means and zero. Skipping any candidate can only weaken the lower bound.

When indices tie, use an upper value at the lower corner for the reference and a lower value at the upper corner for the selected level, truncating the lower value at zero. For the latter, the inequality \(A\ge t+u+(1+s)v\) for fixed \(s>2\) persists as any coordinate decreases. For \(i=j>k\) multiply the full mass by \(1/2\). For \(j=k\) first bound one factor \(1/v\) by \(N/k\), restoring symmetry of the remaining density, then use \(1/2\) or \(1/6\) and replace \(k(k+1)\) in the mass denominator by \(k^2\). These bounds also apply to every terminal box after bisection. Positive contributions are rounded up separately.

The finest grid remains 32000. With \(i,j<8000,\ k<4000\), the Jensen denominator is below \(7\cdot10^{16}\). Its numerator and subsequent large products use signed 128-bit arithmetic. The weighted cell numerator is below \(10^{33}\), and even \(32000^3\) checked cell bounds of size \(10^{18}\) fit a signed 128-bit sum.

## Reproduction and scope

Use Python 3.10 or later and GCC with C++17, signed 128-bit support and OpenMP. Keep assertions enabled.

~~~sh
python3 -B run.py
python3 -B run.py --checks
OMP_NUM_THREADS=2 python3 -B run.py --full
~~~

The default run recalculates the elementary baseline and checks the recorded results. The second validates both complete arrays and repeats the coarse correction. The last also reruns the production correction. The grid 1000 at depth 1 gives upper numerator 47723401004664248. Grid 8000 at depth 2 gives **47149713539417684**. The executable's last argument of zero skips the historical baseline. Use the separate elementary series calculation for the current baseline.

These changes replace only the enclosures of the same definite integrals \(B\) and \(C\) used by v3 and v4. All weights, domains, analytic levels and cutoff costs are unchanged. All earlier compatible deductions still apply because they are subtracted from the exact integrals before the upper bounds are substituted. No region or subdivision in the gains needs to be selected again. The independent switched contribution is unaffected. With all other v4 terms fixed, the upper numerator decreases by 3835957296986. The transfer from prime counts to integrals remains a separate analytic question.

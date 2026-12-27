# Inactive regions in the switched estimate

The intermediate v9 switched contribution before the regional comparison in Part VIII is at most **0.090561867748577476** in units of \(2C_2 X/\log^2 X\), in the limit. At the fixed v8 exterior weights the replacement here lowers the v8 estimate by **0.000001988003139222**. The new exterior weights increase this contribution, so the comparison of complete upper bounds must also include the other terms.

## Sifting a prescribed product

Use the v4 first sift of \(W-2\) at \(X^{1/5}\) with auxiliary cutoff \(X^h,\ h=.001\). The product \(W\) has four or five labelled prime factors with exponents at least .120. The nonnegative deficit on the exterior section multiplies the whole calculation. The first three prescribed factors of \(W-2\) occur with signs \(-,+,-\) and unit coefficients. Every saving below is per unit of exterior mass. In particular the weights of prime-side pairs play no role in these savings.

Use the joint localization estimate of this paper with the placements and signed distribution theorem of v8 Parts IV–V. On small fixed product boxes designate a prime coordinate with exponent below .30, possible because the smallest exponent on the product section is at most \(1/4\). This convolution variable has the required prime distribution and its scale \(N_0\) lies in \([X^{2\delta},X^{1/3+\delta}]\) for small fixed \(\delta>0\). For a total level \(J\), the sieve modulus with prescribed factors included is split into three groups of logarithmic capacities \((a,b,J-a-b)\). It suffices to handle every \(0\le a\le1/3\) with uniform interior margins
\[
 2J-1<b<(2-2J)/3 .
\]
Indeed take \(a=\log_X N_0-2\delta\). The remaining left exponents are \(2J-b+4\delta\) and \(2J+3b+4\delta\). Choose the strict margins larger than \(6\delta\) to absorb these shifts, then the small-prime divisor and the relative box widths. Freeze the assignment on each box at a representative including the actual suffix. The positions, signs and small coefficient then separate as in v8. This uses signed convolution estimates only. Exhaust the interiors and omit boundary strips as in v5, Part IX. All levels below can be approached from inside admissible boxes.

For the three prime exponents \(t>u>v\), write
\[
 \sigma=t+u+v,\quad D=\sigma+2v,\quad T(s)=\min((1+s)/2,1-3s/2).
\]
The old level \(H_0\) is the maximum of \(T(t),T(t+u),T(\sigma),\min((5-3v)/8,1-2u)\), also including \(T(t+v)\) when greater than \(t+v+2u\) and \(T(u+v)\) when greater than \(u+v+2t\). We only use
\[
 .170\le t<.200,\quad .095\le u<t,\quad .050\le v<\min(u,.120),
 \qquad t+4u<.98,\quad H_0\le D<5/8.
\]
Here the old third lower estimate and its credited descendants vanish. The first two ordered square tests follow from \(2t<T(t)\) and \(t+2u<T(t)\). The third lower saving at \(J>D\) has density
\(A(J)=f((J-\sigma)/v)/(tuv^2)\), with \(A(J)=0\) for \(J\le D\). We use the normalization \(f(2+x)=2\log(1+x)/(2+x)\) on \(0\le x\le2\).

## Compatible levels

Start with the v4 alternative
\[
 V=\max(\min(T(t+v),1-2u),\min(T(u+v),1-2t)).
\]
For either pair of total \(s\) and remaining singleton \(z\), a level below \(\min(T(s),1-2z)\) puts the pair inside the second capacity interval and the singleton into the larger outer capacity. This is v8's prescribed-subset test. The v4 integral only uses \(u\ge.100,\ .060\le v<.110\). The level remains available elsewhere.

* For \(u\ge.150\) use v6's delayed closing proposition with
\[
 K=\min\left(T(u+v),\max\left\{\min(1-2u,(5-3(t-u))/8),
              \min(1-t-u,(7+6u)/13)\right\}\right).
\]
Its hypotheses \(t<1/4,\ u<1/5,\ v<1/8,\ t+4u<1\) hold. It is needed only above \(\max(D,V)\), which dominates every prior candidate in that proposition. The direct increase \(A(K)-A(V)\) is used only where positive with \(t\ge.185,\ v<.100\).
* For \(t\ge.180,\ u<.150,\ .060\le v<.110\) use the v7 repeated-factor test. Narrow the capacity endpoints to \(L=2J-1+\epsilon,\ U=(2-2J)/3-\epsilon\), put \(w=U-L\) and assign the triple with loads \(x,y,z\). Require \(x\le a,\ y\le U,\ z\le J-L-a,\ a+y+z\le J\). Some residual \(a-x,\ U-y,\ J-L-a-z\) must belong to \([pv,(p+1)w]\) for \(p=0,1,2,3\). Insert up to \(p\) subsequent entries exceeding \(w\) there. They fit, and either that sublist ends or the selected residual is at most \(w\). The other two capacities now suffice by the square tests, and the independent-capacity proposition of v8 supplies a compatible actual assignment. Require coverage of the entire scale interval. Charge only the increase over \(A(V)\).
* In this second region with \(v\ge.075\), every successful repeated level is bounded by
\[
 Y=\max\left(D,(17+6v)/29,(7+6u)/13,1-2(u+v),1-2t,1-3(t+v)/2\right).
\]
Indeed if \(J>Y\), take the unshrunk interval and \(a=(1-J)/2\). Then \(t>a,\ t+v>U,\ u+v>a\). The second group must take \(t\) alone, leaving \(u,v\) split. The residuals \(U-t,a-u\) lie strictly between \(w\) and \(v\), and \(a-v\) lies strictly between \(2w\) and \(2v\), by the six inequalities and \(1-J<6v\). Narrowing decreases residuals by at most \(\epsilon\) and the right endpoints by \(2(p+1)\epsilon\), so coverage fails.

  If \(D\ge\max(T(t),1-2t,(5-3v)/8,1-3(t+v)/2)\), then \(V\le D\) and \(Y\) reduces to the bound of v7, Part IV. Its first-tail construction applies up to
\[
 J_+=\min\left(1-t-2v,(7+3(t+u))/13,(5-3(u-v))/8,
              (11-6t+6u)/17,(8+3t)/14,5/8\right).
\]
Charge only \(A(J_+)-A(Y)\) where \(J_+>Y\).

Take the greatest available level \(J\). The direct deductions together are bounded by the integral of \(A(J)\) in each hundredth region. This comparison is between integrals on common support. In particular it does not require a cell's corner mean to be a pointwise lower bound.

## Fourth-factor addition

Use \(.100\le u<.195,\ v\ge.060\), omitting \(t\ge.180,\ u<.150,\ v<.075\) jointly. On boxes with a guaranteed \(J>D\), use the actual least-divisor decomposition and its model identity
\[
 \frac{f((J-\sigma)/v)}v
 =\frac{f((J-\sigma)/h)}h-\int_h^v F((J-\sigma-q)/q)\,\frac{dq}{q^2}.
\]
The existing triple placements cover the fourth exponent \(q\) as the first tail entry since \(\sigma+2q\le D\). An improved upper child at \(B>J\) saves a further
\[
 \frac{F((J-\sigma-q)/q)-F((B-\sigma-q)/q)}{tuvq^2}
\]
in the four-variable integral. At other \(q\) keep \(J\).

For a selected subset of the four prescribed factors let \(P\) be its sum and \(M_*\) the largest square-test expression on the ordered complement (preceding sum plus twice the entry). Use
\[
 B<\min\left(1-M_*,1-3P/2,
       \max((1+P)/2,(5+\sigma+q)/9)\right).
\]
For \(P>2B-1\) this is the subset test. Otherwise \(B<(5+\sigma+q)/9\). By the upper cubic support every remaining exponent is at most \((B-\sigma-q)/3<(5-8B)/3\), strictly below the narrowed width for sufficiently small narrowing. Place \(P\) in group two, split the complement between the outer capacities by \(M_*<1-B\), then use the independent-capacity proposition. This proves the additional deduction even when the parent placement depends on \(q\).

## Directed calculations

Use lower indices \(i,j,k\) at mesh \(1/N\) in the three variables. Test inactivity at the lower corner. Each difference of a candidate from \(D\) is nonincreasing coordinatewise and neither conditional candidate can become eligible as coordinates increase. Require \(i+4j+5\le.98N\). Omit \(j=k\), and omit \(i=j\) except for the delayed closing calculation where a uniform lower bound is halved. Use upper endpoints of \(t,u\) in their reciprocal factors and integrate \(dv/v^2\) exactly in the direct estimates.

1. For the v4 column use the better of the two eight-corner averages on the \(t,u,1/v\) box. For each candidate separately its argument is a minimum of functions affine in each coordinate separately. Extend \(f\) by \(s-2\) below 2 and clip at 4, obtaining an increasing concave minorant. Successive chords give the lower average. At \(s\in[2,4]\) bound \(\operatorname{arctanh}(1-2/s)\) below by its first two terms in \(f(s)=4\operatorname{arctanh}(1-2/s)/s\). Floor corner values at \(10^{15}\) and take the positive part of the mean.
2. For delayed closing and repeated placement take level units \(1/(8N)\). Let \(P_0\) bound \(V\) above, put \(r_0=\max(P_0,8(i+j+3k+5))\), and require a new lower level \(b>r_0\). Bound each affine constituent at its adverse endpoint, then take minima and maxima with downward rounding for lower values and upward rounding for upper values. The repeated test uses \(\epsilon=1/(24N)\), upper \(v\) and full-box residual ranges. Merge the intervals of real scales for all assignments and require coverage. A search may miss a possible level, but every level used passes the test.
 
   With \(M=200000\) and the v5 Part VII table \(f_a\) at scale \(10^{13}\) use
\[
 a=\max\left(2M,\left\lceil\frac{M(P_0-8(i+j+k))}{8k}\right\rceil\right),
 \qquad d=\left\lfloor\frac{M(b-r_0)}{8(k+1)}\right\rfloor .
\]
   Omit \(a\ge12M\). The starting argument clipped below at 2 is bounded above by \(a/M\) and the increment below by \(d/M\). Concavity and increase on \([2,\infty)\) give the lower cell numerator
\[
 \left\lfloor
 \frac{10^5 N (f_{\min(12M,a+d)}-f_a-4000)_+}
 {(i+1)(j+1)k(k+1)(1+1_{i=j})}
 \right\rfloor .
\]
   The allowance covers 2000 units for each ordinate.
3. For the first-tail increment take the largest corner value of \(Y\) and smallest of \(J_+\). Round the starting offset above 2 upward and the increment downward on mesh \(10^{-9}\). Integrate the decreasing lower derivative \(f'(2+x)\ge1-2x\) on this shortened interval, using \(0\le x\le1/2\) as in v7 Part IV.
4. For the fourth-factor column apply v8 Part VI at unit weight. In units \(1/(72N)\) require a lower parent above maximum \(D\), then replace the parent by an upper bound \(r\) below \(45N\). Include \(Y\) for any possible repeated placement and the upper \(J_+\) whenever its support can hold. For \(q\in[l/N,m/N]\) from \(l=\lceil(r-72(i+j+k))/360\rceil\) to \(m\le k\) use the six selections \(t+q,u+q,v+q,t+v,u+v,t\), retaining only the cubic branch in the last three. Take adverse endpoints to lower-bound the child. Integrate \(-F'(x)\ge 2P(x)/x^2\) up to argument 4, using \(P=1\) through 3 and \(P=(4-x)(x-1)/(2(x-2))\) thereafter. The latter follows from \(F(x)\ge2/x\) and \(f(x-1)\le(x-3)/(x-2)\). Use the largest possible argument at each level and upper endpoints in the reciprocal factors. Split at 3 and integrate the inverse square exactly. On the second part the midpoint value of \(P\) bounds its inverse-square-weighted mean below by convexity and common decrease.

Every cell is floored in units of \(10^{-18}\). Each grid respects the hundredth boundaries. The first three fields of matrix.txt are the lower hundredth indices, followed by the five columns below. The header grid in sector3.log refers to the retained v4 column only.

| Contribution | Mesh denominator | Sum over the 29 regions |
|---|---:|---:|
| v4 level \(V\) | 10000 | 1281830703051231 |
| Delayed closing | 16000 | 349612316021300 |
| Repeated placement | 16000 | 19421501366116 |
| First-tail choice | 16000 | 24391778588327 |
| Fourth factor, step 4 | 16000 | 625746079097599 |
| Combined | | **2301002378124573** |

## Replacing competing estimates

The regional amount \(J_R\) on each inactive region is now its complete row sum. Keep the v4 active regions at depths four to seven. The common deduction is \(34160887102368123\) in the same units. From the v4 first-sift estimate the new price before section credits, rounded upward to twelve decimals, is
\[
 K_0=\left\lceil 3.211533703347000000+.054116282346118231+
 10^{-18}-.034160887102368123\right\rceil_{12}
 =3.231489098591 .
\]
For each v4 subproduct slot with saving \(U_{R,\ell}\), the only additional saving allowed is \((U_{R,\ell}-J_R)_+\). This withdraws all competing direct and descendant credits. Reprice every section as in v8 Part X using the revised cap, the maximum over slots separately in each region, the terminal rebate, and the competing direct and chord prices. The 838 nonempty regional columns are padded with two zero columns.

For sorted fine indices \(k_i\ge120\), let \(j=1000-\sum_i k_i\). On the uniform labelled section \(0\le x_i\le1,\ \sum x_i=j\), the density \(w=\prod(k_i+x_i)^{-1}\) has mean at least \(w_0=\prod(k_i+j/r)^{-1}\) by convexity. Moreover \(w/w_0\ge(1-(1-j/r)/121)^r\ge(121-r+j)/121\). This pays a common saving in full at \(w_0\) and the last ratio times any nonnegative excess over it. Thus the v8 two-slot estimates and the chord comparison still apply. For the resulting integer saving \(q\) at scale \(10^{12}\) and exterior deficit \(\Delta/10^5\), add
\[
 \left\lfloor\frac{10^9\Delta q V_j r^r}
 {10^5 (r-1)!\prod_i(rk_i+j)\prod_a m_a!}\right\rfloor,
\]
where \(m_a\) are the multiplicities of the fine indices. The section volumes \(V_j/(r-1)!\) have successive numerators \(1,4,1\) for four labels and \(1,11,11,1\) for five. Use the whole labelled section before dividing by multiplicities, even for choices distinguishing tied positions.

For the deficit-weighted mass bound \(M_9\) the integer upper bound is
\[
 \lceil 10^{18}K_0 M_9\rceil-c_4-c_5
 =90901701175889737-318970179147103-20863248165158
 =90561867748577476 .
\]
Only the last column of each credit row in result.log is used. At v8 weights the new gross price is 90773333111492055 and the two credits sum to 339464763774565. This gives 90433868347717490 against 90435856350856712 previously. Holding the old credits fixed would overstate this improvement by 26640782887910.

## Verification

In the reproduction archive run from this directory with Python 3.10 or later and GCC supporting OpenMP and signed 128-bit integers. Use the default assertions.

~~~sh
python3 -B verify.py
OMP_NUM_THREADS=3 python3 -B verify.py --checks
OMP_NUM_THREADS=3 python3 -B verify.py --full --control
~~~

The first command checks the ledger and counts fine sections using the actual interval widths. Within each weight label, \(m\) ordered offsets in \(0,\ldots,w-1\) have sum polynomial \(\prod_{j=1}^m (1-z^{w+j-1})/(1-z^j)\), by separating offset lists containing zero from those without it. Multiply across labels and read the coefficients at the required section offsets. The totals are 1,567,829 and 7,083,081.

The second command reconstructs all five columns on a smaller grid by two traversals. The third also reconstructs every production row, builds the v4 slot table, and requires byte agreement between v8 average.cpp and independent.cpp on both price rows. The latter expands sorted offsets of positive profiles while the former scans index runs. The optional --control adds v8-weight replay. The option --table PATH reuses a little-endian table after a digest check. In the matrix check, cross.cpp independently generates the delayed equations, ternary assignments and corner tests. Its fourth-factor kernel is the separate v8 sweep, checked against the archived source. These checks test the arithmetic conditional on the analytic inputs.

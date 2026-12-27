# Stopping at an earlier prescribed factor

We replace the switched contribution for the original deficit at the fixed v9 weights. At the v9 mass this intermediate upper bound is **0.090546705116498114** in units of \(2C_2X/\log^2 X\) in the limit. The decrease from v9 is **0.000015003384121043**. Parts IV–V below reduce the mass contribution. The separate payment for subtracting triples of small prime factors does not enter this calculation.

## Signed decomposition

Let \(W\) be a labelled product of four or five primes, all with exponents at least .120. Keep the v9 positive exterior deficit on each product section. Use \(h=.001,\ c=.2,\ H=5/8\) and write \(S(z)\) for the count with \(W-2\) free of prime factors below \(X^z\). On a prescribed prefix the cutoff refers to the remaining cofactor, and \(t,u,v\) denote the exponents of the prescribed prime factors. For ease of notation sums indexed by exponents below are over the corresponding primes. Use the identities
\[
 \begin{aligned}
 S(c)&=S(h)-\sum_{h\le t<c}S_t(t),\\
 S_t(t)&=S_t(h)-\sum_{h\le u<t}S_{t,u}(u),\\
 S_{t,u}(u)&=S_{t,u}(h)-\sum_{h\le v<u}S_{t,u,v}(v).
 \end{aligned}
\]
Repetitions of prescribed primes and small inputs can be omitted at the error cost of v5 Part IX. The first new choice estimates the negative first term on a full interval of \(t\) without either further extraction. The second estimates the positive pair term on a full rectangle of \(t,u\) before the third extraction. Boundaries of the ordering are always retained.

In the reference model the normalized ordinates for residual level \(d\) and cutoff \(y\) are \(F(d/y)/y\) above and \(f(d/y)/y\) below. Each prescribed prime contributes its reciprocal measure in exponents. With reference total level \(H\), the model identities on the same intervals hold by the delay equations. Their fully recombined value is \(F(H/c)/c\). This is only a reference value. The actual initial estimate at \(h\) can use level .49 with capacities \((n,0,.49-n)\) for a single coordinate of exponent \(n\le .30\), reducing the first capacity slightly as in v5. Both nontrivial tests then have limiting left side .98. The two other boundary estimates at \(h\), when needed, use \(T(t)=\min((1+t)/2,1-3t/2)\) or levels approaching it. Each residual argument there is at least 100 in the limit, since \(t+u<.4\). The total cost of using the reference instead for these boundary terms is still at most \(10^{-18}\), by the factorial estimate in v3 Part VI. We use at most the original domains for these errors and do not pay them separately per rectangle.

If the new estimate for the first term uses total level \(J\), its upper charge relative to the reference on an interval \(I\) is
\[
 A_I=\int_I \left[f(H/t-1)-f(J/t-1)\right]\frac{dt}{t^2}.
\]
Similarly the charge on a pair region \(I\times U\) with \(u<t\) at level \(K\) is
\[
 B_{IU}=\int_{I\times U,\ u<t}
 \left[F((K-t-u)/u)-F((H-t-u)/u)\right]\frac{dt\,du}{tu^2}.
\]
These formulas follow by taking the difference at the chosen stopping point. Both are nonnegative. They account for all later extractions that would have started there.

## Placements on a product rectangle

Use the joint localization result of v9 and the known-subproduct placements of v5 Part IX. Put \(d(z)=\min(1-z,(2+3z)/5)\). For a nonempty proper subproduct of exponent \(n\) we can assign prescribed factors of sum \(p\) to the third group, with limiting capacities
\[
 (n,\ L-n-p,\ p),\qquad L=d(n+p).
\]
Indeed the two distribution tests have left sides \(L+n+p\) and \(5L-3(n+p)\). The first group has limiting capacity \(n\). We use this placement only to beat \(T(t)\), so \(L>1/2\) and \(n+p<1/2<L\). Take a slightly smaller total, reducing the first capacity by one fourth of that loss and the second by the remainder. All three tests then have strict margins.

For the first term allow \(p=0,t\). For the second allow \(p=0,t,u,t+u\). The free groups accept the remaining prescribed factors. Indeed
\[
 2t<T(t),\qquad t+2u<T(t),\qquad 2t+u<T(t)
\]
for \(u<t<.2\). With \(p=0\) use the first two tests in order. With \(p=t\) the remaining \(u\) fits by the second, and with \(p=u\) the remaining \(t\) fits by the third. Since the two free capacities have the required combined remainder after the prefix, every subsequent entry goes to a group with sufficient room by the ordered square tests. The actual first lower estimate has \(J\ge T(t)>3t\), covering both split-sieve tails. The second upper estimate has \(K\ge T(t)>t+2u\), and its upper cubic support supplies the tail square tests.

For fallback levels use one prime coordinate of exponent \(n<.30\) after subdivision. One exists near the section since the smallest exponent on it is at most \(1/4\). Choose capacities \((n,p,L-n-p)\), with \(L=T(p)\). The left exponents are now \(2L-p\) and \(2L+3p\), so reducing the first capacity by one fourth of the level loss and the third by the rest, keeping the second at \(p\), gives strict margins. For \(p=t\) one has \(L-t\ge .4\), and a remaining \(u\) fits at least one free group since \(2u<L-t\) by \(t+4u<1\). For \(p=t+u\) use the placement only when \(T(p)>T(t)>1/2\). Then \(1-3p/2>(1+t)/2\) and \(t>p/2\) imply \(p<2/7\). Choose the singleton with \(n<.26\), possible by the same argument. This gives \(T(p)-p>\min(5/14,2/7)>.26\). There is no remaining prescribed prime. All ordered tails fit by the same square tests.

Use strict interior boxes, leaving slack before attaching small divisors. For each selected subproduct fix the positions of its labels before summing discrepancies. The modulus assignment may depend on the tuple and scale and is frozen on the relative box. The signed estimate then applies with separate sequences. Exhaustion of interiors, localization at product faces and the small-divisor limit are those of v9. In particular there is no pointwise claim about the distribution for an individual product.

## Directed first-term charges

The sorted product cell has lower indices \(k_1,\ldots,k_r\) in thousandths and \(j=1000-\sum k_i\). For a subset of \(m\) positions whose lower indices sum to \(a\), use the range
\[
 l=a+\max(0,j-r+m),\qquad b=a+\min(j,m).
\]
Thus \(1000n\in[l,b]\) and \(b-l\) is 1 or 2. Use only \(120\le l<b\le400\). For \(p=0\) on the first term also allow the best guaranteed \(d(n)\) above .600, as in v9. When none exceeds .600, no such extra level is used.

Within each interval of length .001 in \(t\), compare this latter option and each single subproduct with \(p=t\). Each option keeps \(T(t)\) as fallback. Use five subintervals with denominator 5000. On \([a_0,b_0]\) bound \(T(t)\) below by \(T(a_0)\) and bound \(d(n+t)\) below by
\[
 \min\left(1-b/1000-b_0,\ (2+3(l/1000+a_0))/5\right).
\]
Round the guaranteed level down in units of \(1/60000\) and call it \(J_0\). Since \(f\) increases, evaluating at \(J_0\) gives a valid lower ordinate, even if it vanishes near an endpoint. For a constant \(Z\) use the exact identity
\[
 \int_{a_0}^{b_0} f(Z/t-1)\frac{dt}{t^2}
   = F(Z/a_0)/a_0-F(Z/b_0)/b_0.
\]
It follows by differentiating \(F(Z/t)/t\), with \(f=0\) through argument 2. Subtract the lower evaluation at \(J_0\) from the upper evaluation at \(H\).

Use the v5 Part VII table with mesh \(1/200000\), scale \(10^{13}\) and certified ordinate error 11. Below argument 12 take the floor of linear interpolation of the table entries for \(F\). Add 12 for an upper bound and subtract 200 for a lower bound. Convexity gives the upper chord and the second derivative bound 6 gives at most 187.5 units of interpolation error. Above 12 use \(F(12)\) above and \(f(12)\) below, including the error allowances. Round after division by the endpoint in the appropriate direction. Sum the five upper charges and round up to units of \(10^{-12}\). Take the least of these totals on each thousandth interval and sum within each hundredth band \(I\), starting at .001.

The guaranteed level for this same subproduct with \(p=t\) also admits exact integration. Set \(U=.4+.0006l+.6t\), \(V=1-.001b-t\) and \(J=\max(T(t),\min(U,V))\). Split a thousandth interval at the interior crossings of \(U,T\), \(V,T\) and \(U,V\), respectively \(120000-720l,\ 40000-80b,\ 45000-75b-45l\) in units of \(1/120000\). Each segment now has \(J=a+ct,\ a>0\). With the direct alternative use \(J=D\) if \(D>.600\), otherwise \(J=T(t)\). In each case
\[
 \int_\alpha^\beta f(J/t-1)\frac{dt}{t^2}
 =G(\alpha)-G(\beta),\qquad
 G(t)=\frac{(a/t+c) F(a/t+c)}{a}.
\]
Indeed \((xF(x))'=f(x-1)\). Evaluate the reference at \(H\) once on the whole thousandth interval, rounding up the difference, then subtract a lower estimate of each segment integral. Use \(xF(x)=2\) through 3, the same ordinate bounds thereafter and directed endpoint rounding at scale \(10^{13}\). Round the resulting charge upward at scale \(10^{12}\), taking the lesser of the two upper charges for each alternative. Since \(a\ge .45\) and \(x\le625\), the new endpoint magnitudes are below \(4\cdot10^{16}\) table units. The largest numerator before directed division is below \(2\cdot10^{23}\) and uses signed 128 bits.

## Directed pair charges

Use a fixed subproduct range \([l,b]\) throughout a hundredth pair region. On cells with lower indices \(i,j\) of denominator \(N=4000\) in \(t,u\), take the largest among lower values for \(T(t),T(t+u)\) and the four choices \(d(n+p)\). For each expression take the lesser value at the two extreme arguments. Call the resulting lower bound \(K_0\). It need not itself give strict square tests on a boundary. The actual level is at least \(T(t)\) and has the required tests at interior points.

For \(x\ge1\) put \(P(x)=-x^2 F'(x)/2\). It equals 1 up to 3, then \(x(F(x)-f(x-1))/2\), with derivative \(-x f'(x-1)/2\le0\). Write \(s_+=(i+j+2)/N\). Take an upper bound \(P_+\) at \((K_0-s_+)/((j+1)/N)\) clamped to \([1,12]\) and rounded down to the table mesh. Clamping below 1 is permissible because the actual argument is at least 1. Above 3 use the table difference plus 22, multiplied by half the mesh argument, rounded up to \(10^{-9}\) and capped at 1.

Integrating the derivative from \(K\) to \(H\) gives a cell charge at most
\[
 \frac{2P_+(H-K_0)}{ij(1+1_{i=j})(K_0-s_+)(H-s_+)} .
\]
Indeed bound both reciprocal coordinates at their lower endpoints, increase the sum to \(s_+\) in the squared denominator, and integrate its reciprocal square exactly in the level. The area at a tie is half the full area. We also use a second bound. Extend \(P\) by 1 on \((0,1)\) and \(F\) by \(2/x\) there. With \(s=t+u\) and \(u_+=(j+1)/N\), at each level \(Z\in[K,H]\) we have
\[
 \frac{2P((Z-s)/u)}{(Z-s)^2}
 \le\frac{2P((Z-s_+)/u_+)}{(Z-s_+)^2}.
\]
Both increases of \(s,u\) decrease the argument of the nonincreasing \(P\) and the denominator stays positive. Extend the right integral to \([K_0,H]\). The primitive is \(-F((Z-s_+)/u_+)/u_+\). Thus the alternative cell bound is
\[
 \frac{F((K_0-s_+)/u_+)-F((H-s_+)/u_+)}
 {ij(1+1_{i=j})u_+}.
\]
Round the first ordinate up and the second down, using rational division through argument 3 and the first-term interpolation bounds beyond it. Use the lesser of the two cell bounds. The continuation below 1 enters only in this numerical estimate.

Each cell is rounded up to \(10^{-15}\), then the entire pair region is rounded up to \(10^{-12}\). All level expressions are integral in units of \(1/(10N)\). In particular \(K_0-s_+>.199\) and \(H-s_+\ge.225\).

The products before directed division in the two calculations fit signed 128 bits. In the pair calculation with \(N=4000\) the cell numerator before division is below \(10^{24}\). Even the sum of the unrounded charges over all pairs at a fixed subproduct is bounded by \(2(.125)(1+\log 1000)^2/(.199\cdot.225)<360\), using the harmonic sum for the lower grid indices. The charge sums in units of \(10^{-15}\) therefore fit signed 64 bits. The first calculation has endpoint magnitudes below \(2\cdot10^{16}\) table units, and the selected credits retain the v8 Part X integer bounds.

## Replacing a complete term

Partition the v4 correction into upper bounds \(C_{IU}\) according to the first two hundredth indices. The grid of denominator 8000 and its two subdivisions respect these cuts, including cells with equal indices. This partitions the original upper sum exactly. Its numerator is 54116282346118231 at scale \(10^{18}\).

Use the v9 regions \(R\) with three hundredth indices and an activity flag. In each region \(J_R\) is the whole saving over the v4 unadjusted third level. It includes every active descendant at depths four through seven, or the **selected** inactive row of v9 bonus, which already substitutes the better fourth estimate on 13 regions. These are unit coefficients on the switched side. The exterior weights do not enter the choice. Put
\[
 Q_{IU}=C_{IU}-\sum_{R\subset(I,U)}J_R,\qquad Q_I=\sum_U Q_{IU}.
\]
In the sum the omitted regions have zero saving. Thus \(\sum_R J_R=.034282856481134504\), and the common price is
\[
 K_*=\left\lceil3.211533703347+10^{-18}+\sum_I Q_I\right\rceil_{12}
     =3.231367129212.
\]
Here subscripts on a ceiling or floor denote decimal places. All \(Q_{IU}\) are nonnegative.

Use the full labelled section \(\sum x_i=j,\ 0\le x_i\le1\). Under uniform probability on it put \(w=\prod_i(k_i+x_i)^{-1}\) and \(w_0=\prod_i(k_i+j/r)^{-1}\). Convexity gives \(Ew\ge w_0\), and each factor of \(w/w_0\) is at least \(1-(1-j/r)/121\), so \(w/w_0\ge(121-r+j)/121\). Savings below are at density \(w_0\). A common nonnegative saving is counted in full and a varying nonnegative excess can be counted at this last ratio times its mean.

For the v4 slots use only \(l\ge125\). In a region keep the positive part of the slot saving minus the **entire** \(J_R\). For a width-two range the lower-slot probability is \(1/2\) at four factors, and \(8/11\) for \(m=j\) or \(3/11\) otherwise at five, as in v4. Multiply the excess above the lesser credit by its probability and by \(119/121\) or \(118/121\), respectively. Keep the v8 rounding, truncation and maximum over subsets per region. Denote the sum over regions within \(I,U\) by \(g_{IU}\).

Let \(B_{IU}^\uparrow\) be the least directed pair charge from the available subproducts, and \(A_I^\uparrow\) the directed first charge with choices by thousandth interval. Compute
\[
 \begin{aligned}
 g'_{IU}&=\max\{g_{IU},\ \lfloor Q_{IU}\rfloor_{12}-B_{IU}^\uparrow\},\\
 g'_I&=\max\left\{\sum_U g'_{IU},\ \lfloor Q_I\rfloor_{12}-A_I^\uparrow\right\}.
 \end{aligned}
\]
Omit an unavailable alternative. Indeed replacing the pair estimate removes all third levels, slot choices and descendants on that pair. Replacing the first removes all pairs under it. Each positive difference on the right is a guaranteed common saving against the **same** reference charge, hence applies in full at \(w_0\). Each maximum compares integrated estimates on the same labelled section. Only disjoint terms of the signed decomposition are added.

Let \(b_*\) be the v4 terminal subtraction on 50 intervals of least exponents \(c\le y\le5/24\). These are composite inputs in \(S(c)\), since the product has exponent tending to one. They are distinct from all extractions with \(t<c\), so this deduction survives either early stop. Take the final credit
\[
 \max\left\{\sum_I g'_I+b_*,\ K_*-\lceil 2/D\rceil_{12},\ q_{\mathrm{line}}\right\},
\]
where \(D\) is the v4 guaranteed direct level with fallback .600 and \(q_{\mathrm{line}}\) the best nonnegative v8 chord credit at the new cap, or zero. The latter two options each bound the target on the whole section at cutoff .21. For \(D=.600\) the direct option is negative and is discarded, so it requires no placement at that level. Neither retains the terminal deduction or any earlier credit.

## Counts and checks

For the v9 weights define \(\Delta=(\sum W_i-10^5-\sum_{i<j}(W_i+W_j-10^5)_+)_+\). Multiply the integer credit \(q\) at scale \(10^{12}\) by the v8 section factor and floor the product at scale \(10^{18}\), giving
\[
 \left\lfloor\frac{10^9\Delta V_j r^r q}
 {10^5(r-1)!\prod_i(rk_i+j)\prod_a m_a!}\right\rfloor.
\]
Here \(V_j\) is successively \(1,4,1\) or \(1,11,11,1\). Divide by the factorials of the index multiplicities \(m_a\) **after** integrating the full section even if choices distinguish tied positions. Prime diagonals are negligible. Keep the v9 gross upper price 90898270180548518 from the same upper mass times \(K_*\).

| Length | Sections | v9 credit | First stop added | Both stops available |
|---:|---:|---:|---:|---:|
| 4 | 1567829 | 315842258392338 | 323789280166895 | 330061483622115 |
| 5 | 7083081 | 20719421537023 | 21280243708211 | 21503580428289 |

Subtract only the final column, giving 90546705116498114 before adjusting the mass. At the same gross amount, v12 gave 90547247307757625. The additional saving is 542191259511. The program affcheck.cpp tests 410139 first-charge entries on a uniform grid of denominator 120000. It finds 666 entries with changes of the winning line and reproduces every value of the affine method.

As a negative control on the v9 column, replacing the outer maximum by the sum of the regional plus terminal credit and the better nonnegative direct or chord credit gives 469838998006553 instead of 336561679929361. That extra 133277318077192 is unsupported. The file audit.txt gives the length, then counts and credits of the three v9 choices in displayed order, then the invalid sum for comparison only. Ties favor the earlier method.

Run from this directory with Python 3.10 or later, GCC with OpenMP and signed 128-bit integers, and assertions enabled.

~~~sh
python3 -B verify.py
OMP_NUM_THREADS=2 python3 -B verify.py --checks
OMP_NUM_THREADS=2 python3 -B verify.py --full
~~~

The first command verifies the ledger and v9 controls against the archive. The second also regenerates a small correction grid and compares all entries of the new tables in two implementations. The third additionally partitions the full v4 computation, regenerates the slot table and requires byte agreement on the section prices. The optional --table PATH reuses a little-endian slot table after a digest check. Use --v9 PATH to specify the v9 archive if needed.

The primary calculation expands positive weight profiles into sorted fine sections. The second uses v8 runs for the last two labels and independently forms the new price tables and the integrated comparisons. Both use the archived v9 regional inputs and the same v4 correction and slot rules. These checks address the arithmetic conditional on the distribution estimates and analytic transfers.

# Two further gains from a restricted family of subproducts

We use the seven-unit weight, normalization and levels \(H_3,\ldots,H_7\) of [version 2](https://github.com/zeykmz/research-factory-papers/tree/c1c629edccb59cdb436278769708dd84cd66c770/papers/twin-prime-bounds/v2), in particular the [sixth and seventh integrals](https://github.com/zeykmz/research-factory-papers/blob/c1c629edccb59cdb436278769708dd84cd66c770/papers/twin-prime-bounds/v2/levels/deeper.md). This argument uses the weight only on \(t_1<1/4\) and concerns the main sieve.

## Analytic extension

Write \(h=.001\) and \(\sigma_j=t_1+\cdots+t_j\). Work on the open region
\[
 h<t_7<\cdots<t_1<1/4,\qquad t_1>1/5,\quad t_2<.18,\quad t_3<1/8,
 \qquad H_j>\sigma_j+2t_j\quad (j=3,5,7).
\]
Here \(g(t_1,t_2)>0\). For the two subsequent terms require \(h<t_8<t_7\) and, when present, \(h<t_9<t_8\). For \(j=8,9\) enlarge the inherited level \(H_{j-1}\) to \(H_j\) by taking its maximum with every eligible candidate
\[
 T(A)=\min((1+A)/2,1-3A/2).
\]
Take a nonempty subset of earlier coordinates together with \(t_j\), let \(A\) be their sum, and list the other coordinates in decreasing order \(b_1,\ldots,b_m\). The eligibility tests are
\[
 A+\sum_{s<\ell}b_s+2b_\ell<T(A)\quad(1\le\ell\le m).
\]
Only \(A=t_1+t_j\) is used for the new lower sums. The inherited level for the ninth integral still allows all eligible eighth candidates.

At the eighth step \(\sigma_7+2t_8<H_7\), as required for the upper sieve. At the ninth step a positive lower estimate requires \(H_9>\sigma_8+3t_9\), stronger than the square condition at the ninth position. The previous square conditions persist by the nondecreasing levels. The inherited factorization includes the new prime as an extra tail variable, and a zero lower estimate uses positivity alone.

For a new strict improvement choose a slightly reduced level \(\theta<T(A)\), with \(\theta>1/2\), and a smaller frozen exponent \(J\le\theta-2\delta\), preserving the strict tests on a compact subbox. The selected product \(d_2=X^A\) lies between \(X^{2\theta-1}\) and \(X^{(2-2\theta)/3}\). At intermediate scale \(X^{2\delta}\le Y\le X^{1/3+\delta}\) give the other groups capacities \(YX^{-\delta}\) and \(\max(1,X^{\theta-\delta}/(Yd_2))\). Their product times \(d_2\) is at least \(X^J\). Insert the remaining prefix primes in order and then the ordered sieve tail. The tests and the tail support ensure that the product of unused capacities is at least the square of the next prime. One capacity thus suffices for that prime. [Pascadi, Lemma 5.7](https://arxiv.org/pdf/2505.00653v2) applies, followed by separation, small-prime attachment and the error estimates of the [distribution supplement](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/supplement.md). The extra positions are bounded in number, with exponents at least \(h\). This uses the same analytic inputs as version 2.

Use Buchstab's identities on the indicated seventh prefixes,
\[
 -S_7(t_7)=-S_7(h)+\sum_{h\le t_8<t_7}S_8(t_8),\qquad
 S_8(t_8)=S_8(h)-\sum_{h\le t_9<t_8}S_9(t_9).
\]
The sums refer to primes with those exponents. At a fixed parent level each identity preserves the comparison integrals by the linear sieve differential equations. Improving the level at the new term before the next expansion gives the two nonnegative increments
\[
 G_j=\int\frac{g(t_1,t_2)}{7t_1\cdots t_{j-1}t_j^2}\Delta_j\,dt_1\cdots dt_j,\qquad
 s_i^{(j)}=(H_i-\sigma_j)/t_j,
\]
\[
 \Delta_8=F(s_7^{(8)})-F(s_8^{(8)}),\qquad
 \Delta_9=f(s_9^{(9)})-f(s_8^{(9)}).
\]
Exhaust the open seventh region by boxes with fixed positive margin. At transitions of the eighth level use the inherited seventh upper estimate on omitted strips. Negative ninth terms can be dropped on strips. The bounded integrands and null boundaries allow the strips to shrink as in version 2. The change is additive to earlier gains at these same analytic levels. A finite lower sum for an earlier gain need not have used any particular seventh prefix.

## Controlling every parent candidate

For \(D=8,9\) we have the useful upper envelope
\[
 H_{D-1}\le
 \max\left(\frac{1+t_1}{2},\frac58-\frac38t_3,
                  1-\frac32(t_1+t_{D-1})\right).
\]
Indeed a conditional candidate omitting \(t_1\) must satisfy \(A+2t_1<T(A)\), hence \(A<1-4t_1\le t_1\). Its value cannot exceed \(T(t_1)\). This covers the conditional pair omitting \(t_1\) at depth three as well. Every selected sum including \(t_1\) and any other coordinate is at least \(t_1+t_{D-1}\). The remaining third-level minimum is exactly \(5/8-3t_3/8\), since \(1-2t_2>.64\). Consequently the first two entries of the envelope also give available lower witnesses at every earlier stage. This avoids enumerating up to eight positions for each parent.

## Grouping the ordered cells

Let the middle grid denominator be \(N\), a multiple of 200, and put \(C=BN\) with integer \(B\). Use fine cells of denominator \(C\) with lower indices \(i,r\) for the first and last coordinates. For positions \(2\le j<D\) use **upper** indices \(y_j\) of denominator \(N\), in nonincreasing order. Put
\[
 k=y_3,\quad v=y_{D-1},\quad S=\sum_{j=2}^{D-1}y_j,\quad
 u=i+B(S-D+2),\quad U=i+1+BS .
\]
Thus \(C\sigma_{D-1}\in[u,U]\). Retain \(Bk_0\le r<B(v-1)\) and \(i+B(v-1)>C/4\), where \(k_0/N\ge h\). The latter restriction only omits cells. All cuts align with the grids. The numerator \(g\) is 3, 2 or 1 according as \(y_2\le N/8,\ N/8<y_2\le31N/200\) or \(31N/200<y_2\le36N/200\).

Use units of \(1/(8C)\) for levels. Set
\[
 L_0=\max(4(C+i+1),5C-3Bk),\qquad
 H=\max(4(C+i+1),5C-3B(k-1),8C-12(i+B(v-1))).
\]
The preceding envelope proves that \(H\) bounds the parent above. The quantity \(L_0\) is a witness at the upper corner for activity tests. After subtracting \(8Ct_1\) both witness functions are nonincreasing in \(t_1\), so testing the upper corner suffices.

Write \(P_j=\sum_{2\le a<j}y_a\). In depth eight put \(w=v\). In depth nine use
\[
 w=\max\left(0,\min\left(v-1,
  \left\lceil\frac{\min(17N/40,3N/8+v-1)-S}{3}\right\rceil\right)\right).
\]
For any credited cell \(r+1\le Bw\). In depth nine this follows from \(U+3(r+1)<5C/8\), \(i\ge C/5\), and \(i+B(v-1)>C/4\). Group by the threshold
\[
 b=\max\left(\max_{j=3,5,7}(P_j+3y_j),
                 \max_{j=2,4,6}(P_j+2y_j+w)\right).
\]
Require \(8(i+1+Bb)<L_0\). The odd tests give all three parent activity conditions. They also suffice for the complementary square tests at those positions because \(t_D<t_j\). The even tests cover the other positions through six. For the chosen child put
\[
 T_C(x)=\min(4(C+x),8C-12x),\qquad
 V=\min(T_C(i+r),T_C(i+r+2)).
\]
This is a uniform lower candidate value by concavity. Take \(E=H\) at depth eight and \(E=\max(H,8(U+3(r+1)))\) at nine. Require \(V>E\), so \(V>L_0\). At depth nine check also \(V>8(U+Bv+r+1)\) for the eighth complementary position. These tests prove eligibility without assuming that the inherited level is attained by any particular subset. The second threshold in \(E\) clips the odd starting argument below at 2.

## Directed integer arithmetic

Use the version 2 table with \(M=200000\), value scale \(Q=10^{13}\), mesh \(1/M\), endpoint 12 and error at most 2000 table units. Round the upper starting argument \((H-8u)/(8r)-1\) up to this mesh and clip below at 2 in depth nine. Add the lower increment \((V-E)/(8(r+1))\) rounded down to the mesh. Cap the terminal value at 12 and omit an initial argument at least 12. For even depth take the decrease of the upper table, for odd depth the increase of the lower table, subtracting 4000 and clipping below at zero in either case. Call the resulting integer \(d_r\). The true starting argument, after odd clipping, is no larger than the rounded one. The actual argument increment is at least the rounded increment. Convexity of decreasing \(F\) and concavity of increasing \(f\) above 2 give \(\Delta_D\ge d_r/Q\).

Write \(p\) for the product of factorials of repeated middle indices. The ordered cell has volume \(1/(C^2N^{D-2}p)\). Bounding the reciprocal factors at their upper endpoints gives a lower credit by multiplication of two quantities. With \(R=2^{60}\) compute
\[
 z=\left\lfloor\frac{Rg}{p\prod_{j=2}^{D-1}y_j}\right\rfloor,\qquad
 q=\left\lfloor\frac{C}{7(i+1)}
       \sum_r\left\lfloor\frac{10^5d_r}{(r+1)^2}\right\rfloor\right\rfloor.
\]
Successive integer divisions give the exact stated floor for \(z\). Store sums of \(z\) by \(k,v,S,b\). The program takes their cumulative sum over admissible \(b\), denoted \(Z\). For fixed \(i,k,v,S\) the allowed rows and all their values in \(q\) are independent of the intervening coordinates after this threshold test. The final contribution is \(\lfloor qZ/R\rfloor\) in units of \(10^{-18}\). All pruning beyond the eligibility tests discards nonnegative credits only.

On the recorded grids the table values are at most \(2Q\) by induction on the recurrence. The inner sum is at most \(2\cdot10^{18}\) since \(r\ge1\). Thus \(q\le(10/7)10^{18}\). Before applying the checked bound \(Z\le100R\) the crude estimate \(288^7\cdot3R\) for bucket sums fits signed 128-bit arithmetic for \(N\le1600\). The product \(qZ\) fits this type as well. Table accumulators use the same width. The final nonnegative sums fit signed 64 bits since the total gain is bounded by the original three-factor correction, less than .049, by replacing all descendant levels by \(5/8\) and collapsing as in version 2.

## A common density correction

The pointwise lower bound \(d_r/Q\) is uniform on each retained cell. Therefore we can average the reciprocal factors before multiplying it by the volume. The following improvement applies to every unrounded credit making up each grouped sum. It also holds after the downward roundings.

In the first coordinate, Jensen's inequality improves the reciprocal at the upper endpoint by at least \((i+1)/(i+1/2)\ge C/(C-2)\). In the last coordinate, exact integration of the inverse square improves the upper-endpoint estimate by \((r+1)/r\). Since
\[
 8C-12(i+r+2)\ge V>H\ge4(C+i+1),\qquad i\ge C/5 ,
\]
we have \(r<C/15\), so this factor exceeds \(1+15/C\).

For the middle variables the product of the reciprocals is symmetric within each tied run. Its average on the ordered region equals the average on the full product cell, by partitioning into the possible orders of each run. Jensen's inequality on each interval gives an improvement by at least
\[
 \prod_{j=2}^{D-1}\frac{y_j}{y_j-1/2}
 \ \ge\ \left(\frac{2S_*}{2S_*-D+2}\right)^{D-2},
\]
since \(y\mapsto\log(y/(y-1/2))\) is decreasing and convex. Here \(S\le S_*\) with
\[
 S_* =17N/40-(10-D)(k_0+2).
\]
Indeed the seventh activity test gives \(S+2v<17N/40\) for \(D=8\). For \(D=9\) it gives \(S-v+2y_7<17N/40\), hence \(S+v<17N/40\). In both cases \(v\ge k_0+2\). Thus the raw numerator can be multiplied by
\[
 \frac{C+15}{C-2}\left(\frac{2S_*}{2S_*-D+2}\right)^{D-2}
\]
and rounded down once, which is done by the Python verifier with exact integers.

## Replication

Run the supplied replay script with Python 3 and GCC with OpenMP, assertions enabled. It compares two implementations on a small grid. The second uses lower indices throughout, direct multiplicities, a map of accepted tuples and an enumeration of possible parent sublists on representatives of positive groups. The fine mode regenerates the two production sums. Each data line gives depth, middle denominator, refinement factor, minimum index and the lower numerator.

~~~sh
python3 replay.py
OMP_NUM_THREADS=3 python3 replay.py --fine
~~~

| Depth | Middle grid | Fine grid | Raw integer | Corrected integer |
|---:|---:|---:|---:|---:|
| 8 | 1400 | 5600 | 217235819777536 | 224818387317999 |
| 9 | 800 | 4800 | 58785455889446 | 63508368976322 |

The numerators are in units of \(10^{-18}\). Both production grids use \(k_0/N=.005\). Adding the last column,
\[
 G_8+G_9\ge 0.000288326756294321 .
\]
The raw values are intermediate and receive no separate credit.

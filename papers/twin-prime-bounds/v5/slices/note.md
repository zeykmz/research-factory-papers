# Integrating the eighth and ninth gains by the middle sum

We retain the analytic levels of v3, Part V and the further expansions of v4, Part IV. The new calculation replaces just the two finite lower sums for \(G_8,G_9\). It uses the slice construction of v4 at these earlier depths, with an exact conditional first moment and a stronger bound for the reciprocal density.

## Domain and levels

Order the exponents \(t_1>\cdots>t_D>.001\), \(D=8,9\), and put \(\sigma_j=\sum_{a\le j}t_a\). Work on
\[
 1/5<t_1<1/4,\qquad t_2<.18,\qquad t_3<1/8,\qquad
 H_j>\sigma_j+2t_j\quad(j=3,5,7).
\]
Let \(T(A)=\min((1+A)/2,1-3A/2)\). At each new position the analytic level includes the inherited level and eligible selections containing that position and a nonempty subset of earlier positions. For a selection of sum \(A\) with ordered complement \(b_1,\ldots,b_p\), the sufficient tests are \(A+\sum_{s<q}b_s+2b_q<T(A)\) at every complementary position. Only \(A=t_1+t_D\) is used for the new lower estimate.

With \(s_j=(H_j-\sigma_D)/t_D\), the two differences are \(F(s_7)-F(s_8)\) at depth eight and \(f(s_9)-f(s_8)\) at depth nine. Write \(\Delta_D\) for the corresponding difference. The target is
\[
 G_D=\int\frac{g(t_1,t_2)\Delta_D}{7t_1\cdots t_{D-1}t_D^2}\,dt_1\cdots dt_D .
\]
The factor \(g\) is 3, 2 or 1 on the successive second-coordinate bins cut at .125, .155 and .18. All uncredited regions have nonnegative differences. The seventh activity condition implies \(\sigma_7+2t_8<H_7\), giving a starting argument above 1 at depth eight. At depth nine we may clip the starting argument at 2 because \(f\) vanishes below 2.

The parent levels satisfy
\[
 L=\max((1+t_1)/2,5/8-3t_3/8)\le H_j
 \le\max(L,1-3(t_1+t_{D-1})/2)\quad(3\le j<D).
\]
Indeed the third special minimum has second entry \(1-2t_2>.64\). Any eligible candidate omitting \(t_1\) satisfies \(A+2t_1<T(A)\), giving \(A<1-4t_1\le t_1\). Its level is at most \(T(t_1)\). Every selected sum containing \(t_1\) besides the singleton has sum at least \(t_1+t_{D-1}\). This controls all the inherited selections even if the earlier finite integrations did not use them.

## Cell tests

Set \(C=BN\), using lower indices \(i,r\) of denominator \(C\) for the first and last positions and decreasing upper indices \(y_2\ge\cdots\ge y_{D-1}\) of denominator \(N\) elsewhere. Write \(m=D-2,\ k=y_3,\ v=y_{D-1},\ S=\sum y_j\) and \(P_j=\sum_{2\le a<j}y_a\). Keep \(r\ge Bk_0\) with \(k_0/N\ge.001\), \(r<B(v-1)\), and \(i+B(v-1)>C/4\). In units of \(1/(8C)\) put
\[
 L_0=\max(4(C+i+1),5C-3Bk),\qquad
 H=\max(4(C+i+1),5C-3B(k-1),8C-12(i+B(v-1))).
\]
The latter bounds the parent above. The former is a witness at the adverse corner after subtracting \(8Ct_1\), since both entries minus \(8Ct_1\) are nonincreasing in \(t_1\).

Set \(w=v\) at depth eight and \(w=v-1\) at depth nine. Use the threshold
\[
 b=\max\Big(\max_{j=3,5,7}(P_j+3y_j),\
                \max_{j=2,4,6}(P_j+2y_j+w)\Big).
\]
Require \(8(i+1+Bb)<L_0\). The odd tests give all three activity conditions. They also cover the complementary tests at odd positions because \(t_D<t_j\). At even positions through six use \(r+1\le Bw\). With \(T_C(x)=\min(4(C+x),8C-12x)\), the candidate has lower value \(V=\min(T_C(i+r),T_C(i+r+2))\) by concavity. We always require \(V>H\ge L_0\). The additional complementary position at depth nine is tested separately below.

## Exact conditional centroid

Write \(Nt_j=y_j-1+x_j\) in the middle and slice the unit cube by \(\ell\le\sum x_j<\ell+1\) for \(0\le\ell<m\). Inclusion-exclusion gives volume \(A(m,\ell)/m!\), where
\[
 A(m,\ell)=\sum_{a=0}^{\ell}(-1)^a\binom{m+1}{a}(\ell+1-a)^m .
\]
Adjoin \(x_*=\ell+1-\sum x_j\). This realizes the slice as a section of the unit cube in \(m+1\) variables on which the sum is \(\ell+1\). The Euclidean surface element is \(\sqrt{m+1}\) times Lebesgue measure in the original variables. Thus permutations preserve the normalized probability measure and each coordinate, including the last, has mean \((\ell+1)/(m+1)\). In particular,
\[
 c_\ell=\mathbb E(1-x_j)=\frac{m-\ell}{m+1}.
\]
For equal middle indices, the product of the reciprocal densities and the slice are invariant under each tied-run permutation. Imposing the orders divides the integral by \(p\), the product of the factorials of the run lengths. All averages in the following bound are taken before ordering.

The reciprocal product is convex on the positive orthant by log-convexity. Jensen's inequality first in the variables, then for the convex function \(\log(y/(y-c_\ell))\), gives
\[
 \mathbb E\prod_j\frac{y_j}{y_j-1+x_j}
 \ge\prod_j\frac{y_j}{y_j-c_\ell}
 \ge\left(\frac{S}{S-mc_\ell}\right)^m.
\]
This uses the entire reciprocal power. Compute \(d=\lfloor1000m c_\ell\rfloor\). Starting at \(W_0=10^9\), take \(W_{a+1}=\lfloor1000S W_a/(1000S-d)\rfloor\) for \(0\le a<m\). Then
\[
 a_\ell=\left\lfloor\frac{W_m A(m,\ell)}{10^4m!}\right\rfloor
\]
is a lower numerator at scale \(P=10^5\) for the normalized reciprocal improvement times slice volume. This includes the entire middle density correction. The earlier common density multiplier is no longer needed.

## Difference bounds and integer sum

For \(n=S-m+\ell\), the parent exponent sum lies in
\[
 u=i+Bn\le C\sigma_{D-1}\le U=u+B+1 .
\]
At even depth use \(E=H\). At odd depth use \(E=\max(H,8(U+3(r+1)))\) and require \(V>8(U+Bv+r+1)\). This last test is the square inequality for the eighth complementary position, since its exponent is \(\sigma_8+t_8+t_9\). Retain \(V>E\). The second entry of the odd maximum covers clipping at 2 in the parent argument.

Use the archived linear sieve arrays with mesh \(1/M=1/200000\), scale \(Q=10^{13}\) and allowance 2000 units. They use composite trapezoids for \(sF,sf\) and integer flooring at the output nodes. On each smooth unit interval the absolute second derivatives are bounded by 6, so after division by \(s\) each stage adds at most \(1/(2M^2)+1/Q\) to the preceding supremum error. All knots are aligned. Even twelve such increments cost fewer than 2000 units. The residual certificate for the main correction gives an independent check of these arrays. We retain the original allowance in the present computation.

Round the upper starting argument \((H-8u)/(8r)-1\) up to the mesh, clipping below at 2 on the odd step. Round the lower increment \((V-E)/(8(r+1))\) down to that mesh, cap the end at 12 and skip a start at or above 12. The starting upper bound is valid since a positive numerator decreases on replacing the parent sum by a larger one and the denominator by a larger one. In the odd case any start below 2 is handled by clipping. For the increment use the parent level bounded by \(H\), or the clipped level bounded by \(E\). Convexity of decreasing \(F\) above 1 and concavity of increasing \(f\) above 2 imply the true difference is at least the tabular decrease of \(F\) or increase of \(f\), less 4000 units. Clip this lower bound at zero to obtain \(d_{nr}\) in units of \(1/Q\).

Use the following successive downward roundings, with \(R=2^{60}\),
\[
 z=\left\lfloor\frac{Rg}{p\prod y_j}\right\rfloor,\qquad
 J_n=\sum_r\left\lfloor\frac{P d_{nr}}{r(r+1)}\right\rfloor,\qquad
 q=\left\lfloor\frac{2C\sum_\ell a_\ell J_{S-m+\ell}}{7(2i+1)P}\right\rfloor.
\]
Here \(J_n\) uses exact integration of the last inverse square, with the common factor \(C\) applied in \(q\). For the first coordinate use the reciprocal at its midpoint by Jensen. The scales satisfy \(PQ=10^{18}\). Successive division by the integer factors of \(p\prod y_j\) gives the exact stated floor for \(z\).

Group the \(z\)'s by \(k,v,S,b\). For fixed \(i,k,v,S\), let \(Z\) be their sum up to the allowed threshold in \(b\). Credit \(\lfloor qZ/R\rfloor\) for that group. For fixed \(k,v,i\), all dependencies on \(S,\ell\) inside \(J_n\) pass through \(n\). This permits reusing \(J_n\) for adjacent sums. Each cache entry checks the full value of \(n\), and the cache is reset when \(k\) or \(v\) changes. Further loop restrictions only omit nonnegative credits.

For either depth \(m\le7\), \(S\ge5m\) and \(mc_\ell/S\le 7/40\). Thus the density factor is less than 4. Since the table values are at most \(2Q\), telescoping the last denominator gives \(J_n\le2PQ/6\). Hence \(q\le(5/7)4(2PQ/6)<10^{18}\). The grouped weights satisfy the checked bound \(Z\le80R\), so the product fits signed 128 bits. Before that check the bucket sum is bounded by \(3R\max(432^6,324^7)<2^{127}\), using \(N\le2400\) at depth eight and \(N\le1800\) at nine. All products of weights and \(J_n\) and the following multiplication by \(2C\) are also in signed 128 bits. The nonnegative total fits signed 64 bits by comparison of all principal gains with the original triple loss, less than .049. This comparison follows by expanding each inherited level against the common reference \(5/8\).

## Compatibility

Each term measures the increase of the analytic level from its immediate predecessor at a fixed Buchstab step. The levels through nine, the support restriction, and the meaning of the strict activity inequalities are unchanged from v3. The tenth and eleventh gains in v4 use the same analytic \(H_9\) and require ninth activity before continuing. The present finite lower sums do not restrict which ninth prefixes can be expanded. Thus both later gains can still be added. All replacements of earlier triples in v4 require \(t_1<.2\) and are disjoint. No original v3 eighth or ninth credit is added a second time. The distribution and factorization assumptions are the same as in those analytical arguments.

## Independent checks and commands

The grouped implementation uses upper middle indices and the Eulerian integer arrays. The second implementation enumerates lower indices directly, computes multiplicities by pairwise equality, checks the threshold at every middle position, and accumulates a dictionary keyed by the first index, third index, last middle index and middle sum. It enumerates the permitted parent selections on representatives of positive groups, checks the complementary inequalities, and uses no cache in the integration over the last index.

For a separate verification of the centroid, inclusion-exclusion on the unit cube gives
\[
 (m+1)!\int_{\sum x_j<b}\sum x_j\,dx
 =\sum_{j=0}^{b}(-1)^j\binom mj(mb+j)(b-j)^m.
\]
Indeed, after translating the \(j\) excluded coordinates, a simplex of size \(b-j\) has mean sum \(m(b-j)/(m+1)\), to which one adds \(j\). Difference the formula at adjacent integers and use the reflected slice for the deficits. This reproduces every density coefficient and checks the geometric proof. The direct and grouped implementations agree in all six small cases, including settings in which the two grid denominators differ by factors 2, 4 and 6. The production grids use the grouped implementation.

Use Python 3.10 or later and GCC with C++17, OpenMP and signed 128-bit integers, keeping assertions enabled. Run these commands in this directory. The second also regenerates both production bounds.

~~~sh
python3 -B replay.py
OMP_NUM_THREADS=4 python3 -B replay.py --fine
~~~

## Production results

| Depth | Middle denominator | Fine denominator | Lower cutoff | Lower numerator |
|---:|---:|---:|---:|---:|
| 8 | 1200 | 8400 | 3/1200 | 269238460532651 |
| 9 | 800 | 9600 | 3/800 | 194751541108826 |

The numerators use scale \(10^{18}\). Thus
\[
 G_8+G_9\ge 0.000463990001641477.
\]
The increase in the lower numerator over the v3 total of 288326756294321 is **175663245347156**. The earlier density correction has already been superseded.

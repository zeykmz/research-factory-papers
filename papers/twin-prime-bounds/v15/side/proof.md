# A second exponent of at least .180

We use the ordered integrals and the prescribed-subset lemma of the compact v14 argument as analytic inputs. The checks below cover the added domain, validity of its successive differences, both integer traversals and the compatibility with the extended ledger. They assume the same signed distribution and localization statements as v14.

## Separating the old payments

Use \(h=.001,\ b=.020,\ a=.120,\ T(s)=\min((1+s)/2,1-3s/2)\). Retain
\[
 .200\le t_1<.250,\quad t_2\ge.180,\quad t_3<a,\qquad
 t_1>t_2>\cdots>t_D\ge h,\qquad
 G=(w(t_1)+w(t_2)-1)_+>0.
\]
The positive bins in the first two coordinates force \(t_2<.195\) and \(t_1+4t_2<1\) in their interiors. At depths 4 through 7 also restrict \(t_D<b\). At depths 8 through 11 keep the full terminal range allowed by order. Require activity \(H_q>\sigma_q+2t_q\) at every earlier odd \(3\le q<D\), where \(\sigma_q=\sum_{\ell\le q}t_\ell\). These conditions give disjointness at each *fixed depth*. Across depths the proof needs a common continuation.

| Earlier use | Reason the new payment can coexist |
|---|---|
| Ordinary grids at depths 4 to 7 in v7 through v14, including new density changes with unchanged domains | Every such terminal exponent is at least .020. |
| Short terminal exponents and depths 8 and 9 in v8/tails/note.md | They require \(t_2<.180\). |
| The v4 tenth and eleventh integrals retained in v7/grid/integration.md and v8/principal.md | Their multiplier was taken only on \(t_1\ge.2,\ t_2<.18\). The same two terms enter v9/principal.md. |
| The direct third choice on the v6 selected cubes and its v7 and v8 refinements | All selected cubes have \(t_1<.2\), also after subdivision. The v4/fifth/fifth.md addition retained on unselected cubes has the same strict cut. |
| The v3 through v7 zero-region choices, then the v8 and v9 fourth alternatives on the inactive third region | They require the original \(H_3\le\sigma_3+2t_3\). Their later successful alternative can be positive, but the inactivity test concerns the original level. |
| The separate v3 branch \(t_1+4t_2\ge.98\) | This branch could be active. Its domain in v3/placement/placement.md also requires \(t_1<.200\), and v7/grid/integration.md explicitly omits that deduction. There is no need for a new .98 cut. |
| The extra-strip adjustment of v9 and the later full third-price replacement | The strip starts at \(t_3=.120\). The later price bounds the original third charge before any descendant gains. |
| The v9 and v11 triple weights | These are separate terms on sifted inputs and every selected exponent is at least .120. |
| The switch, including v9/bonus and later stopping and product-mass estimates | These concern the exterior charge on complete products. They have a different signed decomposition of the shift. |

The old seven-unit coefficient would vanish on the present region. The applicable coefficient is the actual \(G\) from the v9 weights, unchanged in the relevant part of v14. No ratio to a zero reference coefficient occurs.

## One continuation through depth eleven

Keep exactly the original \(H_3\) and the inherited maxima \(H_4,\ldots,H_7\), including the two omissions at depth four in v14/compact/continuation.md. At later depths take the maximum of the inherited level and the levels \(T(A)\) for a selection containing the newest position and at least one predecessor. Test the complementary exponents \(c_1,\ldots,c_\ell\) in order by
\[
 A+\sum_{s<q}c_s+2c_q<T(A).
\]
The new numerical lower bounds use only \(A=t_1+t_D\) as a child witness. Every allowed parent is retained analytically. Since \(T(t_1)>.5\), a winning selection satisfies the prescribed-subset test of v14. The initial square tests hold from \(2t_1<T(t_1)\) and \(t_1+2t_2<T(t_1)\). Activity at each required odd position supplies the square test there, and order supplies the next even one. Inherited witnesses extend by the ordinary square tests, including the special third witness as in the compact proof. A newly positive lower estimate is used only above its own threshold.

On this part of the principal sum use the least remaining prime identity with lower cut \(h\) at every expanded position. Keep the arithmetic boundary estimate at the same parent level, and freeze that level in its delay identity. This gives the successive nonnegative integrals of
\[
 G\left(\phi_D((H_D-\sigma_D)/t_D)-
          \phi_D((H_{D-1}-\sigma_D)/t_D)\right)
 \frac{1}{t_D}\prod_{\ell=1}^D\frac{dt_\ell}{t_\ell},
 \qquad
 \phi_D=\begin{cases}-F&D\text{ even},\\ f&D\text{ odd}.\end{cases}
\]
An odd term whose new lower ordinate is zero is bounded by zero and has no descendants. The parent of an even term was active, which ensures an upper argument exceeding one. The boundary retains its parent sign, and the child has the opposite sign. The identities use \(d>2t_q\) at odd parents and \(d>t_q\) at even parents, where \(d=H_q-\sigma_q\). The latter identity uses the zero extension of \(f\).

The former lower cut \(b\) on the ordinary part can be lowered to \(h\) by the same identity. This leaves all old differences for \(t_D\ge b\) exactly as before. The new short terms include descendants of earlier short terms and descendants of earlier ordinary terms. Each contributes a different step. Even a prefix whose numerical credit at an earlier step was zero uses the full inherited analytic level. No boundary is approximated by a limiting constant in this continuation, so the original cutoff allowance is unchanged. For the strip limit every positive child has \(\sigma_D<H_{D-1}\le5/8\) and \(t_D\ge h\). Negative terms on discarded strips can be dropped. Thus the compact localization argument applies verbatim at each of these finitely many extra steps.

## Cell tests and the tied endpoint estimates

Let \(x_q=\lfloor Nt_q\rfloor\), with \(i=x_1,\ j=x_2,\ k=x_3,\ v=x_{D-1},\ r=x_D\). The order used by both programs is \(i>j>k\ge\cdots\ge v>r\). It discards a possible tie at the last index. Take \(r\ge\max(2,\lceil N/1000\rceil)\), with \(r<N/50\) up to depth seven. The weights are constant because \(N\) is a multiple of 200. Put \(s=\sum_{q<D} x_q,\ z=s+D-1\). Levels below are scaled by \(8N\).

Set
\[
 L=\max\{4(N+i+1),\min(8N-16(j+1),5N-3(k+1))\}.
\]
Require \(8(\sum_{\ell<q}(x_\ell+1)+3(x_q+1))<L\) at earlier odd \(q\). Indeed the maximum of the singleton and the special third choice, minus the sum in the activity test, is nonincreasing in every coordinate. This proves strict activity on the whole cell even though \(L\) itself need not be a uniform lower bound for \(8NH_3\).

Write \(\xi=Nt_1-i\). An upper envelope for every earlier level from depth three through \(D-1\) is
\[
 U(\xi)=\max\{4(N+i+\xi),\min(8N-16j,5N-3k), B-12\xi\},
\]
where \(B=0\) if \(i+v+4j\ge N\) or \(5(i+v)+4j\ge2N\), and \(B=8N-12(i+v)\) otherwise. To see this, divide the possible parent selections into cases.

- The singleton and the special third choice are included directly.
- A permitted selection omitting \(t_1\) requires \(A+2t_1<T(A)\). It follows that \(A<1-4t_1\le t_1\). Thus \(T(A)\le T(t_1)\).
- A selection containing both \(t_1,t_2\) has sum at least .380, so its level is at most .430.
- A selection containing \(t_1\) and another earlier position but omitting \(t_2\) requires \(A+2t_2<T(A)\). The two necessary inequalities are \(A+4t_2<1,\ 5A+4t_2<2\). Since \(A\ge(i+v+\xi)/N\), either exclusion in the definition of \(B\) rules out this entire case. Otherwise the falling arm of \(T(A)\) is at most \((B-12\xi)/(8N)\).

This covers all conditional third choices, the unconditional prefix sums and every inherited selection before the child, irrespective of numerical credit.

Let \(P=U(0),\ R=U(1)\), and
\[
 X=4(N+i+r),\qquad Y=8N-12(i+r+2),\qquad V=\min(X+8,Y).
\]
For the child witness \(A=t_1+t_D\) test
\[
 c=\max_{2\le q<D}\left(\sum_{\ell<q}(x_\ell+1)+2(x_q+1)\right),
 \qquad V>8(c+r+1).
\]
This is the all-high-corner test for the complementary positions, since \(T(A)-A\) is nonincreasing. The earlier odd activity tests give the ordinary prefix tests. On odd steps one also requires \(V>8(z+3(r+1))\), since \(T(t_1+t_D)-\sigma_{D-1}-3t_D\) is coordinatewise nonincreasing.

The parent expression \(U(\xi)-8\xi\) decreases, so \(P-8s\) bounds the scaled parent residual before the last coordinate. For the child minus parent compare the rising arm against \(U\) at \(\xi=0\) and the falling arm at \(\xi=1\). The rising arm minus \(U\) is nondecreasing in \(\xi\) because all slopes of \(U\) are at most 4. The falling arm minus \(U\) is nonincreasing since all those slopes are at least \(-12\). Taking the adverse terminal endpoint separately for each arm gives
\[
 g_*=\min(X-P,Y-R)
\]
as a lower bound for the scaled level difference. At odd depth take the further minimum with \(V-8(z+3(r+1))\), covering clipping of the old lower argument at 2. Use only \(g_*>0\).

A concrete check on the need for this reasoning occurs at \(D=4,\ N=400,\ (i,j,k,r)=(80,72,26,5)\). Here
\[
 (L,P,R,X,Y,V,g_*)=(1924,1922,1924,1940,2156,1948,18).
\]
The exact \(8NH_3\) at the low and high corners is 1922 and 1924 respectively. Thus \(L\) exceeds the low value, \(P\) falls short of the high value and \(V\) exceeds the low child level 1940. The residual and arm comparisons used above are essential.

## Sieve and density factors

Use \(M=200000,\ Q=10^{12}\), with the 25-unit ordinate allowance proved for the v14 base table. The delayed integrals in corr.cpp store twice the mass before adding the latest right endpoint. The \(2Q\) initial lower accumulator represents \(QF(1)\). Define
\[
 a_0=\max\left(b_*M,\left\lceil\frac{(P-8s-8r)M}{8r}\right\rceil\right),
 \quad b_*=\begin{cases}1&D\text{ even},\\2&D\text{ odd},\end{cases}
 \qquad a_1=\min(12M,a_0+\lfloor g_*M/(8(r+1))\rfloor).
\]
Skip \(a_0\ge12M\). The starting upper bound follows from the parent residual and the smallest terminal coordinate. The increment is at least the indicated value using the greatest terminal coordinate. One may clip the odd parent argument at 2. On both domains \(\phi_D\) is increasing and concave, so a larger start and a smaller increment give a smaller difference. With integer table values take the positive part \(d_*\) of the oriented table difference less 50. The true ordinate difference on the retained cell is at least \(d_*/Q\).

With \(A_0=2^{68}\,10^5G\), set \(A_q=\lfloor2A_{q-1}/(2x_q+1)\rfloor\) through \(q=D-1\). The reciprocal integrals are bounded below by the reciprocal at the midpoint in each coordinate. For every tied run among the earlier coordinates, the complete reciprocal product is permutation invariant. The ordered integral is therefore the corresponding cube integral divided by \(p\), the product of factorials of run lengths. Only the reciprocal product needs this symmetry because the ordinate lower bound is constant. The last inverse square integrates exactly to \(N/(r(r+1))\). The cell contribution before dividing by \(2^{68}\) is
\[
 \left\lfloor\frac{\lfloor A_{D-1}/p\rfloor\,d_*\,10N}{r(r+1)}\right\rfloor.
\]
Here \(10=10^{18}/(10^5Q)\). Both traversals sum these integers at fixed \(i,j\) and divide once by \(2^{68}\), rounding down.

## Independent enumeration and integer ranges

The forward implementation tight.cpp fixes \(i,j\), proceeds through all middle indices, then prices the admissible \(r\). The second implementation corr.cpp instead fixes \(r\), then \(v\), then \(k\). When \(D=4\) set \(v=k\). Let
\[
 C_*=\lfloor(V-1)/8\rfloor-r-1,\quad
 Z_{\min}=\lfloor P/8\rfloor+1-13r+D-1.
\]
Complementarity is precisely \(\sum_{\ell<q}(x_\ell+1)+2(x_q+1)\le C_*\) for every \(2\le q<D\). Requiring \(a_0<12M\) implies \(P<8(s+13r)\), hence \(z\ge Z_{\min}\). The terminal complementary test gives \(z\le C_*-(v+1)\). Intersect this with \(z\le\lfloor(V-1)/8\rfloor-3(r+1)\) at odd depth or \(z\le\lfloor(L-1)/8\rfloor-2(v+1)\) at even depth. Intersect also with the exact extreme sums from \(i,j,k,v\) and order. This leaves a contiguous integer interval of possible upper sums. Precompute the sieve contribution for each such \(z\), since no other intermediate position affects it.

In the reverse recursion let \(m\) be the number of unfixed intermediate slots including the current slot, and \(s_0\) the sum of upper indices already fixed from the beginning. For the current upper index \(y\), the remaining total lies between \(s_0+y+m(v+1)\) and \(s_0+my+v+1\). Use those inequalities, the previous upper index, the complementary test and the odd activity test to bound the loop. At \(m=0\) append the fixed \(v+1\) once. Multiply the run divisor by the new run length at each step. At depth four the middle run has length one and the separate finish step inserts \(k+1=v+1\) exactly once.

For clarity, the extra loop bounds in tight.cpp also follow from the tests. The two comparisons \(X>P,\ Y>R\) imply
\[
 r>\lfloor P/4\rfloor-N-i,\quad r\le\lfloor(8N-R-1)/12\rfloor-i-2 .
\]
The latter also gives \(3r\le N-4i-8\). The comparison \(V>8(c+r+1)\) gives \(r\le N+i-2c-1\) and \(5r\le2N-3i-2c-9\), with the first implying \(r\le N-i-4j-7\). Odd activation gives \(5r\le N+i-2z-5,\ 9r\le2N-3i-2z-13\). When \(B\) is kept, \(X>B\) implies \(3v>N-4i-r\), hence \(i+v>N/4\). When dropped, \(v\) meets at least one of the two exclusion thresholds defining \(B\). Taking the minimum of the respective lower bounds, then enforcing \(v>r\), explains the lower pruning used there. A case with \(P\ge5N\) cannot pass both arm comparisons since \(R\ge P-12\). All prefix-sum pruning uses the upper cap \(5N\) on the actual levels. The independent traversal recovers the same sums without these optimizations.

The earlier odd tests ensure the signed numerator \(P-8s-8r\) in the initial argument is positive. Indeed \(P\ge L-4\). For even \(D\) the last odd test gives \(L>8(z+2(v+1))\). For odd \(D\) the previous odd test gives \(L>8(z+2(x_{D-2}+1)-(v+1))\ge8(z+v+1)\). This also justifies the unsigned ceiling convention in tight.cpp.

For the recorded grids \(N\le4000\), \(m=D-3\le8\), \(r\ge2\), \(x_3,\ldots,x_{D-1}\ge3\), and \(10^5G\le16720\). The sieve table values and differences have magnitude below \(2.01Q\). Multiplying the latter by \(10N\) fits 64 bits. The multiplication by \(M\) in argument indexing uses 64 bits and \(8NM\le6.4\cdot10^9\). The maximum starting index before truncation is at most \(MN/2\), and the retained end index is at most \(12M\). The table accumulators use 128 bits. The cached upper sums satisfy \(z\le5N/8\), and the factorial divisor is at most \(8!\). The number of tuples is at most
\[
 \frac N{20}\frac{3N}{200}\,r_{\max}
 \binom{3N/25+m-1}{m},\qquad
 r_{\max}=N/50\ (D\le7),\quad 3N/25\ (D\ge8).
\]
The verifier checks this bound against signed 64 bits separately for each recorded pair of parameters.

For the entire sum before removing \(2^{68}\) at a fixed \(i,j\), sum the reciprocal products symmetrically, retaining the factorials. Write
\[
 S=\sum_{x=3}^{3N/25-1}(x+1/2)^{-1}
 \le\log(.12N/2).
\]
The ordered sum with its run factors is at most \(S^m/m!\le e^S\le.06N\). Also \(\sum_{r=2}^\infty 1/(r(r+1))=1/2\). The upper bound on the pair accumulator is therefore
\[
 \frac{2^{68}\cdot16720\cdot2.01Q\cdot10N}{(.2N)(.18N)}
 \cdot\frac12\cdot.06N <2^{126}.
\]
For any individual numerator before the terminal division, replace the last two factors by \(1/3.5\), a smaller number. Thus the signed 128-bit products and sums are safe. The final pair cost fits 64 bits. Grand totals are reconstructed using unbounded integers.

## Checks on ordered corners

For an additional test, corners.py searches at denominator 600 for one cell at each depth with all middle indices equal and a positive lower level difference. It enumerates every ordered vertex of the eight cells. There are \(8(D-2)\) vertices at depth \(D\), giving 352 tests in total. It builds the admissible masks explicitly at these points and compares the actual parent and child levels with the simultaneous endpoint tests. These checks can expose an incorrect sign or missing term. The inequalities on the entire cells use the preceding proof.

## Reproducible results

The following are lower numerators in units of \(10^{-18}\). Each row used the indicated mesh independently. I ran the reverse program with weights from v14/compact/base/weights.txt, identical to the input to tight.cpp.

| Depth | N | Positive-weight leading pairs | Positive ordinate differences | Lower numerator |
|---|---|---|---|---|
| 4 | 4000 | 8800 | 19874583 | 11610952477 |
| 5 | 2200 | 2662 | 139109773 | 8555988094420 |
| 6 | 1600 | 1408 | 317518887 | 8890504940674 |
| 7 | 1200 | 792 | 454951704 | 8420954008855 |
| 8 | 1000 | 550 | 218657363 | 341803489047 |
| 9 | 1000 | 550 | 771544858 | 93186404078 |
| 10 | 600 | 198 | 1728952 | 93805184 |
| 11 | 600 | 198 | 2243066 | 2848167 |

The last two rows in this table are controls. The first six rows sum to 26314047889551. All eight sum to 26314144542902. The 15158 pair entries agree byte for byte with the other traversal. The control meshes 400 and 600 at depths 4 through 9 also agree.

For the final estimate, both programs were also run with \(N=800\) at depths 10 and 11. These have 352 positive-weight pairs each, with 66555386 and 117003503 positive differences respectively. They give 936748437 and 66261299 units. Using these two rows **in place of** the two 600 rows gives a total of **26315050899287** with 15466 leading pairs. Only one mesh at each depth can be used in this sum.

The files named tD-N.txt store the leading indices and the pair cost, including zero costs whenever the pair weight is positive. The leading files contain depth, denominator, first index and aggregate over the second index. The ledgers list depth, denominator, pair count, count of nonzero pair prices and total price with subtotals indicated separately.

From this directory use the following commands. Each compilation uses GCC with C++17 and one serial traversal. The alternate direct check below writes only to the temporary directory.

~~~sh
python3 -B check.py --leading /tmp/corr-i.txt
cmp /tmp/corr-i.txt leading.txt
python3 -B check.py --full --later800 --leading /tmp/corr-i800.txt
cmp /tmp/corr-i800.txt leading800.txt
g++ -std=c++17 -O3 tight.cpp -o /tmp/check-forward
for d in 10 11
do
  /tmp/check-forward "$d" 800 <weights.txt >"/tmp/t$d-800.txt"
  cmp "/tmp/t$d-800.txt" "t$d-800.txt"
done
~~~

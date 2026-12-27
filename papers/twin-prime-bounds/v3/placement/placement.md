# Changing the factor placement at the first failed square test

Here is a refinement of the selected-subset argument that works already at three prescribed primes. All exponents in this section are logarithms to base \(X\). The analytic input is [Pascadi, version 2, Definition 4.3 and Proposition 4.4, pp. 20–21](https://arxiv.org/pdf/2505.00653v2). We keep the prime sequences and passage to convolution sums of the [distribution supplement, §§2–4](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/supplement.md).

## Placement lemma

Let a prefix of decreasing prime factors have exponents \(t_1,\ldots,t_j\) and sum \(\sigma\). Impose all ordinary square inequalities
\[
 \sum_{\ell<i}t_\ell+2t_i<J .
\]
Let the ordered tail, excluding the small-prime divisor, satisfy the same inequalities with the prefix included. A subset of the prefix has sum \(A\). Write \(b_1,\ldots,b_m\) for the decreasing complementary exponents, \(P_i=\sum_{k<i} b_k\), and \(M=\max_i(P_i+2b_i)\), with empty maximum zero. Put
\[
 T(A)=\min((1+A)/2,1-3A/2).
\]
Then a sufficient condition for the convolution modulus factorization at level \(J\) is
\[
 1/2<J<\min\{T(A),1-M\}.
\]
In the older subset argument one had to verify \(A+M<T(A)\) to use that candidate. The new test permits a different placement as the intermediate scale varies.

**Proof.** Work with strict margins on a compact box. Let the single variable in the convolution have scale \(N=X^n\), where \(2\delta\le n\le1/3+\delta\), and put \(a=n-\delta\). We assign exponent capacities \((a,B,C)\) of sum \(J\) to the three factors of the modulus. The target inequalities before replacing \(a\) by \(n\) are
\[
 2a+B+2C<1,\qquad 2a+5B+2C<2.
\]
Each inequality will have fixed positive slack. The ordinary square inequalities ensure that two unfilled groups suffice for any remaining ordered suffix when their unused capacities sum to \(J\) minus the total already assigned. Indeed that sum is at least twice the next exponent, so one of the groups accommodates it.

If \(a>J-A\), take \(B=J-a,C=0\) and pack the whole modulus greedily into the first two groups. The two expressions are \(J+a\le5/8+1/3+\delta<1\) and \(5J-3a<2J+3A<2\).

Otherwise start with \(B=A,C=J-a-A\) and put the selected factors in the second group. Try to place the complementary factors, in order, into the first and third groups. In case of success the tail fits by the square tests and the expressions are \(2J-A<1\) and \(2J+3A<2\).

Suppose instead that \(b=b_i\) is the first failure. Let \(P=P_i\), and let \(R\) be the sum already in the first group. The third group has received \(P-R\). Failure in both groups implies
\[
 a<R+b,\qquad J-a-A<P-R+b.
\]
Retain the assignments of the preceding complementary factors. Put the failed factor in the third group, close that group, and reset the capacities to
\[
 C=P-R+b,\qquad B=J-a-C.
\]
The two required expressions now obey
\[
 J+a+C<J+P+2b\le J+M<1,\qquad
 5J-3(a+C)<2J+3A<2.
\]
To check that this reassignment exists, let \(S\) be the sum of all original prefix exponents strictly preceding \(b\) in the ordering. Put the previously selected factors preceding \(b\) in group two. They have total \(S-P\), and
\[
 B>J-P-2b>S-P
\]
by the ordinary square test at \(b\). Every original position through \(b\) is now assigned. Forget all tentative assignments of smaller factors and split the remaining suffix, including the tail, between groups one and two by the ordinary square tests. This proves the assertion.

Choose \(\delta\) sufficiently small in terms of the fixed margins. Replacing \(a\) by \(n\) costs \(2\delta\) in the last two tests and the first capacity already saves \(\delta\). This gives the three inequalities of [Pascadi, (5.3)](https://arxiv.org/pdf/2505.00653v2). Separating the groups on relative prime boxes, adjoining the small-prime divisor and passing to dyadic scales with a smaller parameter as in §3 of the supplement gives (4.15). Only one representative assignment per box and intermediate scale is needed. The assignment need not remain the output of the greedy algorithm at other points of the same box, since the three final inequalities persist there by their fixed margins.

## A gain on previously inactive third terms

Use the [v2 weight and notation](https://github.com/zeykmz/research-factory-papers/blob/c1c629edccb59cdb436278769708dd84cd66c770/papers/twin-prime-bounds/v2/main.md). Let \(t>u>v\), \(\sigma=t+u+v\), and \(H=H_3\) be the old third level. The pairs \(\{t,v\}\) and \(\{u,v\}\) in the lemma above give the candidates
\[
 V_1=\min(T(t+v),1-2u),\qquad
 V_2=\min(T(u+v),1-2t),\qquad V=\max(V_1,V_2).
\]
Where \(V>\max(H,\sigma+2v)\), use a slightly smaller level tending to \(V\). The ordinary square tests hold by \(H\ge T(t)\), the positive pair support of the weight and the positive margin at the third position. The additional gain at the negative third term, on a region where the old descendants are forgone, integrates
\[
 \frac{g(t,u)}{7tuv^2}
 \left(f((V-\sigma)/v)-f((H-\sigma)/v)\right).
\]
Use zero where the new candidate does not improve the old estimate. As elsewhere, after restricting to compact interior boxes one lets the slack decrease to zero. Omitted strips can be dropped by the sign of the original third term.

First restrict to
\[
 .170\le t<.200,\qquad .100\le u<t,\qquad
 .060\le v<\min(u,.110),\qquad t+4u<.980,\quad H\le \sigma+2v.
\]
The old lower sieve vanishes identically here. The fourth and all further terms of the old estimate use only \(H>\sigma+2v\). Hence the new gain on this set is disjoint from every one of those lower sums, regardless of their grid resolutions. This region has positive volume. For example at \((.190,.180,.077)\) the old level is .596125, the threshold is .601 and \(V=.6145\). A perturbation to \(u>.180\) preserves the strict inequalities.

The program zero.cpp uses ordered grid cells with indices \(i>j>k\) and denominator \(N\). Every weight boundary is a grid point. It checks the old inactivity inequality at the all-low corner. This suffices since the difference \(H-\sigma-2v\) is coordinatewise nonincreasing. Each affine piece has that property and every conditional candidate eligible at a point remains eligible as any coordinate decreases. The same low-corner test can exclude inactive new candidates.

For a retained box, replace \(1/(tu)\) by \(N^2/((i+1)(j+1))\) using nonnegativity, and change the last variable to \(r=1/v\). The remaining measure is uniform in \(t,u,r\). For each new candidate separately, \((V_i-\sigma)/v\) is separately concave in these variables. Indeed it is a minimum of expressions affine in any one variable with the others fixed. Compose with the increasing concave function obtained from \(f\) by extending with \(s-2\) below 2 and clipping at 4 above 4. This function is a minorant since \(f'(2+)=1\). Its mean on the box is at least the mean of its eight corner values, by the one-dimensional chord inequality applied three times. Take the larger of the two resulting means and zero.

At a corner with clipped argument \(2<s\le4\) use the elementary bound
\[
 f(s)=4\operatorname{arctanh}(1-2/s)/s
 \ge 4(z+z^3/3)/s,\qquad z=1-2/s.
\]
With \(s=2+D/d\), \(d=8Nv\) at the corner and \(D\) truncated above at \(2d\), this is \(4dD(3b^2+D^2)/(3b^4)\) with \(b=2d+D\). For \(D\le0\) use \(D/d\). Round down at scale \(Q=10^{15}\), including for negative values. If \(U\) is the larger sum of eight integers and zero, credit the floor of
\[
 \frac{10^{18} N g U}{56 Q (i+1)(j+1)k(k+1)} .
\]
Here the reciprocal-coordinate interval has length \(N/(k(k+1))\). For \(N\le20000\), \(d\le17600\), \(b\le70400\) in the positive branch, and the largest numerator before division is below \(5\cdot10^{34}\), within signed 128 bits. Corner sums fit signed 64 bits since \(-3\le D/d\le2\) after upper clipping on these cells. The total is below \(10^{18}\) by the old third correction bound, since \(V\le5/8\). Reproduction commands follow at the end of the section.

| Grid | Contributing cells | Lower numerator |
|---:|---:|---:|
| 1000 | 2404 | 247311229451406 |
| 4000 | 197505 | 355283517062364 |
| 10000 | 3234438 | 379961906477347 |
| 16000 | 13402904 | 386301355657086 |

Use only the last row. The coarse check evaluates all corner expressions with separate rational arithmetic.

## A second gain where the earlier lower sums have no credit

Now restrict instead to
\[
 .180\le u<t<.200,\quad t+4u\ge.980,
 \qquad .020\le v<.125.
\]
Then \(t\ge.196,\ u>.195\) and \(g(t,u)=1\). Here the ordinary third level and new candidate are
\[
 H=\max((1+t)/2,\min((5-3v)/8,1-2u)),
\]
\[
 V=\max(\min(T(t+v),1-2u),\min(T(u+v),1-2t)).
\]
To obtain \(H\), note that \(T(t+u)\) and \(T(t+u+v)\) are below \(1/2\). The old conditional candidates fail because \(t+4u+v\ge 1\) and \(4t+u+v>1\). To obtain \(V\) apply the placement lemma to the selected pairs \(\{t,v\}\) and \(\{u,v\}\). Use only boxes with \(V>\max(H,t+u+3v)\). The ordinary square conditions then hold, and the lower sieve has a positive margin. For example at \((.199,.196,.051)\) one has \(H=.605875,\ V=.608\) and \(t+u+3v=.548\). Thus this is an improvement on an open set.

We must exclude double credit. On this region, in every old level from depth four onward whose newest coordinate is at least .020, a candidate containing both \(t,u\) has value below \(1/2\). A candidate of sum \(A\) containing neither fails the complementary square condition \(A+t+2u<T(A)\), since \(t+2u>1/2\). A candidate containing exactly one, say \(t\), needs \(A+2u<T(A)\), which would imply \(t+.020+4u<1\). This contradicts the region restriction. The other case follows by interchanging the two coordinates and using \(t>u\). Hence all those old gains vanish identically here. Each of the v2 lower sums for depths four through seven has newest coordinate at least .020. Any further gain restricted to \(t\ge.200\) is also disjoint. A cell crossing the region boundary cannot have a strictly positive uniform old level gain if part of it is in the region. For other cell estimators, use the stronger observation that a child mask required to be eligible throughout a cell that intersects this region cannot furnish a gain here. In particular the first two exclusions are pointwise on the region, and any mask containing both \(t,u\) has level below \(1/2\) throughout the cell for the stated grids. Thus one may stop at depth three on the chosen region and keep the recorded old lower sums elsewhere. If using different cutoffs, masks or weights, recheck this disjointness.

Write \(\sigma=t+u+v\). The additional gain integrates
\[
 \frac{f((V-\sigma)/v)-f((H-\sigma)/v)}{7tuv^2}
\]
on the retained cells. This replaces an estimate on a negative third term, even where the old lower bound was zero. It also applies on any subset of that region covered by interior boxes. Transition strips may be omitted by the sign of the original term.

## Integer check for the second gain

The program join.py uses grid \(N\), with indices \(i,j,k\) for \(t,u,v\). Levels in the program are in units of \(1/(8N)\). Bound each affine piece at its two adverse endpoints. The minimum and maximum operations are coordinatewise order preserving in their arguments. If \(V_-,V_+,H_+\) denote the resulting scaled bounds, set
\[
 D=V_- - \max(H_+,8(i+j+3k+5)),\quad
 A=V_+-8(i+j+k),\quad B=8k .
\]
The letters \(A,B\) are local to this check. Keep only \(D>0\) and \(A/B\le4\). The new function argument is at most \(A/B\) and exceeds the old argument clipped below at 2 by at least \(D/(8(k+1))\). On \(2\le s\le4\) the function \(f(s)=2\log(s-1)/s\) is concave and increasing. With \(z=1-2/s\), the series for \(2\operatorname{arctanh}(z)\) gives
\[
 f'(s)\ge \frac{2}{s^2}
 \left(\frac{s}{s-1}-2z-\frac{2z^3}{3(1-z^2)}\right)=:L(s).
\]
Consequently a valid lower bound for the cell is
\[
 \frac{N D L(A/B)}{56(i+1)(j+1)(k+1)^3(1+1_{i=j})}.
\]
The last factor accounts for the order on a tied cell. The separate rational check restricts to \(.040\le v<.074\). Below .040 the old \(H\) is at least \(1-2u\), and at or above .074 the threshold \(t+u+3v\) exceeds .610. Both dominate \(V\) in their respective ranges. The code rounds down separately at scale \(10^{18}\). Run `python3 join.py` from this directory.

| Grid | Contributing cells | Lower numerator |
|---:|---:|---:|
| 5000 | 20351 | 2882889224790 |
| 10000 | 170376 | 3185297498291 |

The second row gives a further deduction of \(0.000003185297498291\) for the v2 integral estimate. No extra cutoff allowance is required.

## Sum and reproducibility

The regions are disjoint by the cut \(t+4u=.980\). In units of \(10^{-18}\) the total additional gain on the main sieve is at least
\[
 386301355657086+3185297498291=389486653155377 .
\]
The two deductions are for the main weight. They must not be transferred unchanged to an integral with a different weight.

~~~sh
g++ -O3 -std=c++17 -ftrapv zero.cpp -o zero
for n in 1000 4000 10000 16000; do ./zero "$n"; done
python3 join.py
python3 check_join.py
python3 check_zero.py
python3 placements.py
~~~

The last diagnostic tests the placement lemma directly. With denominator 24 it enumerates every nonempty nonincreasing prime-exponent tuple of positive grid coordinates satisfying the square tests, all possible prefix lengths and selected subsets satisfying the strict lemma conditions, all levels strictly between \(1/2\) and \(5/8\) and every perturbed scale \(a\) from \(1/24\) through \(1/3\). It includes equal exponents and the weak version of the ordinary square inequalities. Of 69,753 qualifying configurations, 18,588 fail the old complementary square test at the chosen level. Of 558,024 scale assignments, 20,123 used two groups, 537,582 used the original placement, and 319 used the reassignment after a failed fit. All passed the two exponent inequalities and the capacity tests. This diagnostic is separate from the proof for arbitrary real exponents.

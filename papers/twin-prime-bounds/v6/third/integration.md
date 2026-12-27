# How the new levels change the integral

Use \(h=.001\) and the [v5 third-term calculation](https://github.com/zeykmz/research-factory-papers/blob/f003f21fb1ccd592402f5d5c86289c95916acb3a/papers/twin-prime-bounds/v5/third/integration.md). The exponents of the three prescribed prime divisors of the shift are \(t>u>v\). Write \(\sigma=t+u+v,\ D=\sigma+2v\), and \(s_Y=(Y-\sigma)/v\). Let \(H_0\) be the original third level, \(V\) the maximum of the two v3 placements and \(H=\max(H_0,V)\) as in Parts II and III. At a given level \(Y\) the term to be subtracted uses \(f(s_Y)\), zero for \(s_Y\le2\), integrated against
\[
 \frac{g(t,u)}{7tuv^2}\,dt\,du\,dv .
\]
Here \(g(t,u)=(w(t)+w(u)-7)_+\) with \(w\) the weight function from v5. In this part only, the letter \(w\) with an argument denotes that weight. It is \(7,6,5,4,3\) on the intervals below .25 starting at \(0,.125,.155,.18,.2\). We require \(g>0\) and \(t+4u<.98\) throughout. In particular \(t+2u<T(t)\). The first two ordinary square conditions follow, and a positive third estimate requires \(Y>D\).

All new levels here are options alongside the previous estimates. Use Part II or III only where its proposed level strictly exceeds \(\max(H,D)\). On any equality set, even of positive volume, the earlier method is available. After subdividing into finitely many affine pieces, approach strict faces from compact boxes and remove strips as in v5. For Part IV use the uniform narrowed interval directly. Its coverage check supplies fixed margins on each admitted cell, regardless of which assignment is chosen. Sieve tail levels can be frozen below the total minus the largest prescribed sum on smaller boxes, so the ordered square tests hold throughout. Take limits after fixing the numerical grids.

## Two regions where the original lower estimate vanishes

On \(H_0\le D\), no original descendant has positive credit. The v3 deductions with \(t+4u\ge.98\) are outside the domain. Charge the whole v3 alternative \(f(s_V)\) even where unused. The additional integrand over v3 from a new level \(Y\) is at least
\[
 f(s_{\max(D,V,Y)})-f(s_{\max(D,V)}).
\]
This pointwise subtraction permits retaining v3's earlier averages. The following two regions meet only on a boundary.

- For \(.185\le t<.220,\ .150\le u<t,\ .050\le v<.100\) use \(Y=\max(J_1,J_2)\) from Part II. This replaces the entire corresponding deduction from v5.
- For \(.180\le t<.230,\ .095\le u<.150,\ .060\le v<\min(u,.110)\) use the test of Part IV with \(0\le p\le3\). No v5 inactive deduction is present here. The estimate selects one level, so a success at several values of \(p\) is credited only once.

Write \(i,j,k\) for lower grid indices with denominator \(N\), and use level units of \(1/(8N)\). Test inactivity at the lower corner since \(H_0-D\) is nonincreasing in every coordinate. Put
\[
 P=\max\{\min(U(i+k),8N-16j),\min(U(j+k),8N-16i)\},
 \quad U(x)=\min(4(N+x+2),8N-12x).
\]
Here \(P\) bounds \(8NV\) above. Use \(R_0=\max(P,8(i+j+3k+5))\) for the upper bound after clipping. In the first region a lower bound for \(8NY\) is
\[
 \min\left(l(j+k),\max\left(\min(8N-16(j+1),5N-3(i+1-j)),
 \min(8(N-i-j-2),\lfloor 8(7N+6j)/13\rfloor)\right)\right),
\]
where \(l(x)\) is the lesser endpoint value of \(8NT(z/N)\) for \(x\le z\le x+2\). This uses monotonicity on each affine piece and concavity of \(T\). Keeping the v5 candidate as a fallback has the same effect on the ordered domain.

For the second region test an integer level \(b>R_0\), converting to units of \(1/(24N)\). The narrowed second capacity interval has endpoints \(6b-24N+1\) and \(16N-2b-1\). For each of 27 assignments take the extreme loads over the cell and use the intervals of Part IV. Every interval is clipped to the range compatible with all loads. For each fixed first subset, all intervals starting at its upper load can be combined by retaining the largest right endpoint. The other intervals are kept separately. There are at most \(8+27(1+2\cdot3)=197\) stored intervals. Starting at zero, extend the covered range by all intervals whose left endpoints have been reached. Accept only upon reaching \(8N\). The search first tries \(R_0+1\) and then bisects toward \(5N\), always keeping a successful test. A missed success could only weaken the result. No monotonicity of this search is assumed.

## The active region

Use \(.160\le t<.200,\ .100\le u<t,\ .035\le v<\min(u,.110)\) and test \(H_0>D\) at the upper corner. Take \(P=R_0\) equal to the v5 upper bound on \(8NH_0\) from the routine base. Here, in addition to the direct v5 choices, use \(K\) of Part III. To bound \(K_0\) below, evaluate the subset sums at the lower corner inside \(M\), and at the upper corner in \(1-x_{i+1}-x_{j+1}\). The eight gaps in exponent units are
\[
 v,\quad u-v,\quad \min(t-u,v),\quad |t-u-v|,\quad
 \min(t-u,v),\quad u-v,\quad v,\quad 1-\sigma.
\]
Bound each above using the adverse endpoints. For the absolute value take the larger of the two affine maxima. Evaluate the 36 maxima with rational divisions rounded down. The function \(M(x_i+x_j)\) is nondecreasing in \(j\), so one can stop that inner loop when its lower bound reaches the running minimum. The other early exits discard terms that cannot improve this minimum or cannot improve the previous guaranteed level. For the branch involving \(K_1\), use the lower expression from the first inactive region.

## Quadrature and decision

Let \(L_0>R_0\) be the accepted lower level in units of \(1/(8N)\), \(M_0=200000\), \(b=i+j+k\). Use
\[
 a=\max\left(2M_0,\left\lceil\frac{M_0(P-8b)}{8k}\right\rceil\right),
 \qquad d=\left\lfloor\frac{M_0(L_0-R_0)}{8(k+1)}\right\rfloor.
\]
The starting argument clipped at 2 is at most \(a/M_0\). The increment is at least \(d/M_0\). Concavity and monotonicity of \(f\) above 2 justify the v5 table difference. Skip \(a\ge12M_0\), and let
\[
 A=\max(0,f_{\min(12M_0,a+d)}-f_a-4000)
\]
in the table at scale \(10^{13}\). The two-entry allowance exceeds that required by v5, Part VII. Integrating \(1/v^2\) and bounding \(1/t,1/u\) at the adverse endpoints gives the lower numerator
\[
 \left\lfloor \frac{10^5NgA}{7(i+1)(j+1)k(k+1)(1+1_{i=j})}\right\rfloor .
\]
The triangle factor applies only when the first two indices tie. All cells used have \(j>k\). The numerator is below \(10^{24}\) for \(N\le32000\) and uses signed 128-bit arithmetic. The denominator fits signed 64 bits even using \(i,j<.23N,\ k<.11N\). Totals fit by comparison with the v5 third correction, since no level exceeds \(5/8\).

| Inactive region | First coordinate | Cells with positive difference | Numerator at \(N=32000\) |
|---|---|---:|---:|
| First | below .2 | 41924954 | 94633766245680 |
| First | at least .2 | 50937808 | 71210540216322 |
| Second | below .2 | 7355201 | 10101756747932 |
| Second | at least .2 | 11008617 | 10683786620579 |

In the active region take \(N=16000\). We use the v5 minimum cut on cubes of side \(1/800\). A cube can replace the old expansion on its eligible fine cells only. We withdraw every whole v3 moment cell touched by a selected cube, charging a shared cell only once, and retain v4's additional fifth terms only on unselected cubes. These rules preserve the earlier average estimates. Inactive pieces and the part at \(t+4u\ge.98\) keep their separate treatment. All other principal deductions that could compete require \(t\ge.2\) and an active third term.

The 19,937 eligible cubes occupy 473 blocks of side \(1/200\). Recompute the depth-four through depth-seven charges on every such block from the original kernel. As in v5, an old index \(i\) on grid \(n\) touches indices from \(\lfloor800i/n\rfloor\) through \(\lfloor(800i+799)/n\rfloor\). Their Cartesian products stay within single blocks. An independent enumeration recovers all 1,892 block sums on the test grid of denominator 200.

| Component | Numerator |
|---|---:|
| Direct on 3490 selected cubes | 601757562726363 |
| Retained fifth terms | 45921048640147 |
| Withdrawn at depth four | 417101608500416 |
| Withdrawn at depth five | 67357041072937 |
| Withdrawn at depth six | 9513058907034 |
| Withdrawn at depth seven | 1475723004914 |
| Net deduction over v3 | **152231179881209** |

The v5 net deduction of 126908815148836 is replaced in full, as is its first inactive deduction of 105661639345892. A direct check prices the explicit selection using the finer fifth-term grid alone and obtains the same total as the solver. The smaller grids for each region serve only as cross-checks.

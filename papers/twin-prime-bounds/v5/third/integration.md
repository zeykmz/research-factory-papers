# Combining the new level with earlier deductions

Write \(H_0\) for the original third level of v3. Its candidates are \(T(t),T(t+u),T(t+u+v)\) and \(\min((5-3v)/8,1-2u)\), as well as \(T(t+v)\) and \(T(u+v)\) when these exceed \(t+v+2u\) and \(u+v+2t\), respectively. Put
\[
 V=\max\{\min(T(t+v),1-2u),\min(T(u+v),1-2t)\}.
\]
Thus \(H=\max(H_0,V)\) in the preceding proposition. Use the maximum of \(H_0,V,J_*\). When \(V\) wins at a positive lower estimate above \(H_0\), the flexible placement lemma of v3 applies. Use the preceding proposition only when \(J_*>\max(H,t+u+3v)\). Ties use the earlier choice, even where two affine pieces agree throughout an open set. Only genuine separating planes require discarding thin strips.

Both calculations require \(t+4u<.98\) and \(g(t,u)>0\). Thus \(u<.2\) and \(t+2u<T(t)\). Write \(s_Y=(Y-t-u-v)/v\). The third count is subtracted, so a gain in its lower estimate integrates the increment of \(f(s_Y)\) against
\[
 \frac{g(t,u)}{7tuv^2}\,dt\,du\,dv .
\]

## Where the original lower estimate vanishes

Use \(.185\le t<.220,\ .150\le u<t,\ .050\le v<.100\) and \(H_0\le D=t+u+3v\). At \((.210,.175,.074)\) one has \(g=1,\ H=.605,\ D=.607,\ J_*=.611875\). The earlier estimate is zero even with both preceding placements. The new estimate is positive throughout a neighborhood.

No original descendant is credited here, since its first odd parent must be active. The second placement deduction in v3 requires \(t+4u\ge.98\). The first can occur on part of the present domain. Charge the entire hypothetical \(f(s_V)\) even where v3 did not use it. Then the additional integrand before the density is at least
\[
 f\big(s_{\max(D,V,J_*)}\big)-f\big(s_{\max(D,V)}\big).
\]
This pointwise comparison allows us to retain the previous integral on its whole domain even when a new boundary crosses a cell used for an earlier average.

Let \(i,j,k\) be lower indices on a grid of denominator \(N\), and \(b=i+j+k\). Scale levels by \(8N\). Test inactivity at the lower corner. This suffices since \(H_0-D\) is nonincreasing in each variable, including where conditional candidates cease to be eligible. An upper bound for \(8NV\) is
\[
 P=\max\{\min(U(i+k),8N-16j),\min(U(j+k),8N-16i)\},
\]
where \(U(x)=\min(4(N+x+2),8N-12x)\). Let \(l(x)\) be the minimum of the endpoint values of \(8NT(z/N)\) on \(x\le z\le x+2\), a lower bound by concavity. Take
\[
 L=\min(l(j+k),8(N-i-j-2),5N-3(i+1-j)),\qquad
 R=\max(P,8(i+j+3k+5)).
\]
These bound \(8NJ_*\) below and \(8N\max(D,V)\) above. Keep only \(L>R\). At scale \(M=200000\) use
\[
 a=\max\left(2M,\left\lceil\frac{M(P-8b)}{8k}\right\rceil\right),
 \qquad d=\left\lfloor\frac{M(L-R)}{8(k+1)}\right\rfloor .
\]
A nonpositive numerator can be ignored in the maximum. The starting argument \(\max(2,s_V)\) is at most \(a/M\), and the increment is at least \(d/M\).

## Where the original lower estimate is positive

Use \(.160\le t<.200,\ .100\le u<t,\ .035\le v<\min(u,.110)\). Test \(H_0>D\) at the upper corner. Take \(P=R\) equal to the old upper bound on \(8NH_0\) from [v4, Part II](https://github.com/zeykmz/research-factory-papers/blob/0e39d3bcdc3b871466acaebb09dca0c693baf374/papers/twin-prime-bounds/v4/trade/trade.md). It uses every candidate eligible at the lower corner and bounds each affine piece separately above. Increase \(L\) to the maximum of its previous value and
\[
 \min(l(i+k),8N-16(j+1)),\qquad
 \min(l(j+k),8N-16(i+1)).
\]
With the same formulas \(a/M\) bounds \(s_{H_0}\) above and \(d/M\) bounds the increment to \(s_{\max(V,J_*)}\) below when \(L>P\). This time the earlier descendants must be withdrawn.

## Common quadrature

Concavity and monotonicity on \([2,\infty)\) justify evaluating the increment at the larger starting argument with the smaller step. Ignore \(a\ge12M\). With \(Q=10^{13}\) and table entries \(f_j\) approximating \(Qf(j/M)\), use
\[
 A=\max(0,f_{\min(12M,a+d)}-f_a-4000).
\]
This retains the old two-entry allowance. Integrate \(1/v^2\) exactly and use the adverse endpoints for \(1/t,1/u\). The contribution rounded down at scale \(10^{18}\) is
\[
 \left\lfloor \frac{10^5NgA}{7(i+1)(j+1)k(k+1)(1+1_{i=j})}\right\rfloor .
\]
The tied triangle accounts for the last factor in the denominator. In these calculations \(j>k\) and all weight cuts are aligned. For \(N\le16000\) all denominator products fit signed 64 bits using \(i,j<.22N,\ k<.11N\). The scaled numerators use signed 128 bits and are below \(10^{24}\). The total before deductions is less than \(10^{18}\) by the original third correction bound since each level is at most \(5/8\).

| Inactive domain | Cells with positive table difference | Lower numerator |
|---|---:|---:|
| \(t<.2\) | 4893776 | 75653049713765 |
| \(t\ge.2\) | 3232690 | 30008589632127 |
| Total at \(N=16000\) | 8126466 | **105661639345892** |

The coarser results are checks only. The rational calculation at denominator 1000 recovers both totals on that grid and every active sum grouped by cubes of side \(1/200\).

## Withdrawing competing estimates

Use the v4 choice between a direct third estimate and its descendants on the active domain. On a cube \(b\) of side \(1/800\), let \(A_b\) be the sum of the new direct lower bounds at \(N=16000\) and \(Z_b\) the v4 fifth-term deduction. For a set of cubes \(S\), the net deduction over v3 is
\[
 \sum_{b\in S} A_b+\sum_{b\notin S}Z_b
 -\sum_{e:\ I_e\cap S\ne\varnothing}c_e.
\]
Here \(c_e\) is a whole v3 moment contribution at depths four through seven and \(I_e\) is the set of cubes its first three coordinates meet away from boundaries. Only eligible fine cells inside a selected cube change the third estimate. Even if a cube straddles the plane \(t+4u=.98\), the portion at or above that plane keeps its v3 decision. This procedure removes every affected average, even when the new deduction occupies only part of a cube. The fifth-term credit is dropped throughout chosen cubes. Small last factors and depths beyond seven require \(t\ge.2\). They cannot overlap an active replacement, and on the inactive domain their prerequisite \(H_0>D\) fails.

We rerun the v3 contributions on all 187 relevant blocks of side \(1/200\). Each old first coordinate index \(i\) on mesh \(1/n\) meets the indices from \(\lfloor800i/n\rfloor\) through \(\lfloor(800i+799)/n\rfloor\), and similarly for the next two. Thus the charged sets are contained within one block. We use the v4 encoding and minimum cut, and also price the explicit set without the solver. A separate program recomputes the 748 block sums on the test grid of denominator 200.

| Item | Integer at scale \(10^{18}\) |
|---|---:|
| Direct on 2585 of 6780 eligible cubes | 460882569543162 |
| Retained fifth terms | 46599307909421 |
| Withdrawn at depth 4 | 323756814584192 |
| Withdrawn at depth 5 | 48318478130918 |
| Withdrawn at depth 6 | 7578436460609 |
| Withdrawn at depth 7 | 919333128028 |
| Net deduction over v3 | **126908815148836** |
| Corresponding v4 deduction replaced | 103213397696283 |
| Further reduction from this choice | **23695417452553** |

The independent witness reads only the finer fifth-term grid, which alone gives the stated retained credit. The solver may take either fifth-term bound in each unselected cube. Their resulting totals agree.

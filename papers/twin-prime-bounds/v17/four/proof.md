# A four-factor alternative to the longer continuation

This estimate concerns the same \(L_2\) and depends on the signed reduction, the split sieve and the placement lemma in v14/compact. It only needs the two principal integrals there and the upper bound for the deficit mass, with a payment for shifted products as in Part II of v16. The ordinary continuation grids of that paper and its predecessors play no role.

Write the first three exponents as \(x\ge y\ge v\), put \(s=x+y+v\), and use \(G=(w(x)+w(y)-1)_+\). Restrict to \(v\ge.005,\ v<.120,\ x<.250,\ G>0\). Denote the original third level by \(H\). It is the maximum of
\[
 T(x),\quad T(x+y),\quad T(s),\quad \min((5-3v)/8,1-2y)
\]
together with \(T(x+v)\) if \(x+v+2y<T(x+v)\), and \(T(y+v)\) if \(y+v+2x<T(y+v)\). Here \(T(a)=\min((1+a)/2,1-3a/2)\).

## Two disjoint cases

Given a nonempty selection in an ordered list, let \(a\) be its sum and let \(m\) be the maximum of the square tests on the unselected positions through the last selected one. Thus for remaining entries \(b_i\) in that initial segment, \(m=\max_i(\sum_{k<i} b_k+2b_i)\), zero for an empty list. Use
\[
 D=\min(T(a),1-m).
\]
Whenever \(D>H\), the prescribed-factor lemma permits a level arbitrarily close to \(D\) if all square tests hold on the prefix and subsequent sieve support.

* Where \(H\le s+2v\), the old third ordinate is zero. Let \(V\) be the best available value of \(D\) on the triple. If \(V>s+2v\), use the corresponding lower estimate on the third term and stop. The square tests for the first two entries already hold since \(H\ge T(x)\) and the positive pair support has \(x+2y<T(x)\). The third test follows from the new strict inequality. The same assignment extends to the split lower sieve since its first square test follows from \(2v<V-s\) and later ones follow from the cubic tests and order. The additional integral has integrand \(Gf((V-s)/v)/(xyv^2)\). Use zero if that ordinate is inactive.
* Where \(H>s+2v\), keep the third level unchanged and introduce a fourth exponent \(.005\le z<v\) by the least-prime identity on the cofactor. Estimate the boundary at the old level and the positive child at \(U=\max(H,D)\), maximizing over the four positions. The fourth square test follows from \(s+2z<H\). The subsequent upper support satisfies all square tests. The additional integral has integrand
\[
 \frac{G}{xyvz^2}
 \left[F((H-s-z)/z)-F((U-s-z)/z)\right].
\]
Indeed for fixed \(d=H-s>2v\), the identity for the model is
\[
 \frac{f(d/v)}v=\frac{f(d/.005)}{.005}
       -\int_{.005}^v F((d-z)/z)\frac{dz}{z^2}.
\]
The boundary term therefore cancels. The arithmetic sum over the fourth prime is positive in the upper count, so a smaller upper estimate improves the final bound.

The two gains use different thirds. There are no children of a newly active triple in the first case, and there are no fifth terms anywhere. The signed estimates apply after splitting into finitely many affine pieces and exhausting compact interiors with a fixed designation on each. Restriction to any cells below just discards nonnegative integrals.

## Directed estimates on cells

Let \(t,u,k,l\) be the lower indices on the mesh \(1/N\) of \(x,y,v,z\), respectively. Levels are integers in units \(1/(8N)\). On a selection whose sum ranges from \(a/N\) to \(b/N\), take
\[
 T_{\rm lo}=\min(4(N+a),8N-12b),\qquad
 T_{\rm hi}=\min(5N,4(N+b),8N-12a).
\]
Bound \(D\) below by also taking the minimum with \(8N-8m_{\rm hi}\), where the maximum is formed on the upper corners in index units. For a fourth child the choices are every selection using the last entry and the eligible earlier ones from the triple. Among selections ending at the third or earlier entry, \(\{1\},\{1,2\},\{1,2,3\}\) can be omitted from both searches since their levels are already bounded by \(H\).

Let \(P\) bound the old level above by the upper estimates on the unconditional choices and the low corner of the special minimum. For an old conditional selection, include it if the low corner satisfies \(8(a+m_{\rm lo})<T_N(a)\), with \(T_N(a)=8NT(a/N)\). This test is necessary since the two eligibility tests are increasing in both sums on their left sides after rearrangement. Use the smaller of \(T_{\rm hi}\) and \(8N-8m_{\rm lo}\), valid since eligibility and \(2T(A)\le 1+A\) imply \(T(A)<1-m\).

For the inactive branch require \(P\le8(t+u+3k)\) and \(u>k\). For activity take the value of \(H\) at the high corner, using only conditional selections eligible there. Require this value to exceed \(8(t+u+3k+5)\). Each candidate minus the activity threshold is nonincreasing as any of the three coordinates increases, and high-corner eligibility persists everywhere. The criterion is therefore sufficient. Only use \(k>l\) in this second branch.

For a cell write \(r=k\) or \(l\) for the terminal index and \(s_0\) for the sum of the other indices. Let \(V_0\) be the greatest lower estimate for a new selection. At the third coordinate the start is 2 and the increment may be taken as
\[
 \frac{(V_0-\max(P,8(t+u+3k+5)))_+}{8(k+1)}.
\]
The maximum inside is the activity threshold by the inactivity test. At the fourth coordinate use the upper start and lower increment
\[
 \max(1,(P-8s_0)/(8l)-1),\quad
 \frac{(V_0-P)_+}{8(l+1)}.
\]
This uses the actual \(H\) as the start and does not insert a change at three. Skip starts of at least 12. For \(f\) on \([2,\infty)\) and \(-F\) on \([1,\infty)\), monotonicity and concavity give a lower gain by rounding the start up and the increment down to the \(1/200000\) mesh. Cap the end at 12, subtract 50 units from the ordinate increase at scale \(10^{12}\) and take the nonnegative part \(q\). Use the 25-unit allowance from the compact proof. The fourth loop can skip \(P=5N\) and all \(l\) with \(104l\le P-8s_0\) by these same tests.

For the \(p\) earlier indices \(i_1,\ldots,i_p\) with multiplicities \(m_j\), the reciprocal measure on their box is bounded below by \(\prod_j(1/m_j!)\prod_i 2/(2i+1)\). Indeed each reciprocal integral exceeds its midpoint lower bound and tied indices contribute by symmetry. The last coordinate contributes \(N/(r(r+1))\), exactly, since its interval does not overlap an earlier one. Take \(g=10^5G\). The integer accumulated at scale \(10^{18}2^{30}\) is
\[
 \left\lfloor
 \frac{2^{30}\cdot 10gN 2^p q}
 {r(r+1)\prod_i(2i+1)\prod_j m_j!}
 \right\rfloor .
\]
Round the two column totals down separately by \(2^{30}\) within each leading pair of .005 bins. Heights are constant on each such bin. Empty or zero rows need no payment.

The limits \(N\le8000,\ p\le3,\ q\le2\cdot10^{12}\) give a cell numerator below \(2^{108}\) and a denominator below \(2^{66}\) since all indices are below 2000. The running totals are checked below \(2^{121}\) after every addition, leaving ample room for the next cell in signed 128 bits. Products before multiplication by the terminal denominator use at most \(6\cdot4000^3\). Conversion after dividing by \(2^{30}\) is range checked, as are the sums of the row values. The only large scaled arguments have numerators below \(8\cdot8000\cdot200000\) in signed 64 bits.

## Reproducing the four-factor estimate

At denominator 4800 the active contribution is 13199559612721789 units and that from previously inactive triples is 367649360905544. The leading grid has 755 positive rows. The sum of the contributions is 13567208973627333. We use the independent third correction with denominator 20000, so that even the larger horizontal grid of denominator 60000 is unnecessary.

| Contribution | Signed integer in units of \(10^{-18}\) |
|:--|--:|
| Principal integral | 3049112845227181922 |
| Third correction | 49915822729226402 |
| Original switched payment | 93766215481725695 |
| Boundary allowance | 1 |
| Single extraction or direct price | −2463565713407567 |
| Active fourth gain | −13199559612721789 |
| Newly active third gain | −367649360905544 |
| Upper bound | **3176764108751099120** |

All three negative terms are rounded in the direction of smaller absolute value. The first negative term takes the better product price per section. The two others concern the signed principal expansion, on disjoint third regions. No terms of order five or higher in this expansion are needed. Products with five prime factors still occur in the separate calculation of the deficit.

The extraction script isolated.py copies just the principal proof data, both implementations of the single extraction on products, and the present four-factor estimates into an empty directory. Its ordinary mode reconstructs the upper integer. Use its full mode to recompute the principal, mass and third price, and to compare both product implementations and the two fourth-level implementations, all starting with the weight file. Assertions are required.

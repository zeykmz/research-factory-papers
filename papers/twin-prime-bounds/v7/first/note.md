# Choosing a placement after the first tail exponent is known

This deduction is additive over the **full** second inactive lower sum of v6. It applies to the counting upper bound with the same sieve and normalisation as v6. It does not give a positive lower bound for the count.

## Support and earlier credit

Use the logarithmic exponents of the three ordered prescribed factors. Restrict to
\[
 .180\le t<.230,\qquad .095\le u<.150,\qquad .075\le v<\min(u,.110).
\]
Put \(T(s)=\min((1+s)/2,1-3s/2),\ \sigma=t+u+v,\ D=\sigma+2v\), and impose
\[
 D\ge\max\left((1+t)/2,1-2t,(5-3v)/8,1-3(t+v)/2\right).
\]
Then \(D\ge3/5\) and \(t+4u<.98\). Both \(H_0\) and \(V\) of v6 are at most \(D\). Indeed \(T(t)=(1+t)/2\), and \(T(t+v),T(t+u),T(\sigma)\le1-3(t+v)/2\). The term involving \(T(u+v)\) in \(V\) is capped by \(1-2t\). In \(H_0\) it is eligible only if \(T(u+v)>u+v+2t\), implying \(T(u+v)<1-2t\) by \(2T(s)\le1+s\). The remaining term is bounded by \((5-3v)/8\).

Consequently no original descendant has positive credit here. The v3 level contributes zero. The active correction, the first inactive correction with \(u\ge.150\), and the separate region \(t+4u\ge.98\) are disjoint from this support. Up to null boundaries only the second inactive choice of v6 has to be paid for. Define
\[
 Y=\max\left(D,\frac{17+6v}{29},\frac{7+6u}{13},1-2(u+v)\right),
\]
\[
 J_+=\min\left(1-t-2v,\frac{7+3(t+u)}{13},
 \frac{5-3(u-v)}8,\frac{11-6t+6u}{17},\frac{8+3t}{14},\frac58\right).
\]

## Upper limit on the earlier tests

At total \(J\) use the limiting endpoints
\[
 L=2J-1,\quad U=(2-2J)/3,\quad R=J-U,\quad S=J-L,\quad w=U-L=S-R.
\]
For three assigned loads \(x,y,z\) and scale \(0\le a\le1/3\), feasibility means
\[
 x\le a,\qquad y\le U,\qquad z\le S-a,\qquad a+y+z\le J .
\]
The v6 repeated-factor tests require some one of the upper residuals
\[
 a-x,\quad U-y,\quad S-a-z
\]
to lie in \([pv,(p+1)w]\) for a nonnegative integer \(p\), including the closing tests at \(p=0\). Narrowing to \(L+\epsilon,U-\epsilon\) only restricts this condition. Each residual decreases by zero or \(\epsilon\), while the right endpoint decreases by \(2(p+1)\epsilon\). Feasibility also becomes more restrictive.

Suppose \(Y<J\le5/8\). Take \(a=S/2\). We have \(S/2<t\), \(L>t\), \(U<t+v\), and \(u+v>S/2\). Thus group two must contain \(t\) alone and the other factors must split across groups one and three. The three residuals in some order are
\[
 S/2-u,\qquad U-t,\qquad S/2-v.
\]
The first two are strictly between \(w\) and \(v\), using \(R-S/2=(13J-7)/6>u\). The last is strictly between \(2w\) and \(2v\), using \(29J>17+6v\) and \(S<.4<6v\). No residual passes, even allowing all \(p\). Consequently the earlier tests cannot cover the whole scale interval for any such \(J\). A level above \(5/8\) has \(L>U\). In particular \(Y\) bounds any successful level of the second inactive sum, regardless of its grid or search order.

## Placement at a higher level

Let \(Y<J<J_+\). The following inequalities hold strictly.
\[
 \begin{gathered}
 J>3/5,\quad R>1/3,\quad S>1/3,\quad L>t,\quad U<t+v,\quad 0<w<v,\\
 2t>S>t+2v,\qquad 2v>u,\qquad R>t+v,\\
 R-t-u<w,\qquad u-v<w,\qquad S/2-u<w+U-t,\qquad L-t<w .
 \end{gathered}
\]
Here \(R>t+v\) follows also from \(R-L=S/3>v\) before narrowing. The last four inequalities follow respectively from entries two through five of \(J_+\). Narrow \(L,U\) to \(L+\epsilon,U-\epsilon\) and update \(R,S,w\) accordingly, keeping all these displayed strict tests valid. In what follows the letters denote the narrowed quantities.

The tail is nonincreasing with exponents at most \(v\). After any assigned prefix the unused total capacity is at least twice the next exponent, by the ordinary square tests. As in v6, a feasible assignment suffices if
\[
 y\ge L,\qquad\text{or}\qquad z\ge R-a,\qquad\text{or}\qquad a-x\le w .
\]
In the first two cases close the indicated group at its actual load. Feasibility gives compatible capacities and the other two groups fit the suffix by the square tests. In the last case, while \(m=L-y>0\) and \(n=R-a-z>0\), the separate allowances \(m+w,n+w\) sum to at least the unused total \(a-x+m+n+w\). One allowance fits the next factor. This preserves joint feasibility since each allowance is at most \(m+n+w\). Iterate until closure or exhaustion. If no factor remains, feasibility alone gives compatible capacities.

### Outer scales

For a subset sum \(p\) use
\[
 F(p)=[p,p+w],\qquad C(p)=[R-p,S-p]
\]
intersected with \([0,S]\). For \(F(p)\) assign \(x=p\), put the largest remaining factor into group two and the rest into group three. For \(C(p)\) reverse the roles of groups one and three. For the sums \(0,v,u,t,t+v,t+u\) used below, the sum of the first and third loads is at most \(t+v<R\) unless \(p=t+u\), when the other of those groups is empty. Thus \(x\le a,\ z\le S-a\) in both constructions. Since \(y\le t<L\), feasibility follows. The first interval gives \(a-x\le w\) and the second gives \(z\ge R-a\).

The following intervals cover \([0,S-t]\) in a chain.
\[
 F(0),\quad C(t+u),\quad C(t+v),\quad F(v),\quad F(u),\quad C(t).
\]
Indeed \(S-t-u>0\) and \(R-t-u<w\). The two consecutive reflected intervals overlap since \(u-v<w\). The second reaches past \(v\) since \(S-t>2v\), and starts before \(v+w\) since \(R-t-v<w+u-v<2w<v+w\). The two consecutive forward intervals overlap by \(u-v<w\). Finally \(R-t<u+w\) and \(S-t>u\). Reflection about \(S/2\) interchanges the two interval types and covers \([t,S]\).

### Middle scales

Suppose \(S-t<a<t\), so both \(a\) and \(S-a\) exceed \(2v>u\). Use the actual first exponent \(q\) of the tail.

* If the tail is empty or \(q\le w\), take \(x=v,y=t,z=u\). This is feasible. If neither flexible group closes immediately, put each successive factor into group two until it reaches \(L\) or the tail ends. Each step fits since it is at most \(w\) and the two positive deficits give joint allowance \(m+n+w\). After closure the two open groups suffice.
* If \(w<q\le U-t\), close group two at \(t+q\in[L,U]\) since \(L-t<w\). The other two groups have combined capacity at least \(R\). Put \(u\), then \(v\), in these groups by the square tests, using \(2u<1/3<R\) and \(u+2v<J-t-v<R\). The latter follows from \(J>D\) and \(U<t+v\). After these placements the remaining capacity is exactly \(J-\sigma-q\), as required for the suffix.
* If \(q>U-t\), set \(b=\min(a,S-a)\). Choose the largest \(r\in\{u,v\}\) with \(r+q\le b\), possible since \(b>2v\). Then \(0\le b-r-q\le w\). For \(r=u\) this follows from \(S/2-u<w+U-t\). For \(r=v\) use \(b<u+q\) and \(u-v<w\). Put \(t\) in group two and \(r,q\) together in the group corresponding to \(b\), putting the other prescribed factor in the remaining group. Both outside loads fit their separate maxima and \(y=t<L\) gives joint feasibility. We have \(a-x\le w\) when \(b=a\), or \(z\ge R-a\) when \(b=S-a\). This assigns the suffix by the closing rule.

The split at \(U-t\) is after narrowing. Neither the construction nor its margins require a uniform placement as \(q\) varies. On compact interior boxes choose a fixed \(J\) strictly between the levels and a fixed sufficiently small \(\epsilon>0\). Freeze the sieve tail level slightly below \(J-\sup\sigma\) on sufficiently small boxes, so the square tests hold for both tail supports. At scale \(a=\log_X N-\delta\), \(0<\delta<\epsilon/4\) in the v6 range, the second capacity \(B\) satisfies \(2J-B\le1-\epsilon\) and \(2J+3B\le2-3\epsilon\). The true scale costs \(2\delta\) in these tests. Choose the slot partition on one representative tuple including the tail and freeze it on the relative box, as in v5 Part VIII and v6. The power margins absorb the variations of the products and the small-prime divisor. Exhaustion by compact boxes and refinement recover the limiting level. This uses the analytic inputs of v6 without a new distribution estimate.

## Directed lower sum

Charge the full hypothetical earlier level \(Y\), even where it was unavailable. On \(J_+>Y\) the further deduction is at least the integral of
\[
 \frac{g}{7tuv^2}\left[f\left(\frac{J_+-\sigma}{v}\right)
                       -f\left(\frac{Y-\sigma}{v}\right)\right],
 \qquad g=4-1_{t\ge.2}-1_{u\ge.125}.
\]
Here \(f(2+x)=2\log(1+x)/(2+x)\) over the required range. Outside the positive region retain the earlier choices. The upper limit proved above is pointwise, so it covers the earlier lower sums on overlapping cells even for nonmatching meshes. No sum over different meshes is taken.

Use cells with lower indices \(i,j,k\) and denominator \(N\) divisible by 1000. Skip \(j=k\) and test the four support inequalities at the lower corner since every difference increases in each variable. Let \(b=i+j+3k\). Write \(y\) for the largest corner value of \(Y\) and \(h\) for the smallest corner value of \(J_+\). Maxima of affine forms and minima of affine forms, respectively, give these extrema. The program uses integer units of \(1/(358904N)\) for both. It breaks the inner loop when \(D_{\max}=(b+5)/N\) already reaches a nonincreasing upper constraint on \(h\).

For \(h>y\) put \(F=10^9\) and
\[
 A=\left\lceil F\frac{Ny-b}{k}\right\rceil,\qquad
 B=\left\lfloor F\frac{N(h-y)}{k+1}\right\rfloor .
\]
Thus \(A/F\) bounds the starting offset \((Y-D)/v\) above and \(B/F\) bounds the increment below. Their sum is at most \((5/8-3/5)/.075+1/F<1/2\). For \(0\le x\le1/2\),
\[
 f'(2+x)\ge\frac{4(1-x)}{(2+x)^2}\ge1-2x
\]
by \(\log(1+x)\le x\) and multiplication by \((2+x)^2\). Integrating the last decreasing affine lower bound over the first \(B/F\) of the increment gives at least \(B(F-2A-B)/F^2\). Integrate \(v^{-2}\) exactly and take \(t,u\) at their upper endpoints in the denominator. The cell numerator in units of \(10^{-18}\) is
\[
 \left\lfloor\frac{gNB(F-2A-B)}{7(i+1)(j+1)k(k+1)}\right\rfloor .
\]
With \(N\le128000\) the products for the directed rounding and the last fraction are below \(10^{25}\), within signed 128-bit range. Totals fit signed 64 bits since the unscaled integral is bounded above by \(.05\cdot.055\cdot.035\cdot4/(7\cdot.18\cdot.095\cdot.075^2)<1\), using \(f\le1\) here.

| \(N=128000\) | Positive cell numerators | Sum |
|---|---:|---:|
| \(t<.2\) | 406583682 | 12881576834471 |
| \(t\ge.2\) | 1080430455 | 24111187090325 |
| Combined | 1487014137 | **36992763924796** |

At the original weights this gives **0.000036992763924796**. For the present calculation the next part replaces this value by a reweighted sum over the same fine grid. The raw rows in first.txt give the grid denominator, side (0 below .2), positive cell count and numerator. From this directory run the following commands for the independent checks and full replay.

~~~sh
python3 verify.py
OMP_NUM_THREADS=4 python3 verify.py --full
~~~

The Python implementation independently tests all eight corners with rational arithmetic at \(N=1000\). For \((t,u,v)=(.201,.116,.095)\), \(J=.608\) it also tests the old obstruction at \(S/2\), then enumerates assignments at \(\epsilon=.0001\) for \(q=j/30000,\ 0\le j\le2850\). Merging the resulting intervals tests all real scales at each sampled exponent. This diagnostic supplements the proof for arbitrary \(q\).

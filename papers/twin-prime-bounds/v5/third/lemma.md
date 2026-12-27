# Exact coverage by three prescribed factors and two free groups

Suppose
\[
 0<v<u<t<1/4,\qquad v<1/8,\qquad u<1/5,\qquad t+4u<1.
\]
Write \(\sigma=t+u+v\), \(T(z)=\min((1+z)/2,1-3z/2)\), and define
\[
 H=\max\left\{
 T(t),T(t+u),T(\sigma),
 \min((5-3v)/8,1-2u),
 \min(T(t+v),1-2u),\min(T(u+v),1-2t)
 \right\}.
\]
The old conditional candidates at \(t+v\) and \(u+v\) are included in this maximum whenever they qualify. The implication follows from \(2T(z)\le1+z\). If \(T(z)>z+2b\), then \(2b<T(z)-z\le1-T(z)\).

**Proposition.** Fix \(J>\max(H,\sigma+2v)\). For each \(a\in[0,1/3]\), ask for nonnegative capacities \((a,B,C)\) of total \(J\) satisfying
\[
 2a+B+2C\le1,\qquad 2a+5B+2C\le2.
\]
Each of \(t,u,v\) must be assigned as a whole to one group, with no capacity exceeded. The assignment must fill at least one of groups two and three exactly. Choices may depend on \(a\). Such assignments exist for every \(a\) if and only if
\[
 J\le J_*:=\min\left\{T(u+v),\ 1-t-u,\ \frac{5-3(t-u)}8\right\}.
\]
Necessity concerns the specified assignment rule. A construction using a different rule need not obey this upper limit.

## Necessity

Put
\[
 L=2J-1,\qquad U=\frac{2-2J}{3},\qquad
 R=J-U,\qquad S=J-L=1-J,\qquad
 w=U-L=S-R=\frac{5-8J}{3}.
\]
The two tests amount to \(L\le B\le U\), or equivalently \(R\le a+C\le S\). Thus \(w\ge0\) and \(J\le5/8\). Since \(J>T(t)=(1+t)/2\),
\[
 L>t,\qquad R-t>R-L=S/3\ge1/8>v.
 \tag{1}
\]
A subset sum \(p\) belongs to \([L,U]\) precisely when \(T(p)\ge J\). If group three is filled by a subset of sum \(p\), its possible scales are contained in
\[
 I_p=[R-p,S-p].
 \tag{2}
\]
This interval has width \(w\). We use it as a necessary condition without assuming all remaining assignments work.

First, \(S\ge2u\). Otherwise, for \(a<u\) sufficiently close to \(u\), neither \(t\) nor \(u\) fits in group one. Their sum exceeds \(S>U\), so one must be in group three, giving \(a+C\ge a+u>S\). Consequently \(J\le1-2u\). The strict inequalities against the fourth and fifth entries of \(H\) give
\[
 J>(5-3v)/8,\qquad J>T(t+v).
\]
Hence \(w<v\). By (1), the singles and the empty subset cannot fill group two. The sums \(t+u,\sigma,t+v\) are excluded by \(J>H\) and the last display. The sole remaining possibility for filling group two is \(u+v\).

Suppose \(u+v\notin[L,U]\). Group three must then be filled at every scale. At \(a=0\), (1) leaves only \(p=\sigma\) or \(p=t+u\). If \(\sigma\in[R,S]\), the right endpoint \(S-\sigma\) belongs to \([0,w]\), and the next possible interval starts at \(R-t-u=S-\sigma+v-w>S-\sigma\). There is a gap in \([0,1/3]\), since \(w<v<1/8\). Therefore \(t+u\in[R,S]\). This implies
\[
 u>R-L=S/3,\qquad 3v<J-(t+u)\le U .
\]
In either of the two possible cases one has \(u-v>w\). Indeed,
\[
 \begin{aligned}
 u+v<L&\implies u-v>2S/3-L=U-L=w,\\
 u+v>U&\implies u-v>U-2v>v>w .
 \end{aligned}
\]
Now \(S-t-u\in[0,w]\) and every candidate below \(t+u\) is at most \(t+v\). Their intervals start no earlier than \(R-t-v>S-t-u\). Larger candidates have already ended. This gives another gap, proving \(u+v\in[L,U]\), equivalently \(J\le T(u+v)\).

Since \(J>\min(T(u+v),1-2t)\), we have \(S<2t\). At every \(a<t\) we have \(C\ge u\). In fact, if group two is filled, it contains \(u,v\), so \(t\) must be in group three. If group three is filled, its sum satisfies \(C\ge R-a>v\) by (1), forcing \(C\ge u\). Taking \(a\uparrow t\) gives \(S\ge t+u\).

Finally, for \(S-t<a<t\) one has \(C\le S-a<t\). Here group two cannot be filled, since that would put \(t\) in group three. Group three is therefore filled by a subset of sum at most \(u\), because \(u+v\ge L>t\). Thus \(R\le a+u\). Taking \(a\downarrow S-t\) gives \(w=S-R\ge t-u\). This proves the three required upper bounds.

## Sufficiency

Assume \(J\le J_*\). Then \(u+v\in[L,U]\), \(S\ge t+u\), \(w\ge t-u\), and (1) holds. Again \(S<2t\) by the last entry of \(H\). Since \(S<2t<2L\), we obtain \(J>3/5\), hence \(R=(5J-2)/3>1/3\). Put \(d=J-\sigma\). The needed ordering is
\[
 v<R-t\le d\le S-t<t<1/3,\qquad
 R-u\le S-t,\qquad t\le S-u.
\]
The middle bounds on \(d\) follow by subtracting \(u+v\in[L,U]\) from \(J-t\). Use the following assignments, computing the unspecified capacity from the total \(J\). An empty entry denotes a group with no prescribed factor.

| Scale | Fixed capacity | Group one | Group two | Group three |
|---|---|---|---|---|
| \(0\le a\le d\) | \(B=u+v\) | empty | \(u,v\) | \(t\) |
| \(d\le a\le S-t\) | \(C=t\) | \(v\) | \(u\) | \(t\) |
| \(S-t\le a\le t\) | \(C=u\) | \(v\) | \(t\) | \(u\) |
| \(t\le a\le1/3\) | \(B=u+v\) | \(t\) | \(u,v\) | empty |

In the first row \(C\ge t\), and in the last row \(C\ge R-1/3>0\). In the middle rows \(a\ge R-t>v\) and \(R\le a+C\le S\), so \(B\ge L>t\). Thus every row works, including shared endpoints.

## Strict margins for the convolution estimate

Work on a compact box where \(\max(H,\sigma+2v)<J<J_*\) with fixed positive margins. Choose a constant \(J\) there, subdividing as necessary. The first two rows overlap for \(R-t\le a\le d\). Switch between them at \((R-t+d)/2\) instead of \(d\). In the first and last rows the spare capacity in group three is then at least \((U-u-v)/2\) and \(R-1/3\), respectively. In the middle rows the spare capacity in group two is at least \(L-t\). These three lower bounds are uniformly positive.

Reduce that spare capacity by a fixed \(\lambda>0\) below all three bounds and below the margin in \(J-\sigma-2v\). The total becomes \(J-\lambda\), and each scale expression decreases by at least \(\lambda\). The exactly filled group remains closed. The two other groups have combined residual capacity \(J-\lambda-\sigma\). For each ordered tail prime of exponent \(z\), the remaining capacity sum is at least \(2z\) by the tail square conditions at that reduced level, so one of those groups accepts the prime. This applies to both large-prime supports used in the split lower sieve.

For \(X^{2\delta}\le N\le X^{1/3+\delta}\) put \(a=\log_X N-\delta\). The first capacity gives \(d_1\le NX^{-\delta}\), and replacing \(a\) by \(\log_X N\) in the other two tests costs \(2\delta\). Taking \(0<\delta<\lambda/4\) gives all three power margins in [Pascadi, (5.3)](https://arxiv.org/pdf/2505.00653v2). The usual relative prime boxes, a representative assignment in each box at fixed \(N\), and the smaller small-prime cutoff then give (4.15). The equality of a prescribed sum with a capacity is used only to produce the representative factorization. It need not be imposed as a restriction on the separated convolution sequences. The limiting endpoint follows from interior exhaustion before removing the fixed losses.

For example, \((t,u,v)=(.210,.175,.070)\) gives \(H=.605\), \(\sigma+2v=.595\), and \(J_*=.611875\). The seven-unit pair weight here is \(g=1\). All three comparisons needed for a gain hold with positive margins on an open neighborhood.

## Finite diagnostic

Run `python3 -B check_lemma.py 240`. This checks prime exponents on the grid of denominator 240, with levels of denominator 1920 above the strict threshold through one step past \(5/8\). For each triple it enumerates all 27 assignments. If their three loads are \((x,y,z)\), filling group two requires \(B=y\) and gives the interval \([x,J-y-z]\) when the tests hold. Filling group three requires \(C=z\) and gives
\[
 \left[\max\left(x,\frac{5J-2}{3}-z\right),
       \min(J-y-z,1-J-z)\right].
\]
Taking the union checks every real scale \(a\) for each grid input. Among 23,197 triples with at least one tested level, all 376,162 decisions agreed with the formula, including 2,805 feasible inputs and 268 feasible endpoints \(J=J_*\). The real-variable proof above is independent of this check.

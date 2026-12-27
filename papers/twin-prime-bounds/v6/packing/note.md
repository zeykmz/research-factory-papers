# Delaying the choice of a closed group

The previous three-factor rule fixes one of two groups before packing the tail. We now permit a third option, in which the first group has little unused capacity. This gives two improved levels and a converse for the new rule on a substantial part of the inactive domain.

## A packing rule

Use logarithmic capacities \((a,B,C)\) of total \(J\). Allow the second capacity to vary in an interval \([L,U]\), put \(R=J-U,\ S=J-L,\ w=U-L\), and take \(0\le L\le U\). Let \((x,y,z)\) be the sums of the prescribed factors assigned to the three groups. Require
\[
 x\le a,\qquad y\le U,\qquad z\le S-a,\qquad a+y+z\le J .
\]
The last condition includes the unused part of group one. It is necessary for any choice of capacities. Require also at least one of
\[
 y\ge L,\qquad z\ge R-a,\qquad a-x\le w .
\]
Every tail whose successive exponents \(q\) obey the ordinary square tests can be assigned. Here the square test means that the remaining total capacity, after all preceding assignments, is at least \(2q\).

Indeed if \(y\ge L\), set \(B=y\) and close group two. If \(z\ge R-a\), one may instead set \(C=z\) and close group three. In either case the other two groups together have enough unused capacity for one of them to accept the next factor. Repeat until the tail ends.

Otherwise put \(m=L-y>0,\ n=R-a-z>0,\ A=a-x\le w\). The remaining capacity is \(A+m+n+w\). The two largest separate allowances for the next factor in groups two and three are \(m+w\) and \(n+w\). Their sum is at least the remaining capacity. Thus one allowance is at least \(q\). Assign the factor to that group only. The four feasibility inequalities persist, since \(q\le m+w\) or \(q\le n+w\) also gives \(q\le m+n+w=J-a-y-z\). Recheck the closing conditions after updating the loads. Until a group closes, \(A\) stays fixed, so the argument repeats. If the tail ends without closure, any \(B\in[L,U]\) works. In particular an empty tail causes no problem. The terminal capacities certify the entire assignment simultaneously.

## Two levels for a triple

Assume \(0<v<u<t<1/4,\ v<1/8,\ u<1/5,\ t+4u<1\). Write \(\sigma=t+u+v,\ D=\sigma+2v\) and \(T(p)=\min((1+p)/2,1-3p/2)\). Let \(H\) be the maximum of the original third level \(H_0\) and the two placements of v3, as in v5, Part II. Equivalently its candidates are
\[
 T(t),\ T(t+u),\ T(\sigma),\ \min((5-3v)/8,1-2u),
 \min(T(t+v),1-2u),\ \min(T(u+v),1-2t).
\]
Define
\[
 J_1=\min\{T(u+v),1-2u,(5-3(t-u))/8\},
\]
\[
 J_2=\min\{T(u+v),1-t-u,(7+6u)/13\}.
\]
**Proposition.** Let \(J>\max(H,D)\). Apply the packing rule with
\[
 L=2J-1,\qquad U=(2-2J)/3,\qquad R=J-U,\qquad S=1-J,\qquad w=(5-8J)/3.
\]
Every \(a\in[0,1/3]\) admits an assignment if \(J\le\max(J_1,J_2)\). The converse holds when \(u\ge S/3\) and \(\sigma>S\). In particular the converse holds on the inactive region \(H_0\le D\) with \(t\ge.180,\ u\ge.145\). This is a statement about the specified rule only.

**Construction.** In either alternative \(u+v\in[L,U]\) and \(S\ge2u\). Since \(J>H\), it follows that \(S<2t,\ L>t,\ w<v\). We have \(J\le5/8\) and \(S<2L\), hence \(J>3/5\) and \(R>1/3\). Put \(d=J-\sigma\). Then
\[
 v<R-t\le d\le S-t<t,
\]
because \(R-t>R-L=S/3\ge1/8\). The following table gives allowable loads. Intersect each scale interval with \([0,1/3]\).

| Scale | \(x\) | \(y\) | \(z\) | Sufficient test |
|---|---:|---:|---:|---|
| \([0,d]\) | 0 | \(u+v\) | \(t\) | close group two |
| \([R-t,S-t]\) | \(v\) | \(u\) | \(t\) | close group three |
| \([R-u,S-u]\) | \(v\) | \(t\) | \(u\) | close group three |
| \([u,u+w]\cap[0,t]\) | \(u\) | \(t\) | \(v\) | \(a-x\le w\) |
| \([t,1/3]\) | \(t\) | \(u+v\) | 0 | close group two |

In the middle closing rows \(a>v\) and the second capacity is at least \(L>t\). In the fourth row \(S-a\ge S-t>v\), and \(d>2v>w\) gives \(a+y+z<J\). In the last row the third capacity is at least \(R-1/3>0\).

The first two rows cover through \(S-t\). When \(J\le J_1\), we have \(t-u\le w\). The third row begins by \(S-t\) and ends at \(S-u\ge u\), while the fourth reaches \(t\). When \(J\le J_2\), we have \(u\le S-t\) and \(R-u\le u+w\), since the latter inequality is \(13J\le7+6u\). Now the fourth row bridges to the third row, which reaches \(t\). This proves sufficiency.

## Uniform power margins

Work inside a compact box with a constant \(J\) strictly between \(\max(H,D)\) and the chosen \(J_i\). Subdivide as needed. Retain the preceding scale intervals, except that the transition from the first to the second row is made at \((R-t+d)/2\). In the first and last rows the third capacity has spare room at least \((U-u-v)/2\) and \(R-1/3\), respectively. In the two rows closing group three the second capacity has spare room at least \(L-t\). For the remaining row \(J-a-y-z\ge d-w>0\).

Choose a fixed \(\lambda>0\) below these four uniform lower bounds and below \(J-D\). Use the packing rule at the reduced total \(J'=J-\lambda\) with the interval
\[
 [L',U']=[L-\lambda,U].
\]
Then \(R'=R-\lambda,\ S'=S,\ w'=w+\lambda\). In the rows closing a group the other capacity decreases by \(\lambda\) and remains sufficient. In the fourth row the four feasibility tests still hold and the third option remains valid. This reduction uses the spare room of the displayed assignments. A decrease in total level need not preserve an arbitrary assignment having \(a+y+z=J\).

Use the ordered tail square tests at \(J'\), or at a smaller common level throughout each box. Both tail supports of the split lower sieve meet these tests. For the resulting capacities
\[
 2a+B+2C=2J'-B\le1-\lambda,\qquad
 2a+5B+2C=2J'+3B\le2-2\lambda .
\]
For \(X^{2\delta}\le N\le X^{1/3+\delta}\), take \(a=\log_X N-\delta\), with \(0<\delta<\lambda/4\). The first group has size at most \(NX^{-\delta}\), and replacing \(a\) by \(\log_X N\) costs \(2\delta\) in both tests. As in v5, Parts II and VIII, the assignment may depend on the entire representative tuple, including its tail, at fixed \(N\). Freeze the resulting slot partition on each relative prime box. The power margins absorb the variation of the products and the smaller small-prime divisor. No test on which group would close first at another tuple is retained in the convolution. This supplies the strict estimates needed in [Pascadi, (4.15)](https://arxiv.org/pdf/2505.00653v2). Interior exhaustion gives the limiting level.

## Converse on the stated region

Coverage implies \(J\le5/8\). Also \(S\ge2u\), since just below scale \(u\) neither of \(t,u\) fits in group one. If \(S<2u\) their sum exceeds \(U\), and placing either in group three forces \(a+z>S\). Consequently \(J>H\) implies \(w<v\) and \(J>T(t+v)\). We also have \(L>t\) and \(R-t>S/3>v\).

Suppose \(u+v\notin[L,U]\). No subset can fill group two, because the singletons are below \(L\) and \(J>T(p)\) excludes the other sums \(p=t+v,t+u,\sigma\). We claim
\[
 S/3-v>w,\qquad u-v>w .
\]
For \(u+v<L\) both follow from \(u\ge S/3\) and \(2S/3-L=w\). For \(u+v>U\) use \(J>D>2U+v\), giving \(v<J-2U=S/3-w\). Therefore
\[
 \max(w,S-t-u)<\min(v,R-t-v),
\]
using also \(\sigma>S\). At a scale strictly between these bounds one must have \(x=0\), ruling out the third option. To close group three requires \(t+v<R-a\le z\le S-a<t+u\), impossible for a subset sum. Thus \(u+v\in[L,U]\).

Now \(S<2t\) follows from \(J>H\). For \(S-t<a<t\), group two cannot close, since that would assign \(u,v\) to group two and force \(t\) into group three, whose capacity is less than \(t\). Closing group three requires \(v<R-a\le z\le S-a<t\), hence \(z=u\) because \(u+v\ge L>t\). The flexible option requires \(x=u\), since \(a>S-t=R-t+w>v+w\) and \(a<t\). The open interval must therefore be covered by
\[
 [R-u,S-u]\ \cup\ [u,u+w].
\]
If \(t-u\le w\) we have \(J\le J_1\). Otherwise \(R-u>S-t\) and \(u+w<t\), so coverage forces \(u\le S-t\) and \(u+w\ge R-u\). This gives \(J\le J_2\).

For the claimed inactive region, \(S<(1-t)/2\) gives \(u>S/3\), and \(D\ge H_0\ge(1+t)/2\) gives \(\sigma\ge(1+5t+4u)/6>(1-t)/2\) since \(2t+u>1/2\).

At \((t,u,v)=(.201,.175,.075)\) the original level is .6005, the activity threshold is .601 and the v5 maximum is .61525. The second new level is \(8.05/13\), exceeding .6192. All needed inequalities for a gain are strict in a neighborhood and the pair weight there is one.

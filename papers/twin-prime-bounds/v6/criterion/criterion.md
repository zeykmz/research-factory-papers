# A finite formula for allowing spare capacity in the first group

Use the hypotheses and notation of the three-factor proposition in v5. In particular
\[
  0<v<u<t<1/4,\quad v<1/8,\quad t+4u<1,\quad
  J>\max(H_0,V,t+u+3v).
\]
Here \(H_0\) includes \(T(t),T(t+u),T(\sigma),\min((5-3v)/8,1-2u)\), \(\sigma=t+u+v\), and \(V=\max(\min(T(t+v),1-2u),\min(T(u+v),1-2t))\). Set
\[
 L=2J-1,\quad U=(2-2J)/3,\quad R=J-U,\quad S=J-L,\quad w=U-L.
\]
For each \(0\le a\le1/3\), assign the three factors to groups with loads \((x,y,z)\). Require
\[
 x\le a,\quad y\le U,\quad z\le S-a,\quad a+y+z\le J.
\]
Accept the assignment whenever at least one of
\[
 y\ge L,\qquad a+z\ge R,\qquad a-x\le w
\]
holds. The last alternative is new. It lets the second and third groups consume the ordered tail until one can be closed.

## The criterion

Put
\[
 P(d)=(5-3d)/8,\quad M(s)=(7+3s)/13.
\]
Write the sorted subset sums, including multiplicities, as
\[
 (x_0,\ldots,x_7)=(0,v,u,\min(t,u+v),\max(t,u+v),t+v,t+u,\sigma).
\]
Adjoin \(x_8=1\) and set \(d_i=x_{i+1}-x_i\) for \(0\le i<8\). Define
\[
 K_0=\min_{0\le i\le j<8}
  \max\left(P(d_i),P(d_j),M(x_i+x_j),1-x_{i+1}-x_{j+1}\right),
\]
\[
 K_1=\min\left(T(u+v),\max\left(P(t-u),\min(1-t-u,M(2u))\right)\right).
\]
The new rule works for every scale if and only if
\[
 J\le K=\min(5/8,1-2u,\max(K_0,K_1)).
\]
The criterion concerns this particular rule. The terms in \(K_0\) use only 36 pairs and affine functions.

## Reduction to intervals

Feasibility requires \(J\le5/8\) and \(S\ge2u\). Indeed with \(a\) just below \(u\) neither large factor fits in the first group. If \(2u>S>U\), they cannot both fit in the second, and the third has capacity at most \(S-a<u\). Consequently
\[
 L>t,\qquad R-t>R-L=S/3\ge1/8>v,\qquad w<v,\qquad J>T(t+v).
\]
The last two follow from \(J>\max(H_0,V)\) and \(J\le1-2u\). In particular \(J-\sigma>2v>w\).

For the moment omit the alternative \(y\ge L\). On \([0,S]\) the other two alternatives cover precisely
\[
 \bigcup_{p\in\{x_0,\ldots,x_7\}}
  \left([p,p+w]\ \cup\ [R-p,S-p]\right)
  \quad\text{intersected with }[0,S].
\]
Containment in this union follows by taking \(p=x\) or \(p=z\). For the converse, on \([p,p+w]\) set \(x=p\) and put the largest remaining factor, if any, in group two. Then \(y\le t<L\) and \(a+y+z\le\sigma+w<J\). For \(p=0,v,u,t,u+v,t+v\) we have \(p+z\le t+v<R\), so \(a+z\le S\). For \(p=t+u,\sigma\) the third group is empty. On \([R-p,S-p]\) set \(z=p\) and again put the largest remaining factor, if any, in group two. Then \(a+y+z\le S+y<J\). For a sum of at least two factors we have \(x=0\), while for the other sums \(p+x\le t+v<R\). Thus \(x\le a\).

This union is invariant under reflection about \(S/2\). Since \(1/3<S<1/2\), covering \([0,1/3]\) is equivalent to covering \([0,S]\). The forward intervals \([x_i,x_i+w]\) leave gaps \((x_i+w,x_{i+1})\) if \(d_i>w\), where the sentinel 1 lies above \(S\). A gap and the reflection of a gap intersect exactly when
\[
 d_i>w,\quad d_j>w,\quad x_i+x_j+2w<S,\quad x_{i+1}+x_{j+1}>S .
\]
An intersection necessarily lies in \([0,S]\). In terms of \(J\) these four strict inequalities say it exceeds all four entries of the maximum defining \(K_0\). This proves that the two alternatives alone suffice exactly for \(J\le K_0\).

## When the second group can be closed

The only possible subset sum in \([L,U]\) is \(u+v\), since singles are below \(L\) and the other sums have \(T(p)<J\). Suppose \(J\le T(u+v)\). We then have \(S<2t\) by the bound on \(V\), and \(u+v\ge L>t\). Assigning \(y=u+v\) supplies the intervals \([0,J-\sigma]\) and \([t,J-u-v]\). The former reaches \(R-t\) and the latter reaches \(R\). The reflected intervals with \(p=t,0\) therefore complete the coverage up to \(S-t\) and from \(t\) onward, respectively.

In the open interval \((S-t,t)\) the only possible forward interval is \([u,u+w]\) since \(v+w<S-t\) and \(u+v>t\). By symmetry the only other possibility is \([R-u,S-u]\). The two must overlap, which requires \(2w\ge S-2u\) as \(S\ge2u\) already. The leftmost endpoint must be at most \(S-t\), equivalently \(S\ge t+u\) or \(w\ge t-u\). By reflection these conditions suffice as well. If \(w\ge t-u\), overlap follows from \(S<2t\). Rewriting the resulting alternatives gives exactly \(J\le K_1\). This proves the criterion.

## Strict losses

On a compact interior box take a constant level \(J\) strictly below \(K\) with fixed gaps to all the lower thresholds. Use the same total \(J\) but shrink the interval for \(B\) from \([L,U]\) to \([L+\epsilon,U-\epsilon]\). Thus \(R\) increases by \(\epsilon\), \(S\) decreases by \(\epsilon\), and \(w\) decreases by \(2\epsilon\). All required inequalities in the proof above persist for sufficiently small fixed \(\epsilon>0\). In particular, if \(J<K_0\), every gap pair has at least one obstruction to intersection holding strictly, and if \(J<K_1\) the second group can be closed with strict membership in its interval. The argument uses \(S>2u\) strictly and \(R-t>v\), which persist as well. Compactness gives a uniform choice after finite subdivision. The resulting tests for the two nontrivial scale exponents lose at least \(\epsilon\) and \(3\epsilon\), before replacing \(a\) by the true scale as in v5. No loss of tail capacity beyond the initial strict choice of \(J\) is needed.

## Exact grid diagnostic

Run the following from this directory.

~~~sh
g++ -O3 -std=c++17 coverage.cpp -o coverage
./coverage 400
~~~

The code enumerates the 27 assignments and forms their exact intervals independently of the criterion. Sorting and merging checks every real scale. The exponents are multiples of \(1/N\). Levels are multiples of \(1/(8N)\) above \(\max(H_0,V,t+u+3v)\) up to \(5/8\). The arithmetic uses units of \(1/(24N)\). In the formula it suffices to floor \(M\) to those units because the tested levels are integral in them. All positive pair weights are included. Only triples admitting at least one level to test are counted. The active and inactive rows use the original criterion \(H_0>t+u+3v\) or its complement. The suffixes in and out split at the respective integration regions of v5, with the strict lower first-coordinate cut \(t>.160\) in the active case. The old and additional counts concern successful levels. The columns for triples count whether any level succeeded under the old rule and whether any level improved on it, so those two columns may overlap. The next two columns split the added successes by whether \(T(u+v)\ge J\). The maximum increment is measured in units of \(1/(8N)\). All level decisions for both rules agree with their respective formulas.

## Separate check of the regional converse


For the two simpler levels of Part II, run `python3 -B ../packing/check.py 240` from the criterion directory. For each tested triple and level the script enumerates all 27 assignments and checks their intervals by an exact union over all real scales. It tests levels of denominator 1920 above the stated threshold through 5/8, adding the exact predicted endpoint when eligible. The regional formula supplied 5,822 positive decisions among 353,159 tests, including 3,017 beyond the v5 rule. In the 75,526 cases inside the converse domain the two decisions always agreed. Outside that domain the packing rule succeeded in 7,725 additional cases, which are accounted for by the more general criterion above.

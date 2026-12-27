# Using large tail factors to reach a closing condition

Use the same feasibility requirements on the assigned loads \((x,y,z)\) as in the delayed closing rule. The tail is nonincreasing, its exponents are at most \(v\), and the remaining total at each step is at least twice the next exponent. Write
\[
 A=a-x,\qquad m=L-y,\qquad n=R-a-z,\qquad w=U-L=S-R.
\]
The earlier options are \(A\le w\), \(m\le0\) or \(n\le0\). Suppose none holds. The following additional tests are sufficient. It suffices that one test hold for one positive integer \(p\).
\[
 pv\le A\le(p+1)w,\qquad
 pv-w\le m\le pw,\qquad
 pv-w\le n\le pw .
\]

**Proof.** If the next exponent is at most \(w\), all future exponents are as well. Put them into group two until its load reaches \(L\), then close it at its actual load. Each such step fits because the load before addition is below \(L\) and the new load is at most \(L+w=U\). The combined capacity of groups two and three also suffices since their unused sum before this step is \(m+n+w\), with both deficits positive. After closing, any remaining tail fits in the two open groups by the square tests. If the tail ends before closure, every \(B\in[L,U]\) works.

While the next exponent exceeds \(w\), put it into the group of the successful test. Stop at the first earlier closing condition or after \(p\) such factors, whichever comes first. For group one the available room is at least \(pv\). For group two it is \(m+w\ge pv\), computed at the outset. No joint obstruction arises because the other deficit remains positive and the two unused capacities together exceed this separate allowance. The same reasoning applies to group three. Thus all steps up to stopping are feasible. If \(p\) large factors are reached their sum exceeds \(pw\). The first residual is now at most \(w\), or the chosen flexible group has reached its lower endpoint. These are the earlier closing conditions. If the tail becomes small sooner use the preceding paragraph. This proves the assertion for both tail supports.

For grid implementations replace \(v\) by its upper endpoint \(v_+\), writing subscripts \(-,+\) for coordinatewise bounds on each load. Restrict each scale interval to \(x_+\le a\le\min(J-(y+z)_+,S-z_+)\), with \(y_+\le U\). The first test supplies
\[
 [x_++pv_+,\ x_-+(p+1)w].
\]
The second applies on the whole permitted interval if \(y_-\ge L-pw\) and \(y_+\le U-pv_+\). The third supplies
\[
 [R-z_- -pw,\ S-z_+-pv_+].
\]
The formulas also give the previous options at \(p=0\). A computational cap on \(p\) merely discards possible assignments. Each test with \(p>0\) requires \(pv_+\le(p+1)w\).

These statements apply unchanged to an artificially narrowed interval \([L,U]\). At total \(J\), if \(L=2J-1+\epsilon\) and \(U=(2-2J)/3-\epsilon\), the scale exponents at \(a\) are at most \(1-\epsilon\) and \(2-3\epsilon\). This gives strict margins without changing the total after choosing a scale. Pick \(a=\log_X N-\delta\) with \(0<\delta<\epsilon/4\). All choices, including those depending on the actual tail, are made once on a representative tuple and frozen on its relative box as in the earlier rule.

## A strict gain

Take \((t,u,v)=(.201,.109,.097)\), \(J=.604\). Here the original third level is .6005 and its activity threshold is .601. The v5 additional test is bounded by \((5-3(t-u))/8=.5905\). Even the delayed closing rule at \(p=0\) fails at \(a=.200\) before narrowing. Indeed \([L,U]=[.208,.264]\), \([R-a,S-a]=[.140,.196]\), and \([a-w,a]=[.144,.200]\). None contains a subset sum of the three exponents.

With \(p\le1\), narrow by \(\epsilon=.0001\). Use letters A, B, C for groups one through three. The three letters list the assignments of \(t,u,v\) in order. The intervals in the table are contained in the eligible intervals and cover every scale.

| Scale | Assignment | Test |
|---|---|---|
| \([0,.055]\) | BCC | \(A\le w\) |
| \([.043,.0978]\) | CBC | \(n\le0\) |
| \([.097,.152]\) | BCA | \(A\le w\) |
| \([.140,.1948]\) | CBA | \(n\le0\) |
| \([.194,.208]\) | BCA | \(v\le A\le2w\) |
| \([.201,.256]\) | ABC | \(A\le w\) |
| \([.244,.2988]\) | ABC | \(n\le0\) |
| \([.298,1/3]\) | ABA | \(A\le w\) |

The fourth row covers up to \(S-t=.1949\) and the fifth starts at \(2v=.194\). The strict overlaps persist under small perturbations, as do all exclusions at \(a=.200\). The pair weight is 3. Thus this is a positive volume improvement over the earlier rule. The example is illustrative and gives no separate additive credit outside the integrated choice.

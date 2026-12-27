# Continuing the direct and chord estimates

These calculations use the same profiles as the terminal subtraction in version 16. The analytic comparison below allows the profiles omitted by its direct-level gate. Prices are in \(10^{-12}\) units before the section multiplier. The coarse and full variants refer to the same integral.

## Which alternatives can be continued

Fix the labelled section. Write \(P\) for the v13 regional price before the old terminal saving \(B\), \(C\) for the nonnegative part of the v13 direct credit and \(L\) for the best nonnegative v13 chord credit. The previous price is
\[
 Q=\max(P+B,C,L).
\]
All entries are lower bounds on the saving relative to the common cap. Only the first of these entries already includes \(B\). Put \(c=1/5,\ b_*=5/24\). For \(.600<Z\le5/8\) one has the identity
\[
 \frac{2}{Z}=\frac{F(Z/c)}c-\int_c^{b_*} f(Z/t-1)\frac{dt}{t^2}.
\]
Indeed \(F(Z/t)/t\) has derivative \(-f(Z/t-1)/t^2\) and \(Z/b_*\le3\).

For a known admissible subproduct of exponent \(n\), \(Z\le d(n)\), first sift the shift through \(c\) at level \(Z\). The capacities \((n,Z-n,0)\) admit the ordered upper tail at the limiting level. Subtract those composite shifts whose least exponent lies in \([c,b_*]\). A factor in this interval cannot exhaust a shift of exponent tending to one. This gives the right side of the identity as a valid starting comparison under the same localization and distribution inputs. The estimate remains valid if the level for the subtraction is raised from \(Z\) to any available \(J'\ge Z\). On an interval where \(J'\le3t\) the model term for that subtraction is zero. A new estimate there must still include the full cost above \(m\).

For the guaranteed direct level \(Z=D>.600\), the existing choice \(J\) for each terminal band already satisfies \(J\ge D\). Hence a uniform new gain \(G\) from the terminal proof applies to this entire direct comparison. The zero direct price at \(D=.600\) requires no such argument because \(P+B\ge0\).

For a chord use the pointwise level \(Z=d(n)\). Put
\[
 J'(n)=\max(J,d(n)),\qquad U=\max(J,d_*),\qquad
 d_*=\max_{\ell/1000\le z\le h/1000}d(z).
\]
The maximum \(d_*\) is the greater endpoint value, or \(5/8\) if the interval contains \(3/8\). The level \(J'(n)\) is realizable using one of the previous assignments or the subproduct defining the chord. The winner and the designation are fixed on each piece before applying the signed localization. One can use different designations on different terms of the Buchstab identity. All required tails for a given term use its own fixed designation. The cuts for the new maximum add finitely many affine faces. When \(J'\) is supplied by \(d(n)\), the two free groups of \((n,J'-n,0)\) accept \(t\) and then \(u\) on \(u<m'=\min(t,(J'-t)/2)\), by \(2t<J'\) and \(t+2u<J'\). The lower term at \(\beta\) has \(2\beta<J'-t\). The same fixed placement admits the remaining support by the square tests.

For this chord, compute a uniform lower gain \(G_*\) by changing only the **left price of the improvement** to the one for \(U\). Leave the active intervals, allowed \(q\) ranges and explicit excess cost at the original \(J\). This direction matters. Since \(J\le J'\le U\), one has \(m'\ge m\), so every priced improvement remains inside the new comparison range. At fixed child level, raising the inherited level decreases its upper ordinate and hence decreases the possible saving. The positive difference evaluated at \(U\) is a lower bound regardless of whether \(U\) itself is available everywhere. The cost above \(m'\) can only decrease. The same reasoning applies to the averaged improvement in boost.md with its positive multiplier. Therefore \(0\le G_*\le G\). On a band omitted for lack of an excess-cost placement, keep the direct lower estimate where positive, and zero elsewhere.

## Why the old chord average survives

Let \(k_*=3.231367129212\). The function
\[
 q(z)=k_*-\frac2{d(z)}
\]
is concave on the permitted range. This follows by composing the concave \(d\) with the increasing concave function \(u\mapsto k_*-2/u\). The two vertex credits \(c_\ell,c_h\) are the floors of \(10^{12}q\) at \(\ell/1000,h/1000\). Thus each endpoint is rounded toward a smaller credit, and their interpolant bounds the actual credit from below throughout. Only chords with two nonnegative endpoints are admitted.

For a subset of size \(m\) and index sum \(a\), write \(z=(a+\sum_{i\in S}x_i)/1000\) and \(\theta=(1000z-\ell)/(h-\ell)\). On the full labelled section, exchangeability gives
\[
 E\theta=\frac{r(a-\ell)+jm}{r(h-\ell)}.
\]
Write \(w=\prod_i(k_i+x_i)^{-1}\), \(w_0=\prod_i(k_i+j/r)^{-1}\). Jensen gives \(Ew\ge w_0\). Each factor of \(w/w_0\) is at least \(1-(1-j/r)/121\), so \(w\ge w_0(121-r+j)/121\) pointwise. Apply the former bound to the lesser endpoint plus the uniform new gain \(G_*\). Apply the latter bound to the nonnegative excess over the lesser endpoint. This preserves the old v13 chord price after its own downward division and adds \(G_*\) in full. A tie among the largest old chord integers permits selection of the one with the smallest \(d_*\). No assumption that the integrated chord price holds at every point is needed.

## Combining the alternatives

Let \(T\) be a separate lower bound for the original terminal integral at \(J\), uniform across the section. It is enough to use \(f(J/t-1)\ge4t(J-3t)/(J-t)^2\) at the two active endpoints in each band. This follows from the first positive term of the inverse hyperbolic tangent series. Round both down in \(10^{-12}\) units, average them and multiply by the reciprocal length of the active interval \([a,\min(b,J/3)]\), rounding down again. The chord in the variable \(1/t\) is valid by concavity of \(f\). This yields \(T\) regardless of the rounding of the old value \(B\). Since \(P\ge0\), the same regional comparison with the new terminal estimate gives at least both \(P+B+G\) and \(T+G\).

Consequently a new price is at least
\[
 \max(P+B+G,\ T+G,\ C+G,\ L+G_*).
\]
For \(Q=\max(P+B,C,L)\), the difference is at least
\[
 \boxed{\max\{G_*,\ G-(L-\max(T,C))_+\}.}
\]
If the old maximum comes from either of the first two ordinary alternatives, the improvement is at least \(G\). Otherwise subtract \(L\) from the last display. When \(L\le\max(T,C)\), no recomputation at \(U\) is needed. The section multiplier is positive, and \(\lfloor x+y\rfloor\ge\lfloor x\rfloor+\lfloor y\rfloor\) permits the final separate flooring of this improvement.

A weaker test, recovered.cpp, uses only the regional continuation. Its price increment is \((G-(\max(C,L)-T)_+)_+\). It retains every earlier gated increment. The robust.cpp version implements the boxed comparison.

## A negative control

Use \(r=4,j=1,k=(120,245,280,354)\) with v9 deficit 1607. The pair of the first two labels has \(\ell=365,h=366\). Its rounded endpoint credits are 349358614 and 3478168592. The v13 integrated chord price 1874976702 exceeds the actual unrounded credit at the left endpoint, so it cannot be used as a pointwise lower bound. At the right endpoint the inherited level is \(37176/60000\). In the child bin \(q=121\), the guaranteed level using label 245 is also \(37176/60000\) and gives zero improvement there. Using the old \(J=37140/60000\) to assert a uniform improvement would instead give 1105389 units at scale \(10^{10}\). Strict failures persist just inside these faces by continuity. The corrected comparison uses \(U=37176/60000\) and gives zero in the bin.

## Relaxed placements

The relaxed.cpp experiment permits a two-label subproduct in \([.209,.390]\) as the designated label for the .600 fallback. The same two-group argument applies because \(u<5/24<.209\) and the final free capacity is positive. For child levels strictly between .600 and .605, let \([\ell,h]\) be the available subproduct interval in thousandths and use the child option only if
\[
 \ell\ge209\quad\text{or}\quad
 60000K-60(h+q+1)\ge12500 .
\]
In the first case the first group holds \(t\). In the second case the second group holds \(t\). Both use the third group for \(u\). At equality use the strict interior \(t<5/24\). The new upper limit for \(\ell\) is 362, since \(h+q+1\ge400\) when \(\ell\ge363\). The common option with \(t+u\) in the second group also works at every \(K>.600\) by the free-capacity argument in note.md. No other changes of the intervals or rounding are used.

## Computed amounts

| Method | Positive payments | Active part | Total |
|---|---:|---:|---:|
| Earlier full | 3610334 | 14955093354690 | 25442486429212 |
| Averaged bands | 3610334 | 15202254905254 | 26779241588336 |
| Averaged with relaxed placements, old gate | 3610334 | 15204492664899 | 26907885433377 |
| Regional recovery | 4394763 | 15758963469699 | 27344697698987 |
| Direct and chord continuation | 6640325 | 16062581229225 | 27651010861417 |
| Continuation with relaxed placements | 6640325 | 16064818988870 | 27779847309803 |

All totals are alternatives, in units of \(10^{-18}\). The active amount is included in each total. Do not add any two rows. The verification script audit_robust.py checks exact rational chord endpoints and interior samples for 331 parameter choices, the negative control, all relaxed placement entries, the abstract ledger inequality and the order of saved row amounts.

## Second traversal

The program reference.cpp visits indices in descending order with the largest index on the outside. It computes the full deficit at each leaf, enumerates the proper subsets by bit counts and independently computes the rounded chord as a weighted interpolation plus a common part. For each child bin it retains the largest available level before pricing it with signed 64-bit ordinates. It computes the corrected increment as
\[
 \max(S+G,L+G_*)-\max(S,L),\qquad S=\max(C,T).
\]
The two formulas are equal since \(G\ge G_*\). It generates the section volume numerator by the finite alternating sum \(\sum_{i=0}^j(-1)^i\binom{r}{i}(j-i)^{r-1}\). Every output row agrees byte for byte with robust.cpp and relaxed.cpp on the respective versions, including the active subtotals. The second program recalculates the sieve tables by adding each adjacent pair, while the first assembles endpoint and interior parts separately.

Run the following commands in this directory.

~~~sh
python3 -B audit_robust.py
bash next.sh --reference
bash next.sh
bash next.sh --ubsan
~~~

The second command checks both later tables with the descending traversal. The third also rebuilds the five ascending variants. The final command reruns these comparisons with undefined-behaviour instrumentation. No later price changes the definition of the original pilot or full tables.

## Third implementation and replacement in the ledger

The file upgrade.cpp uses the recursive enumeration of v16. At each node it computes all admissible endpoint prices explicitly, records the greatest integrated chord saving and takes the least peak among ties. It processes the contribution for the original left level once. If the chord exceeds both the direct credit and the auxiliary terminal lower bound, it also computes the contribution with the left level raised to the peak of that chord where necessary. The second pass changes neither the range of child bins nor the cost on the missing interval. Thus the program implements the two terms of the maximum above. Active subtotals are diagnostics from the same comparison with fewer terms.

The lower price for the auxiliary terminal integral uses numerator \(4\cdot 10^{12} A(L-3A)_+\) at a band endpoint \(A\) and denominator \((L-A)^2\), where \(L\) is the level scaled by 60000. The program first converts that product to signed 128 bits. For a cut within the band the right ordinate is zero. The reciprocal length uses the actual cut. In the chord rule each endpoint is in absolute value below \(3\cdot10^{12}\) since \(d(n)\ge.6\) on the indicated intervals. The weight denominator before interpolation is at most \(121\cdot10\). Even a difference of \(6\cdot10^{12}\) multiplied by \(121\cdot10\) fits signed 64 bits. The averaged benefit uses a numerator below \(2^{78}\), and the averaged penalty uses a numerator below \(2^{78}\). In fact the difference of the two positive-part squares is at most \(2\cdot1500\cdot30\). The total per section is below \(1.5\cdot10^{12}\) from 165 prices below two billion with the 1.061 multiplier and reciprocal-band factors at most \(100/1200\), over 50 bands. With \(z\le4\cdot10^5\), volume numerator at most 11 and \(r^r\le3125\), the scaled section numerator is below \(10^{32}\). Running sums are checked before conversion.

The comparison uses nonnegative payments with a separate downward floor on each section, as in v16. The old terminal deduction was already charged on its restricted set. Restore 25442486429212, remove 27779847309803 and retain the previous eighth step in full. The net change is therefore 2337360880591 units of \(10^{-18}\). No rounding residue is recycled.

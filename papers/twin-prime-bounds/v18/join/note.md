# Joint review of the two switched deductions

The first stopping rule and the terminal subtraction can be used together under the signed transfer hypotheses. They give a stronger price when the alternatives are compared again after continuation. This review concerns only these replacements, conditional on the earlier distribution estimate, mass bounds and numerical inputs.

## Dependence on the sieve tail

A label subset chosen separately for each arithmetic input and modulus could invalidate the signed estimate. The adaptive proof avoids such weights. First freeze the free coordinates and the cutoff as in the split sieve. For each branch and each fixed length \(\ell\) of the large tail, split the tail coordinates into disjoint half-open boxes of side at most \(\delta/(100(1+\ell))\), including the outer faces once. On a nonempty box take one representative and fix **both** its subset and its assignment. Existence at a limiting free point follows by shrinking a strict tail and taking a subsequence of the finitely many choices. The transfer margin lost is at most
\[
 (7j+4r)\eta+7\ell\delta/(100(1+\ell))+o(1)<\delta .
\]
At fixed split parameter there are finitely many boxes. Each adds only modulus cuts. Neither the small divisor nor a test of a congruence enters the choice. The discrepancy kernel with its principal part is unchanged by regrouping the labels. Sum over disjoint boxes before replacing the main term by the product integral. The lower calculation needs both split supports, and the ordered square tests used in the cover follow for both.

For the mixed rule the levels in thousandths are 604, 609, 614 and 619. Their largest outer sum limit is 396, so retaining subset endpoints only through 400 suffices. Throughout the changed bins \(40\le i\le199\), \(3(i+1)<J\) and the old fallback is at most 600. Lowering \(J\) by \(e\) and taking the first capacity loss \(e/16\) keeps the reserved unit of slack. The width increases by at least \(13e/6\), exceeding the third capacity increase \(13e/16\). A saturated residual still permits the rest of the list by the independent capacity lemma. If the next prime is short, all remaining entries are short as well.

**Guard failure test.** For \(k=(137,192,248,422),\ j=1\), the deficit is 14952. At \(J=614\), \(i=68\), every integer bin \(q\le i\) passes the incorrect test using only one bin for \(t+s\). For \(t=68.8, s=68.6\) the upper cube test is strict but \(t,s,t+s\) are all outside the cover. Checking bin \(i+q+1\) as well rejects this certificate. The implementation passes all 640 comparisons for this section.

## Which bound is replaced

On each first hundredth band compare the sum of the retained pair prices with the saving for a **whole** first stop. Its charge sums the least eligible directed charges by thousandth, including the earlier choices. This removes all descendants on a replaced band. Write \(P'\ge P\) for the resulting and former regional credits. The first subtraction uses least exponent below \(1/5\). The terminal subtraction uses composite shifts surviving to \(1/5\), with least exponent through \(5/24\). Further expansions may use overlapping modulus ranges without identifying these two parent terms. Their signed identities are separate.

Retain the notation of v17/prices/robust.md. Write \(X=P+B\), \(Y=P'+B\), \(R=\max(C,T)\), and let \(L\) be the integrated chord credit. The old and revised mixed prices are \(Q=\max(X,C,L)\) and \(Q'=\max(Y,C,L)\). The regional, auxiliary terminal and direct comparisons admit the uniform gain \(G\). The chord admits only its guarded gain \(G_*\le G\), with the peak of the chosen chord used for the left ordinate. No pointwise claim follows from its integrated price. Thus one may use
\[
 M=\max(Y+G,R+G,L+G_*).
\]
A zero direct fallback needs no placement since \(Y\ge0\). If \(L\le R\), setting the unused guard equal to \(G\) cannot change this maximum. The function
\[
 D(x)=\max(x+G,L+G_*)-\max(x,L)
     =\max(G_*,G-(L-x)_+)
\]
is nondecreasing. At \(x=\max(Y,R)\) the subtracted maximum is at least \(Q'\). Hence \(M\ge Q'+D(R)\). The old terminal increment \(E=D(R)\) survives even if the winning alternative changes.

For the positive v13 section multiplier \(a\), replace \(\lfloor aQ\rfloor+\lfloor aE\rfloor\) by \(\lfloor aM\rfloor\) once. Adding the raw first saving to the old payment could fail. For example \((X,Y,C,L,T,G,G_*)=(1,3,0,10,0,8,1)\) gives \(M=11\) while \(Q+E+Y-X=13\). This is an algebraic control. On the actual table the outer maximum absorbs none of the first saving.

## Integer audit

The two calculations use different profile traversals, subset, charge and terminal routines but share earlier inputs. The first eight columns agree on all 710 rows and 8,650,910 profiles. The second checks \(T\le B\) throughout. Indeed the fallback \(36000+5i\) gives zero terminal ordinate on band \(i\), and the old endpoint formula retains an extra nonnegative term. The last three columns of join.txt split the improvement beyond the revised mixed and terminal prices and count profiles with any first saving absorbed.

| Quantity summed over profiles | Units of \(10^{-18}\) |
|---|---:|
| Old mixed payment | 351565064050404 |
| Revised mixed payment | 351620658892647 |
| v17 terminal increment | 27779847309803 |
| Gain from flooring the revised mixed and terminal prices together | 3315170 |
| Further gain from comparing continued alternatives | 269224933042 |
| Joint payment | 379669734450662 |
| Net change against the old mixed and v17 terminal payments | 324823090455 |

For \(k=(120,135,259,485), j=1\) the separate payments are 3384160 and 38653, while the joined payment is 3445816. This difference of 23003 comes entirely from retaining \(Y+G\).

Run test.py for the controls. For the complete audit pass the folder containing slots and sector3.log through sector7.log to join.py and cross.py in turn. Pass --v18 with the v18 directory when working outside the released tree. The first program also accepts --values pointing to mixed/output.txt. The second compares against join.txt. The compiler warning in the renamed v8 main concerns an unused function.

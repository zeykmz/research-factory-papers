# Pricing a first extraction by covering its next prime

This note concerns the separate first-extraction calculation. The price changes on its product sections do not add to any extended deduction. The exterior weight, section volumes, direct alternative, initial cutoff and endpoint formula are as in the first-extraction note in v16. We use the adaptive form of localization. The choice of a designated label subset may depend on the actual sieve tail after expansion. Fix both this label subset and its modulus assignment on each separated box before applying the distribution estimate.

## Capacity test on continuous tails

Use units of one thousandth throughout this section. Let \(J\) be one of \(599,604,609,614,619\), and put
\[
 L=2J-1000,\quad U=\left\lfloor(2000-2J)/3\right\rfloor,\quad
 S=1000-J,\quad w=U-L.
\]
The prescribed prime has exponent \(t\) in the closed bin \([i,i+1]\), \(40\le i\le208\). Only bins with \(3i<J\) can contribute at this level. Use the lower sieve with residual \(J-t\) where \(3t<J\). On the remaining part of a bin this level gives zero. Both the upper and lower tail supports satisfy the ordered square tests including the prescribed prime.

For a nonempty proper label subset let \([l,h]\) be the enclosure of its sum \(n\) from the whole labelled section, with endpoints given in the first-extraction note. Keep it only if \(h\le S\). Consider the union \(\mathcal A\) of the following closed intervals, discarding reversed intervals,
\[
 [0,w],\quad [L,U],\qquad
 [h-w,l-1],\quad [S-l-w,S-h]
\]
where the last two are taken over the retained subsets. The smallest label is an available subset, since its upper bound is at most 251.

The test accepts the whole bin if \([i,i+1]\subset\mathcal A\), or if the following cover holds. For each integer \(q=0,\ldots,i\), require either
\[
 [q,q+1]\subset\mathcal A\qquad\text{or}\qquad
 [i+q,i+q+2]\subset\mathcal A.
\]
The conditions are sufficient. In fact for every nonempty tail its first entry \(s\le t\) lies in one of the checked intervals for \(q\), including \(s=i+1\) by closure. We thus have \(t\in\mathcal A\), \(s\in\mathcal A\) or \(t+s\in\mathcal A\). The empty tail always fits with \(t\) in group two.

To see this, use the independent capacities \((n,U,S-n)\). If \(s\le w\), place \(t\le209<U\) in group two and use the independent-capacity lemma. All remaining terms are short. This also covers \(t\le w\) or \(t+s\le w\). If \(t\in[L,U]\), putting it in group two leaves residual at most \(w\), which again suffices for the whole continuation. Membership of \(s\) in this middle interval implies the same for \(t\). If \(t+s\in[L,U]\), put both there. Finally an entry or sum in one of the two outer intervals fits in the corresponding outer group leaving residual in \([0,w]\). In the first group it even has one full unit of slack on the upper limit. If just \(s\) is used there, put \(t\) in group two. If just \(t\) is used, no assignment of \(s\) is needed yet. If their sum is used, put both there. Each time the two remaining capacities suffice by the ordered square tests. All placements are sufficient even for repeated values in their closed limits.

The limiting test must yield strict power margins. Lower the total level to \(J'=J-\epsilon\), raise the nominal lower endpoint \(2J'-1000\) by \(\epsilon/4\), and lower the unfloored upper endpoint \((2000-2J')/3\) by \(\epsilon/4\). Call the new endpoints \(L',U'\). Then
\[
 L'=L-7\epsilon/4,\quad U'\ge U+5\epsilon/12,\quad
 S'=J'-L'=S+3\epsilon/4.
\]
Take outer capacities \(n-\tau,S'-n+\tau\) with \(0<\tau<\epsilon/8\) and \(\epsilon<1\). For the first group use the reserved unit of slack. For the third group the increase in capacity is at most \(7\epsilon/8\), smaller than the increase in width \(U'-L'-w\). In group two an entry at least \(L\) still leaves residual below the new width. Short entries remain short. Thus all the sufficient tests persist at these strict capacities, now with square support at \(J'\). Take the actual first-capacity loss \(2\delta=\tau\) in these units small enough to retain the two power margins after the \(4\delta\) cost. Restrict first to \(3t<J'\), then let \(\epsilon\) decrease to zero after the counting limit. The vanishing lower ordinate and bounded integration density justify the boundary limit.

## Integer implementation

In add.inc a bit \(a\) represents the entire closed unit interval \([a,a+1]\). The interval endpoints are integers. Consecutive set bits give a closed two-unit interval. The complement of the slot array in the first four words marks missing \(s\) bins. The complement of its intersection with a one-place shift marks missing two-unit sum bins. Shift the latter mask by \(i\) and intersect with the former on \(0\le q\le i\). An empty intersection certifies the cover. High slots beyond 417 are irrelevant. No shift by 64 is invoked. Each large label sum is bounded using its section constraint before computing a capacity. Only upper endpoints at most 435 are even stored, since \(S\le401\).

At each \(i\) retain the maximum of the previous first-factor level and every certified \(60J\) in units of \(1/60000\). Keep the original first-factor price too, since rounding an endpoint separately need not preserve monotonicity with the level. Compare the two complete extractions and the original direct estimate, taking just one deduction per section. The final column is the payment. The preceding two price columns reproduce the old extraction and direct amounts for comparison. The count in column five now includes sections newly paid. The test is deliberately conservative and no maximality of its union is asserted.

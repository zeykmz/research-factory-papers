# Twin primes with a refined product estimate and a four-step alternative

With \(\pi_2(X)=\#\{p\le X:p,\ p+2\text{ prime}\}\) and \(C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})\) over primes, we obtain
\[
 L_2=\limsup_{X\to\infty}\frac{\pi_2(X)\log^2X}{2C_2X}
 \le\mathbf{3.156040591679242234}.
\]
A separate proof gives **\(L_2\le 3.176764108751099120\)** using at most four explicitly prescribed factors in the principal expansion. These are upper estimates of the same asymptotic count. Neither infinitude nor worldwide priority follows.

## The main change

The [previous bound](https://github.com/zeykmz/research-factory-papers/tree/1a2ac8776e74506b30855ca70fe60ea383be50e7/papers/twin-prime-bounds/v16) used a subtraction on shifted products only where two other methods of pricing the same products could be excluded. We continue the subtraction even when those methods compete. This needs a distinction between a saving that holds in the mean and one that holds throughout a section. Part III gives an example where the mean cannot replace the uniform estimate.

The previous payment improves on 3610334 sections of positive deficit. The new calculation improves on 6640325 of the 8650910 sections. Parts II and III replace the entire previous supplementary deduction, changing the upper integer by 2337360880591 in units of \(10^{-18}\). The earlier principal-side calculation remains unchanged.

## A separate check with fewer terms

Part IV begins with [the principal calculation of version 14](https://github.com/zeykmz/research-factory-papers/tree/de1eef4cdaca9a3e0bcffe449882201091321821/papers/twin-prime-bounds/v14/compact) and only [one product extraction](https://github.com/zeykmz/research-factory-papers/blob/1a2ac8776e74506b30855ca70fe60ea383be50e7/papers/twin-prime-bounds/v16/brief_cross/note.md). We can freely choose the best of the indicated placements at the fourth step since it has no descendants to reprice. Where the original third estimate vanishes we can instead change it and stop. The supporting computation can be reproduced without any fifth or subsequent grids.

Both results use the same signed reduction and [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20). Part V checks the assumptions on this transfer, gives two ways the argument could fail if weakened, and records the limits of the numerical tests. The quoted distribution estimate remains an external theorem.

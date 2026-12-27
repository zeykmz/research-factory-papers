# Recovery of the two eligibility faces

The v7 third correction, as truncated in v9, bounds an integral containing the **actual** maximum \(H_0\). The numerical bound omits either conditional candidate on any leaf where its eligibility cannot be guaranteed throughout. This creates a loss even when the integration resolution is fine. We can recover part of that loss without changing the analytic choice on any descendant.

## Three local levels

Write \(s=t+u+v\) and \(T(A)=\min((1+A)/2,1-3A/2)\). Compare three functions on a leaf of the old upper computation.

* The reference level is \(5/8\).
* The fixed level \(H_b\) is the maximum of \(T(t), T(t+u), T(s),\min((5-3v)/8,1-2u)\) and each of \(T(t+v),T(u+v)\) passing the strict eligibility test at the upper corner.
* The actual level \(H_0\) uses those same four options and the two conditional options whenever eligible at the point.

For \(A=t+v,\ b=u\) or \(A=u+v,\ b=t\), the exact test is
\[
 T(A)>A+2b\quad\Longleftrightarrow\quad A+4b<1,\quad 5A+4b<2.
\]
The test can only be lost as any coordinate increases. Thus \(H_b\le H_0\le5/8\). Let \(g(B)=f((B-s)/v)\) with the normalized lower ordinate extended by zero up to 2. The existing v7 upper sum bounds the integral of \(g(5/8)-g(H_b)\) against the positive density on each leaf. This statement holds with the conditional levels omitted because the proof of its lower estimate uses only levels passing at the upper corner. More explicitly, its early saturation test uses lower bounds for this same list. Its ordinary corner average uses one fixed candidate, or zero. The tied case is not used below.

It suffices to integrate a lower bound for \(g(H_0)-g(H_b)\). No subtraction is being made from the ordinate already used to start a descendant. All the earlier deductions, withdrawals, and inactive comparisons continue to refer to the original \(H_0\). The correction is to an **upper bound for an integral**, before rounding the aggregate. On a subset where several extra options work, use just one of them.

## Exactly measured volume

Use a sorted leaf with lower indices \(i>j>k\) at denominator \(N=32000\). Keep \(k\ge N/1000,\ k<3N/25,\ i<N/4,\ i+4j<N,\ 8(i+j+3k)<5N\). For one of the options set \((l,m)=(i,j)\) or \((j,i)\), and
\[
 p=N-l-k-4m,\qquad q=2N-5(l+k)-4m .
\]
Only an option with \(p,q>0\) and at least one of \(p\le6\), \(q\le14\) is to be considered. It is eligible at the lower corner and fails the strict test at the upper corner. In particular each ancestor in the grids \(8000,16000\) has the same crossing. The lower-index restrictions of the original enumeration hold for each such ancestor by rounding down. The old procedure therefore bisects down to the stated leaf. This argument is necessary because most old leaves have a coarser mesh.

Write the three fractional offsets as \(x,y,z\in[0,1]\), with \(y\) the offset of the omitted coordinate. The region has the two conditions \(x+z+4y<p\) and \(5(x+z)+4y<q\). For fixed \(y\) their upper bounds on \(x+z\) have difference
\[
 (p-4y)-(q-4y)/5=(3N-16(m+y))/5.
\]
Since \(16\mid N\), this has constant sign on the open unit interval. Use the first test for \(16m\ge3N\), the second otherwise. A tie on an extreme plane does not affect volume. The volume under \(w(x+z)+4y<r\) is
\[
 V_w(r)=\frac{\sum_{a=0}^2(-1)^a\binom2a\left[(r-wa)_+^3-(r-wa-4)_+^3\right]}{24w^2}.
\]
This follows by subtracting the translated coordinate slabs from the positive simplex. Use \(w=1,r=p\) or \(w=5,r=q\). Both give integer \(600V\). If both conditions are vacuous almost everywhere, use \(600V=600\) provided the earlier test failed at the upper corner.

## Lower difference and scaling

For every fixed candidate \(B\), \(g(B)\) is nonincreasing in the three coordinates. Indeed every increasing affine slope of \(B\) is at most \(1/2\). The numerator \(B-s\) decreases, and increasing \(v\) only increases the denominator. It is enough to argue where \(B-s>2v\). So \(g(H_b)\) is bounded above at the lower corner, while the chosen \(g(T(A))\) is bounded below at the upper corner even if the upper corner fails the eligibility test. Here evaluation of \(T(A)\) outside the eligible set is solely an arithmetic bound on eligible values.

At mesh \(M=200000\), comparison scale \(Q=10^{13}\), round the first argument up and the second down. Use zero for arguments at most 2. If the first reaches 12 skip the cell, and clip the second from above at 12. Use the table with error allowance 2000 on each nonzero entry. Let \(d\) be the nonnegative part of the resulting lower difference at scale \(Q\). Using the same coefficient \(1/7\) as v7, the recovered numerator in units of \(10^{-18}\) is
\[
 \left\lfloor\frac{10^5 N\max(600Vd)}
 {4200(i+1)(j+1)(k+1)^2}\right\rfloor .
\]
The maximum is over the two optional tests and zero. The density is bounded below by its value at the upper corner. Multiplying the original block sum by \(7G\) after subtracting these lower integers is valid. An equivalent conservative update to the rounded v9 bound subtracts the floor of the weighted sum of recoveries.

For a fixed pair \(l,m\), the greatest possible \(k\) passing the lower-corner test is
\[
 k_*=\min\{N-4m-1,\lfloor(2N-4m-1)/5\rfloor\}-l .
\]
Both strict tests pass at the upper corner if \(k<k_*-5\). Thus just six consecutive indices suffice. Process the union of the two lists without repetition. Only the denominator 32000 calculation concerns the v9 ledger. Smaller meshes are checks of the local formula only.

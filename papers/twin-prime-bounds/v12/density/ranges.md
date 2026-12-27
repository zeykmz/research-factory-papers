# Arithmetic control of the additional moment sums

The alternative computation starts from the v7 pair generator. It retains every leading pair and the third range ending strictly below .120. All changes in payment are collected at unit numerator before reweighting and any necessary withdrawals.

## Selecting the child

For terminal lower index \(r\), let \(b=x+r\) be the lower selected sum, \(n\) the selected size including the terminal, and \(K=D-1\). Write \(T_N(b)=\min(4(N+b),8N-12b)\). The doubled midpoint value is \(T_{2N}(2b+n)\). The candidate must pass the old complementary square tests and the strict midpoint comparison. Rank it by
\[
 2^{15}\{T_N(b)+T_N(b+n)+T_{2N}(2b+n)\}
       +2^{12}(7-n)+4095-b.
\]
The closing test implies \(b+n<5N/8\le4000\). Thus unsigned 64-bit comparison chooses the greatest score and resolves ties by smaller \(n\), then smaller \(b\). No arbitrary mask order affects the new evaluations.

For the two terminal endpoints \(w=r+e\), \(e=0,1\), and \(z=0,1,2\), use
\[
 j=\left\lfloor\frac{M\{T_{2N}(2b+2e+(n-1)z)-8(2s+Kz)\}}{16(r+e)}\right\rfloor-M.
\]
This represents the exact half offsets with integers. The table has argument mesh \(1/M\), \(M=200000\), and value scale \(Q=10^{13}\). Cap the index above at \(12M\). Below the argument floor use slope \(2Q/M\) per index, an integer. The sum with respective weights \(1,2,1\) at each terminal endpoint is divided by eight with rounding toward negative infinity. The test for using this bound concerns the parent mean index alone, apart from the inherited cell skips and the distinct-index requirement.

## Products and additions

For depths \(D=4,5,6,7\) take maxima \(N=6400,3000,1600,1000\) respectively. Write \(H=N/4,\ R=3N/25\) and \(J=2DH\). Each index plus one is at most \(H\), \(r+1\le R\), and the extra divisor for the density correction is at most \(J\). The score is at most \(20N\) before the tie encoding. The old level tests, the new doubled affine arguments, and the counters indexing the arrays fit signed 32 bits. The terminal arrays have 820 slots with \(r<768\). The table accumulation uses signed 128 bits and the stored entries lie in \([0,2Q]\) by induction. The old chord interpolation multiplies in signed 128 bits. The indices in the moment bounds and all scaled divisions for the new ordinates use at least signed 64-bit products.

For a selected candidate, \(T_N(b+n)>8(b+n+M_*)\), where \(M_*\) is the high-corner complementary square maximum. It dominates the complementary sum. Since \(T_N(u)-8u\) decreases, each of the six evaluation points satisfies \(T_N(X)>8(Y+w)\). Hence the floored index \(j\) is nonnegative. The extrapolated table values have magnitude at most \(4Q\). Their weighted sum has magnitude at most \(32Q\). Every nonnegative lower increment, including either mean bound, is at most \(2Q\), since the table has one sign for a given depth and extrapolation below the floor only decreases its value. Thus the original cell numerator and the enlarged core before the extra density term are at most \(4Q(r+1)\).

The cross-products in the new floor are bounded above by
\[
 10^5 N\cdot4Q R(J+D^2),\qquad
 14 D!\, H^{D+2} J .
\]
The first bound covers either case of the density numerator. The second counts \(D\) ordinary index factors, an extra \(r+1\), the comparison factor \(r\), multiplicities, and the density divisor. In the stated depth order their bit lengths are \(98,95,93,91\) and \(86,91,95,100\), respectively. The prefix denominator through four positions is bounded by \(7\cdot24\cdot1600^4<2^{63}\), and longer products are formed in signed 128 bits.

For a direct bound on addition, the old and revised payments are nonnegative and the latter dominates the former. After dividing by \(10^{18}\), the revised cell payment is at most
\[
 \frac{2N}{7r(r+1)}
 \frac{16/9}{\prod_{i\le K}(k_i+1)\prod_a m_a!}.
\]
Here \(m_a\) are the multiplicities among the \(D\) indices. The correction factor is at most \(1+D/9\le16/9\) because all lower indices are at least \(N/50\ge4\). In a leading pair bin the reciprocal sum of each of the first two indices is at most \(\log(5/4)<.224\), by comparison with an integral. The next \(K-2\) indices are ordered between the cutoffs .020 and .120. Their reciprocal sum with internal multiplicities is at most \((\log 6)^{K-2}/(K-2)!<1.8\). Dropping other order tests and the remaining multiplicities only enlarges these bounds. The terminal sum of \(1/(r(r+1))\) is at most \(50/N\). Thus the total in any printed bin is below
\[
 10^{18}\frac{100}{7}\frac{16}{9}\cdot .224^2\cdot1.8<2.3\cdot10^{18}.
\]
This covers all partial additions within a bin as well. Finally sum the printed nonnegative bins in unbounded integers and check that the result equals the footer and is below \(2^{63}\). This last check is independent of the 64-bit footer accumulation since the bins were already bounded separately.

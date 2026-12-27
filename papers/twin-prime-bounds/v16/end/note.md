# Continuing the terminal subtraction on complete products

The signed calculation of v13/switch first counts labelled products \(W\) free of unwanted divisors on the shift \(W-2\) through exponent \(1/5\), and then subtracts composite shifts whose least exponent \(t\) belongs to \([1/5,5/24]\). Here we modify only the latter subtraction. The weights, the correction for the original deficit, all earlier decisions at \(t<1/5\), and the separate charge for the v11 triple method are left in force. The argument uses the signed distribution and localization estimates of the v14 compact proof. Apply them on a product profile with unit weight, then multiply by the fixed nonnegative deficit and the symmetry factor. All integrals below are in the normalization \(2C_2X/\log^2 X\).

## A lower estimate, including the inactive part

For each fixed product section use the 50 intervals \([a,b]\), where \(a=(12000+10s)/60000,\ b=a+1/6000,\ 0\le s<50\). Write \(H_s\) for the level used to compute the old terminal credit, including the default .600. In one interval use the constant
\[
 J=\max(H_s,(1+a)/2).
\]
The old default .600 need not be available via a subproduct. The new fallback is always supplied by the prescribed factor \(t\). The old terminal credit is a lower estimate of the integral of \(f((J-t)/t)\,dt/t^2\) on this interval. Indeed the change is monotone, with the lower ordinate extended by zero through 2.

Let \(S_t(y)\) denote the count with the prescribed divisor of exponent \(t\) and remaining cofactor sifted to \(y\). On the domain used below, take \(\beta=.035\) and \(m=\min(t,(J-t)/2)\). We have \(m\ge .195\). The least-prime identity gives
\[
 S_t(t)=S_t(\beta)-\sum_{\beta\le u<t} S_{t,u}(u).
\]
As usual the arithmetic sum is over primes and large repeated prime factors are negligible. Apply the lower estimate at \(\beta\) with level \(J\) and the upper estimate on the pair terms. With \(\Phi_+(d,y)=F(d/y)/y,\ \Phi_-(d,y)=f(d/y)/y\), the comparison identity is
\[
 \Phi_-(J-t,\beta)=\Phi_-(J-t,t)+
       \int_\beta^m \Phi_+(J-t-u,u)\frac{du}u .
\]
This ends at \(m\), since \(f\) vanishes through 2. Continuing the model integral beyond \(m\) would add a spurious benefit. For the arithmetic children above \(m\) the cost must still be paid in full.

On \([\beta,m)\) the inherited upper estimate at \(J\) is available. For \(\beta\le u<.195\) we may improve this to a level \(K>J\) by the new placements below. If \(J\ge3b\) then \(m=t\) throughout, and we allow the larger range up to .200. In both cases the reduction before multiplication by \(du/u\) is
\[
 \frac{F((J-t-u)/u)-F((K-t-u)/u)}u .
\]
This is nonnegative by monotonicity. The first ordinate at \(\beta\) in the identity can have argument above 12. It cancels algebraically before numerical integration.

If \(m<t\), seek a label whose entire exponent interval lies in \([.120,.180]\) or \([.209,.390]\). When it exists the pair term on \([m,t]\) can use level .600 and lowered cutoff \((.600-t-u)/2\) in the limit. This costs \(2/(.600-t-u)\) in place of the missing comparison value. The cost after integrating over that range is at most
\[
 \frac{2(3b-J)_+}{(J-b)(.600-2b)}.
\]
Indeed \(t-m=(3t-J)/2\) and \(u\ge(J-b)/2\) there. When the label is unavailable and \(J<3b\), forgo every change on that interval. On every other interval take the positive part of the gain less the cost, since the original estimate remains an option. Even if this gain is zero, the old direct lower value has not been lost.

## Feasibility at the three levels

Use the v13 first-term rules on a product cell \(k_i/1000\le n_i\le(k_i+1)/1000\) with \(r=4,5\), \(j=1000-\sum k_i\). Here \(n_i\) are label exponents of \(W\). For a nonempty proper subset of size \(p\) and index sum \(A\), the subproduct exponent \(n\) satisfies
\[
 l=A+\max(0,j-r+p)\le1000 n\le A+\min(j,p)=h.
\]
Put \(d(z)=\min(1-z,(2+3z)/5)\). The guaranteed direct level \(D\) is the maximum of .600 and the values \(\min(1-h/1000,(2+3l/1000)/5)\) for \(125\le l<h\le400\). For \(H_s\) include also
\[
 \min(1-(k_i+1)/1000-b,(2+3(k_i/1000+a))/5)
 \quad(125\le k_i<200).
\]
The old choices at level \(J\) are covered by the two placements in v13/switch. When \(D>.600\) supplies \(J\), use limiting capacities \((n,J-n,0)\). The two free groups can take \(t\) and then \(u\le m\) by \(2t<J\) and \(t+2u\le J\). When a single label and \(t\) supply \(J\), use \((n,J-n-t,t)\), placing \(t\) last, with \(2u\le J-t\). For the fallback use a smallest label of exponent \(n\le1/4\) on the limiting section, with capacities \((n,t,J-n-t)\). These placements work also on the first term with only \(t\) prescribed. The split lower support there satisfies the square tests since \(2\beta<J-t\).

For a child on \(q\le 1000u<q+1\), take any one or two product labels with subproduct exponent \(n\) enclosed by \([l,h]/1000\). Their guaranteed level is
\[
 K_n=\min(1-(h+q+1)/1000,(2+3(l+q)/1000)/5).
\]
Allow also
\[
 K_0=\min((1+.200+q/1000)/2,1-3(5/24+(q+1)/1000)/2).
\]
Use the largest such level at least .605 if it beats \(J\). Discarding labels with \(l>360\) is harmless by the first arm of \(K_n\). At \(K=K_n\), place \(u\) in the third group with capacities \((n,K-n-u,u)\). Since \(K\le d(n+u)\), the second group has capacity at least \(2K-1\ge.210\). Thus it holds \(t\) on the entire region. At \(K=K_0\), choose the smallest label, of exponent \(n\le1/4\), and put \(t,u\) in the second group using capacities \((n,t+u,K-n-t-u)\). Indeed \(K-t-u\ge(5K-2)/3>1/4\). In both cases the two remaining groups have sufficient total capacity for every upper-support tail by the ordered square tests.

For the additional cost when \(m<t\), use the qualifying label described above with capacities \((n,t,.600-n-t)\), placing \(t\) in the second group. If \(n\le .180\), the third group accommodates \(u\), since \(.600-.180-5/24>5/24\). If \(.209\le n\le.390\), put \(u\) in the first group. Both placements leave a filled group and enough capacity in the other two for every upper-support tail. The smaller sifting exponent is positive and below \(u\) because \(u\ge (J-t)/2\ge(.600-t)/2\).

For placements of the form \((n,L-n-p,p)\), the limiting distribution tests are \(L+n+p\le1\) and \(5L-3(n+p)\le2\). For \((n,p,L-n-p)\) they are \(2L-p\le1\), \(2L+3p\le2\). Approach the total level from below, lowering the first capacity by a quarter of the loss and the remaining free capacity by three quarters. Keep a zero capacity or the fixed occupied group unchanged. The upper support away from the first lower estimate uses a residual level greater than its cutoff, and its cubic tests imply the square tests on the tail. There is no need to impose \(t+2u<J\) on the last range with an explicit two-slot assignment. Work first on compact interiors of the finitely many pieces, with one designation per piece valid for all required tails. Apply the signed localization before removing level losses. Vanishing strips have the same negligible cost as in the labelled-product placement argument. The integrands used for passage to the limit are bounded here.

## Comparison to the old terminal price

Use the gate in the next part to exclude competing whole-product choices. We check that the old terminal payment does not exceed the exact integral at the old level. On \(t<H_s/3\) write \(y=H_s/t-1\), so \(2<y\le 17/8\). The function \(f(y)=2\log(y-1)/y\) is increasing here. Its composition with \(y(t)\) is concave, since \(y^3((y+1)f''(y)+2f'(y))/2\) equals
\[
 2\log(y-1)-\frac{2y}{y-1}-\frac{y^2(y+1)}{(y-1)^2}<0 .
\]
The endpoint values in v13 are rounded down using the first two terms of the positive series for \(\operatorname{atanh}((y-2)/y)\) in \(\log(y-1)\). On the interval truncated at \(H_s/3\), the chord gives a lower estimate and the decreasing weight \(1/t^2\) favors the larger ordinate. The ordinary average of the two lower values times the exact reciprocal mass thus suffices. The endpoint after truncation has value zero when the cut is internal.

The following part gives the directed rule in the independent enumeration. The primary enumeration uses the same differences but subtracts a different common integer \(\lfloor 4.8\cdot10^{12}/(q+1)^2\rfloor\) on bins below 107. All valid prices after subtraction are checked to be positive and below the sentinel of two billion. Thus the 165 bins give a sum below \(3.3\cdot10^{11}\). The terminal payment at scale \(10^{12}\) after all 50 intervals is at most \(1.4\cdot10^{12}\). The section payment uses signed 128 bits and additions to the 64-bit totals are checked. Separate downward rounding of the old and new deductions is safe.

For lengths four and five respectively the additional lower integers are 24923465665427 and 519020763785. Their sum is **25442486429212**. Restricting to \(J\ge3b\) would give 14955093354690, already included.

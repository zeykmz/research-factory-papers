# Addition bounds when the last index is below the older cutoff

Take \(K=D-1\), \(t_1<.2\), and all the earlier exponents at least .020. The last variable alone has \(2\le r<N/50\). Let \(g_i=H_i-\sigma_i\) be the residual at the actual parent. Third activity and the singleton option give
\[
 g_3>2t_3,\quad
 g_3\ge\tfrac12-\tfrac12 t_1-t_2-t_3\ge\tfrac15-t_3.
\]
Thus \(g_3\ge2/15\). At four one has \(g_4\ge g_3-t_4\ge g_3/2\ge1/15\) by order. On cells with fifth activity, \(g_5\ge\max(g_4-t_5,2t_5)\ge2g_4/3\ge2/45\). There \(g_6\ge g_5-t_6\ge g_5/2\ge1/45\).

The program's parent upper value \(H\) in units of \(1/(8N)\), and the sum \(s\) of the first \(K\) lower indices, satisfy \(H-8s\ge 8N g_K\). Since the initial last index is at least \(\lfloor(H-8s)/56\rfloor\), put \(r_0=\max(2,\lfloor N c_K/7\rfloor)\) with \(c_3,c_4,c_5,c_6=2/15,1/15,2/45,1/45\). This bound is used only for pricing the integer sums, independently of the reason for the cutoff.

The ordinary v14 preceding-product estimate and the earlier quadratic surrogate are both bounded by the exact average product, itself at most \(1.12^K\). The terminal coordinate cannot tie here. In the simplex numerator the extra \(e\) is at most \(m\mathbb E S\le Km/10\), by testing its lower inequality on the constant function \(m\), which satisfies the same cap \(y\). Hence the updated numerator before the scale division is bounded by
\[
 1.12^K A+(1+K/10)m\le1.12^K(A+m)\le 1.12^K\,4Q(r+1)
\]
in ordinate units. This also covers cells using the earlier estimate alone.

For the enhanced treatment with mass \(m_*\) one has \(G(h)\le h(\mathbb E R-1)\) by testing the claimed inequality on the constant density \(h\). Also \(T\le\mathbb E R\). Thus
\[
 A\mathbb E R + m_* + \max\{G(m_*), G(m_*-p)+p(T-1)\}
 \le (A+m_*)\mathbb E R\le 1.12^K\,4Q(r+1).
\]
Both the cap and the mean bound are valid here. In particular, \(A+m_*\le 2(r+1)J\), and \(r<t\) holds without exception. The non-strictly ordered earlier coordinates receive the earlier price alone.

For a fixed leading pair block take both leading reciprocal sums at most \(.224\). Keep the multiplicity factorials within the remaining \(K-2\) earlier ordered coordinates, whose reciprocal sum is bounded by \(1.792^{K-2}/(K-2)!\). The last reciprocal sum telescopes from \(r_0\) through \(N/50-1\). Consequently the block payment in normalized units is no larger than
\[
 \frac{2}{7}\left(\frac{N}{r_0}-50\right)
   (.224)^2\frac{1.792^{K-2}}{(K-2)!}\,1.12^K.
\]
For \(N\) a positive multiple of 200 through 2000, 2000, 1000 and 800 at depths 4 through 7 respectively, the four maxima of \(N/r_0-50\) are \(50/3,250/3,150,350\). The four resulting upper bounds are below \(0.602,3.019,3.635,4.256\). All partial sums within each bin therefore fit signed 64 bits at scale \(10^{18}\), even without using the better maximum ordinate at odd depths. Check the footer against the full sum of nonnegative rows in a wider type.

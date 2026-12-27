# Partial integration with reflected pairs

This extends the simplex calculation. It compares another payment on the same cell, retains the larger whole-cell floor and discounts every overlap as before. The underlying level masks, signs, grids and weights do not change. The algebra below uses \(Q=10^{13}\), \(A_0=10^8\), \(K=D-1\) and the same \(k_i,s,r,t\) as the simplex argument.

## Two bounds on a surplus

First restrict to strictly decreasing indices. Use independent uniform offsets \(x_i\) and \(w\) uniform on \([r,r+1]\). Put
\[
 R=\prod_{i=1}^K\frac{k_i+1}{k_i+x_i},\qquad U=\frac{(r+1)^2}{w^2},\qquad W=Q\Delta-I.
\]
Here \(I\) is the integer pointwise lower value and \(Q\Delta\) is the actual scaled gain. In this note \(W\) is in **scaled** units. Let primes denote simultaneous central reflection in all coordinates. Write \(d\) for the integer sum of the two reflected lower values. Thus
\[
 W\ge0,\qquad W+W'\ge d_0=\max(0,d-2I).
\]
The second inequality is pointwise for every pair by the reflected-increment argument; it is stronger than knowing the integrated sum alone. It still holds after directed rounding.

The scaled target, before the common factor \(10^5N/V\), is
\[
 2r\,\mathbb E[RUQ\Delta]
 =A\mathbb E R+2r\,\mathbb E[UW]+2r\,\mathbb E[U(R-1)W],
 \qquad A=2(r+1)I.
\]
The preceding simplex calculation gives \(2r\,\mathbb E[UW]\ge m\), where \(m=C-A\) and \(C\) is its unchanged baseline. In addition, direct integration gives
\[
 \mathbb E\min(U,U')=2\int_{r+1/2}^{r+1}\frac{(r+1)^2}{w^2}\,dw
 =1+\frac1{2r+1}.
\]
Pairing and nonnegativity imply a second lower bound \(r d_0\mathbb E\min(U,U')\). Set
\[
 p=r d_0+\left\lfloor\frac{r d_0}{2r+1}\right\rfloor,\qquad m_*=\max(m,p).
\]
Then \(2r\,\mathbb E[UW]\ge m_*\). Only one of these two bounds is taken.

## The positive part of the layer inequality

Assume \(W\le J-I\), with \(J\) any integer upper bound on \(Q\Delta\), and write \(y=2(r+1)(J-I)\). Define
\[
 S=\sum_{i=1}^K\frac{1-x_i}{k_i+1},\qquad T=\mathbb E\min(R,R').
\]
For every \(\lambda\ge0\) use the identity
\[
 R-1=\lambda-(\lambda-(R-1))_+ +(R-1-\lambda)_+ .
\]
Since \(R-1\ge S\), the cost of the negative term after multiplication by \(2rUW\) and integration is at most \(y\mathbb E[(\lambda-S)_+]\). Here \(U\) is independent of \(S\) and has mean \(1+1/r\), while no independence of \(W\) is assumed.

For the positive term, put \(Z=(R-1-\lambda)_+\). Then
\[
 \begin{aligned}
 2r\,\mathbb E[UZW]
 &=r\,\mathbb E[UZW+U'Z'W']\\
 &\ge r d_0\,\mathbb E[\min(U,U')\min(Z,Z')]\\
 &\ge p(T-1-\lambda)_+.
 \end{aligned}
\]
The first inequality follows from \(W+W'\ge d_0\). The second uses independence of the earlier and terminal coordinates, followed by Jensen applied to \(\min(R,R')\). In particular,
\[
 2r\,\mathbb E[U(R-1)W]
 \ge \max\{\lambda m_*,\,\lambda(m_*-p)+p(T-1)\}
      -y\,\mathbb E[(\lambda-S)_+] .
\]
The two branches may be optimized independently. The linear argument here is sufficient for this formula. The nonlinear version uses a separate splitting argument in argument.md. If \(e(h)\) is any lower bound on the supremum of \(\lambda h-y\,\mathbb E[(\lambda-S)_+]\), taking \(e(0)=0\), use
\[
 A\mathbb E R+m_*+\max\{e(m_*),\, e(m_*-p)+p(T-1)\}.
\]
This replaces the former lower numerator. It is essential to reduce the mean argument by \(p\) in the second branch, since otherwise the same paired contribution can be used twice.

## A lower value for the reflected product

Write \(a_i=2k_i+1\), \(B_0=\prod_i(1+1/a_i)\), and \(Z_0=\sum_i(2x_i-1)/a_i\). From \(\log(1+u)\le u\) we have \(\log R\ge\log B_0-Z_0\), and reflection changes the sign of \(Z_0\). Therefore
\[
 T\ge B_0\,\mathbb E e^{-|Z_0|}
 \ge B_0\left(1-\sqrt{\sum_i\frac1{3a_i^2}}\right).
\]
This follows from \(e^{-x}\ge1-x\) and Cauchy–Schwarz, since the independent summands have mean zero. Take the larger of this bound and 1.

For the lower integer \(\widehat T\) at scale \(A_0\), start at \(b=A_0\) and replace \(b\) by \(b+\lfloor b/a_i\rfloor\) successively. Use
\[
 H=\left\lceil\sqrt{\sum_i\left\lceil\frac{A_0^2}{3a_i^2}\right\rceil}\right\rceil,\qquad
 \widehat T=\max(A_0,\lfloor b(A_0-H)/A_0\rfloor).
\]
The floating square root only initializes an integer search. Its returned value is corrected in both directions using comparisons of squares.

## Two tighter ceilings

For an admissible earlier mask covering the full box, the selected-sum level is concave, so its in-cell minimum is attained at an endpoint of the selected-sum interval. The special third level takes its minimum at the high corner. Let \(H_*\) be the greatest of these minima among candidates admitted at the high corner. Every such option remains eligible as the coordinates decrease. The parent level throughout the box is at least \(H_*\ge H_c-4K\). In the previous ordinate upper calculation replace \(H_c-4K\) by \(H_*\) and take the smaller of the two resulting integers for \(J\).

For the simplex calculation keep the finite first interval \(0\le(1-x_1)/(k_1+1)\le1/(k_1+1)\) and extend all the other intervals to infinity. Subtraction of the translated orthant gives
\[
 \mathbb E[(\lambda-S)_+]
 \le \frac{\prod_i(k_i+1)}{(K+1)!}
 [\lambda^{K+1}-(\lambda-1/(k_1+1))_+^{K+1}].
\]
Choose the maximizing threshold index \(j\) of the **unsubtracted** simplex bound with the appropriate integer mean \(h\). There is no requirement to optimize again. To reduce its upper penalty put \(P=j K^2(k_1+1)\) and \(D_0=64(s+K)\). If \(P>D_0\), use \(B_1=2^{24}\), \(a=\lfloor B_1(P-D_0)/P\rfloor\), start at \(c=B_1\) and update \(c=\lfloor ca/B_1\rfloor\) exactly \(K+1\) times. This gives \(c/B_1\le (1-D_0/P)^{K+1}\). Replace the old upper penalty coefficient \(v\) by \(v-\lfloor vc/B_1\rfloor\), which rounds the reduced penalty upward. Keep \(v\) unchanged if \(P\le D_0\). The original directed division then gives \(e(h)\).

Use the previous lower-product integer \(\widehat R\) for \(A_0\mathbb E R\). The complete numerator at scale \(A_0\) is
\[
 A\widehat R + m_* A_0
 +\max\{A_0e(m_*),\, A_0 e(m_*-p)+p(\widehat T-A_0)\}.
\]
After multiplication by \(10^5N\), divide by \(V A_0\) with downward rounding.

## A tied last coordinate

When \(t=r\), let \(g\ge2\) be the size of the tied final run, including the last position. In the preceding estimate one power of the terminal reciprocal was bounded below by its minimum. Retain it now. The full product of single powers is symmetric on each tied run, and the extra terminal multiplier is \((r+1)/(r+\min_i x_i)\) over that run. This too is symmetric. Under the product law tilted by the single powers, the \(g\) offsets have independent distribution function
\[
 P(x_i\le u)=\frac{\log(1+u/r)}{\log(1+1/r)}\ge u \quad (0\le u\le1).
\]
The inequality follows by concavity in \(u\). The minimum thus has expectation at most \(1/(g+1)\), by integrating its survival probability. Jensen for the decreasing convex extra multiplier gives mean at least
\[
 \frac{r+1}{r+1/(g+1)}=1+\frac{g}{(g+1)r+1}.
\]
Use the ordinary pointwise value \(I\) only, without reflection or the positive-part argument, and multiply the earlier product lower integer by this rational factor, rounding down. Tied earlier runs with an untied last coordinate receive no change.

## Integer sizes

The previous bounds on the raw product and layer scores still apply, since \(m_*\le y<2^{55}\). In the ceiling reduction \(P\le96\cdot36\cdot1200\), and products with \(2^{24}\) fit signed 64 bits. Use signed 128 bits for \(vc\). In the reflected-product bound \(b<2A_0\), \(H<A_0\), and all products and sums used for its integer square root fit signed 64 bits. The full numerator in ordinate units is at most \(2.3A+2.8m_*\), using \(e(h)\le1.8h\) and \(\widehat T/A_0<2\). Also \(A+m_*\le 2(r+1)J\le4(r+1)Q\). The tied multiplier increases the previous factor 2.3 by at most \(5/4\). The common bound 2.9 therefore suffices for both cases and leaves the cell products and block sums within the previous signed arithmetic types.

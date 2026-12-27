# Convex and logarithmic estimates for the remaining density

This calculation extends the paired estimate on distinct-index cells. The terminal tie calculation and the earlier choice of the uniform parent minimum remain unchanged. The alternative prices are computed on the same domain as the v15 simplex price.

## Splitting off the mass guaranteed by reflection

Use \(K=D-1\), \(r=k_D\), and uniform independent offsets \(x=(x_1,\ldots,x_K)\), \(w\in[r,r+1]\). Write \(\bar x=1-x,\ \bar w=2r+1-w\) and put
\[
 U(w)=\frac{(r+1)^2}{w^2},\qquad W(x,w)=Q\Delta(x,w)-I,\qquad
 z(x)=2r\int_r^{r+1} U(w)W(x,w)\,dw.
\]
With the earlier pointwise lower integer \(I\) and upper integer \(J\), one has \(0\le z\le y=2(r+1)(J-I)\). The remaining term to be bounded is \(\mathbb E[(R-1)z]\) with
\[
 u_i=\frac{1-x_i}{k_i+1},\quad S=\sum_i u_i,\quad
 R=\prod_i(1-u_i)^{-1}.
\]
The reflected lower sum gives \(W(x,w)+W(\bar x,\bar w)\ge d_0\). This is pointwise. Integrating against the smaller terminal multiplier gives **on each pair of earlier offsets**
\[
 z(x)+z(\bar x)\ \ge\ 2r d_0\int_r^{r+1}\min\{U(w),U(\bar w)\}\,dw\ \ge 2p,
 \qquad p=\left\lfloor r d_0\left(1+\frac1{2r+1}\right)\right\rfloor .
\]
The previous baseline and this inequality give \(\mathbb E z\ge m_*=\max(m,p)\).

If \(p>0\) set \(z_p(x)=2p\,z(x)/(z(x)+z(\bar x))\), and if \(p=0\) use \(z_p=0\). Then \(0\le z_p\le z\), \(z_p(x)+z_p(\bar x)=2p\) and \(\mathbb E z_p=p\). Consequently
\[
 \mathbb E[(R-1)z_p]\ge p(T-1),\qquad
 T=\mathbb E\min(R(x),R(\bar x)).
\]
The remainder is nonnegative with upper bound \(y\) and mean at least \(m_*-p\). If \(G(h)\) is a lower bound for \(\mathbb E[(R-1)b]\) for all \(0\le b\le y\) with \(\mathbb E b\ge h\), we may therefore use
\[
 \max\{G(m_*),\ G(m_*-p)+p(T-1)\}.
\]
This proves that both branches admit a nonlinear estimate. It also explains why subtracting \(p\) pointwise from \(z\) would be unsafe. The paired lower mass need not be present at each individual point.

## Recovering higher powers by convexity

Take \(h>0\) and replace any eligible \(b\) by \(b'=h b/\mathbb E b\). This decreases every nonnegative integral and preserves the cap \(y\). Let \(e\) be the integer lower bound on \(\mathbb E[S b']\) at mass \(h\) from the linear simplex argument, including the retained first-coordinate wall. The arithmetic-geometric mean inequality applied to the factors \(1-u_i\), followed by Jensen for the probability density \(b'/h\), gives
\[
 \mathbb E[(R-1)b]
 \ \ge\ h\left[\left(1-\frac e{Kh}\right)^{-K}-1\right]
 \ \ge\ e+\frac{(K+1)e^2}{2Kh}.
\]
The last inequality uses the nonnegative binomial series. The same lower bound \(e\) applies to the constant density \(b'=h\), hence \(0\le e\le h\mathbb E S\le Kh/10\). For \(h=0\), simply use zero.

With \(D_0=2^{60}\), take \(a=\lfloor D_0 e/(Kh-e)\rfloor\), start at \(c=D_0\), and perform \(K\) iterations \(c\leftarrow c+\lfloor ca/D_0\rfloor\). Use \(\lfloor h(c-D_0)/D_0\rfloor\) and also the floor of the quadratic expression, keeping the larger. These operations round toward zero on nonnegative integers. One has \(a\le D_0/9\) and \(c\le D_0(10/9)^6<2D_0\).

## A stronger trial in logarithmic coordinates

Put \(v_i=-\log(1-u_i)\), \(Z=\sum v_i\), \(B=\prod(k_i+1)\) and \(L_i=\log(1+1/k_i)\). The density in the new variables is \(B e^{-Z}\) on the box \(0\le v_i\le L_i\), and \(R=e^Z\). For \(\lambda\ge0\),
\[
 \mathbb E[(R-1)b]\ge h(e^\lambda-1)
   -yB\int_{\text{box}}(e^{\lambda-Z}-1)_+\,dv .
\]
Retain the upper wall in the first coordinate and extend all other upper limits to infinity. Writing \(T_n(t)=\sum_{i\ge n} t^i/i!\) for \(t\ge0\), the enlarged integral equals
\[
 T_{K+1}(\lambda)-T_{K+1}((\lambda-L_1)_+).
\]
Indeed integrate the nonnegative series over the simplex \(Z\le\lambda\), where the term \((\lambda-Z)^j/j!\) integrates to \(\lambda^{K+j}/(K+j)!\). Translate the excluded first-coordinate orthant by \(L_1\). This argument uses no approximation of the individual prime coordinates.

For \(d=2k_1+1\), a geometric bound on the series for \(\operatorname{arctanh}(1/d)\) gives
\[
 L_1\le L_+=\frac{2(3d^2-2)}{3d(d^2-1)}.
\]
For \(0<\lambda<K+2\), keep the leading subtracted term and bound the positive series by a geometric majorant. The resulting upper bound for the enlarged integral is
\[
 \frac{\lambda^{K+1}}{(K+1)!}
 \left[\frac{1}{1-\lambda/(K+2)}
       -(1-L_+/\lambda)_+^{K+1}\right].
\]
At the same time \(e^\lambda-1\ge\lambda(1+\lambda/2+\lambda^2/6+\lambda^3/24)\). Take the three threshold indices \(j_0,j_0+1,j_0+2\) up to 96, with the preceding uncorrected simplex optimizer \(j_0\). As in the paired calculation put
\[
 d_0'=64(s+K),\quad
 \lambda=\frac{j K^2}{d_0'},\quad
 L=64^K(K+1)!,\quad A_j=j(jK)^K .
\]
The threshold is at most \(1.8\) since \(s+K\ge5K\). A zero index contributes zero.

Let \(v_0\) be the original upper bound on \(yBK^K/(s+K)^K\) **before** the linear wall correction. Form
\[
 h_-=\left\lfloor h\left(1+\lambda/2+\lambda^2/6+\lambda^3/24\right)\right\rfloor,\quad
 v_+=\left\lceil v_0\left[\frac{1}{1-\lambda/(K+2)}
       -(1-L_+/\lambda)_+^{K+1}\right]\right\rceil.
\]
Further downward rounding of \(h_-\) and upward rounding of \(v_+\) are safe. The program evaluates their factors at scale \(2^{32}\) using downward products for the positive polynomial and the subtracted power, and an upward division for the geometric term. It takes the nonnegative part of
\[
 \left\lfloor\frac{K^2(j h_- L-v_+ A_j)}{d_0' L}\right\rfloor.
\]
The final function \(G(h)\) is the maximum of the two convexity floors and all these logarithmic trials.

## Improving the paired mass

Write \(d_i=2k_i+1\), \(B_0=\prod_i(1+1/d_i)\), \(\tau_i=(2x_i-1)/d_i\) and \(Z_0=\sum\tau_i\). The inequality
\[
 t-\log(1+t)\ge \frac{t^2}{2(1+|t|)}\qquad (t>-1)
\]
follows by integrating \(t/(1+t)\) with the appropriate orientation. Apply it to \(\tau_i\) and \(-\tau_i\). Jensen gives
\[
 T\ge B_0\exp\left(-\mathbb E|Z_0|+\sum_i\frac1{6d_i(d_i+1)}\right).
\]
The density of \(Z_0\) is even and nonincreasing on the nonnegative half-line. A single uniform has that property, and convolution with a uniform preserves it since the derivative of the moving integral at \(x\ge0\) is proportional almost everywhere to the difference of the values at \(x+a\) and \(x-a\). Write the density by its horizontal layers of radii \(r(t)\). Then
\[
 \int 2r(t)\,dt=1,\quad
 \mathbb E|Z_0|=\int r(t)^2\,dt,\quad
 \mathbb E Z_0^2=\frac23\int r(t)^3\,dt .
\]
Cauchy–Schwarz now yields \((\mathbb E|Z_0|)^2\le3\mathbb E Z_0^2/4\), so that
\[
 \mathbb E|Z_0|\le\frac12\sqrt{\sum_i d_i^{-2}}.
\]
At scale \(A_0=10^8\), upper bound the square root by the ceiling of the square root of the sum of the individual ceilings \(A_0^2/(4d_i^2)\). Subtract the floors of \(A_0/(6d_i(d_i+1))\). For the resulting nonnegative argument \(g\) in real units, use \(e^{-g}\ge1-g+g^2/2-g^3/6\), rounding down. Multiply by the earlier lower product for \(B_0\) and keep the larger of this and the previous bound on \(T\).

## Arithmetic checks and scope

Here \(h,y<2^{55}\), \(L<2^{49}\), \(A_j<2^{62}\), \(h_-<3h\), \(v_+<2y\). All score products including the final factor \(K^2\) fit signed 128 bits. The \(2^{60}\) recurrence multiplies in signed 128 bits, with products below \(2^{122}\). The logarithmic wall uses \(jK^2\le3456\) and \(d<2400\). Before its scale multiplication the denominator is at most \(3456\cdot3\cdot2400^3<2^{48}\). The scaled division and directed powers use signed 128 bits. The final cell and total bounds remain as before because \(G(h)\le h(\mathbb E R-1)<h\), by testing the constant density \(h\) and using \(\mathbb E R\le1.12^6<2\).

Run the exact-arithmetic checks from this directory.

~~~sh
python3 -B check.py --selected ../../v6/third/selected.txt
~~~

The script compiles with undefined-behaviour checks, repeats the 200 grids, and verifies the trial inequalities using unbounded integer powers and the full rational convexity expression. The ordinary tests at denominator 200 cover 76,018 positive mass evaluations and 21,526 paired-product evaluations. The logarithmic trial improved 75,796 of the former. The fixed-point convexity calculation matched the floor of the full rational expression in all these cases. The production grids are separately evaluated by run.sh.

| Method at \(N=200\) | Additional weighted amount relative to the preceding simplex grid, divided by \(10^{-18}\) and rounded down |
|---|---:|
| Paired linear estimate | 62790809620125 |
| With convexity | 69285401304075 |
| With logarithmic trials | 71388697862141 |
| With the sharper paired mass as well | 79270935739397 |

The amounts compare identical grid domains with the same selected-cube exclusions. They are alternatives on the same cells. In particular they must not be added to one another or to a bound on a different grid.

A second probe at denominator 400 matched all 2,433 rows of the preceding full-price column, and the combined trial gave \(6277294949123844632/100000\) units of eligible improvement on **that** grid. Defining the same target on a finer mesh does not transfer this number. Only a new comparison of both floors on that finer mesh can do so.

To run the stronger algorithm on one grid, compile the standalone source and pass the selected v6 cubes through standard input.

~~~sh
g++ -O3 -std=c++17 -fopenmp lift.cpp -o lift
OMP_NUM_THREADS=1 ./lift 4 400 < ../../v6/third/selected.txt
~~~

For this ordinary run the first two columns are the bin indices. The next two give the preceding simplex sum and the enhanced sum over the same block, including the overlap cells. The last field is the difference of the two floors on disjoint cells only. Use the same unchanged pair coefficient and denominator as in the preceding simplex calculation. The program always keeps the previous simplex payment as an alternative. The compile flags ONLY_JENSEN and NO_PAIR_LIFT can be used separately to reproduce the two intermediate controls.


For the selected short-final domain use the flag SHORT_FINAL. Then the two full-price columns already exclude the cells that intersect a selected v6 cube, and the last column is the difference of the first two payments. The final coefficient uses the change only, since v15 already included the short-final price. Full parameters and file conventions appear in README.md.

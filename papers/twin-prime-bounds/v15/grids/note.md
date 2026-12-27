# An additional density contribution from a bounded nonnegative remainder

This calculation starts from the v14 full grid, before the v6 exclusions are applied. On the ordinary grids only differences on disjoint cells are credited in the extended estimate. The short final cells use a separate domain. The method concerns the same integrals as v14, with no different distribution estimate. Keep the notation of the independent v14 calculation.

## A lower estimate that uses the mean surplus

Work on a strictly ordered cell with \(D=K+1\) and \(r<t\). The first \(K\) offsets \(x_i\) are independent uniforms. Give \(1/w\) its uniform law on \([1/(r+1),1/r]\), independent of them. Denote expectation for this law by \(\mathbb E_*\), write \(Q=10^{13}\), and normalize the last inverse-square factor by its ordinary mean \(u=(r+1)/r\). Put
\[
 R(x)=\prod_{i=1}^K\frac{k_i+1}{k_i+x_i},\qquad W=\Delta-I/Q .
\]
The pointwise lower value from v12 is \(I\) in ordinate units, so \(W\ge0\). With the v14 baseline \(C\) and multiplier \(A=2(r+1)I\), put \(m=C-A\ge0\). The baseline already gives
\[
 2(r+1)Q\,\mathbb E_* W\ \ge m .
\]
Indeed the term \(2(r+1)M\) uses this law directly. The other term \(2rP+2I\) follows by taking the uniform terminal law and charging the excess terminal density at the pointwise lower value. The previous residual estimate integrates the constant \(I/Q\) against \(R-1\). There is an additional nonnegative term \(2(r+1)Q\,\mathbb E_*[(R-1)W]\) in the numerator before the factor \(10^5N/V\). This term need not vanish when \(I=0\).

Take any \(y\) with \(2(r+1)Q W\le y\) uniformly. Define
\[
 S=\sum_{i=1}^K\frac{1-x_i}{k_i+1},\qquad B=\prod_{i=1}^K(k_i+1).
\]
The expansion of the product implies \(R-1\ge S\). For every \(\lambda\ge0\),
\[
 2(r+1)Q\,\mathbb E_*[(R-1)W]
 \ge \lambda m-y\,\mathbb E_*[(\lambda-S)_+]
 \ge \lambda m-\frac{yB\lambda^{K+1}}{(K+1)!}.
\]
The first inequality uses \((S-\lambda)2(r+1)QW\ge-y(\lambda-S)_+\). For the second, put \(v_i=(1-x_i)/(k_i+1)\), with Jacobian \(B\), and extend the nonnegative integral to the entire positive orthant. The simplex of sum at most \(z\) has volume \(z^K/K!\). Integrating over \(0\le z\le\lambda\) gives the claimed moment. Independence of \(W\) from the density is unnecessary.

## Bounding the remainder uniformly

Let \(H_{\circ}\) be the parent level at the all-high corner, using only candidates eligible throughout the cell. It is in units of \(1/(8N)\), before clipping. Decreasing any earlier coordinate by at most one lowers the chosen candidate by at most four level units. Throughout the box the parent level is therefore at least \(H_{\circ}-4K\). The child level is at most \(5N\). Applying the argument floor to both values can only shorten the distance. Put
\[
 \gamma=5N-H_{\circ}+4K,\qquad
 p_0=\max\!\left(b,\frac{H_{\circ}-4K-8(s+K)}{8(r+1)}-1\right)
\]
with \(s=\sum k_i\) over the first \(K\) indices, \(b=1\) at even depth and \(b=2\) at odd depth. The true parent argument is at least \(p_0\), and the argument distance is at most \(\gamma/(8r)\). Thus
\[
 \Delta\le \phi\left(p_0+\frac{\gamma}{8r}\right)-\phi(p_0)
 \le \frac{\gamma}{8r}\begin{cases}2&D\ \mathrm{even},\\1&D\ \mathrm{odd}.\end{cases}
\]
This follows from monotonicity and concavity of \(\phi=-F\) or \(f\), using its right derivative at the domain floor. Also \(\Delta\le2\). In the program, take the least of those upper bounds in units of \(Q\), rounded upward. For the two-point difference lower \(p_0\) to the table mesh, raise the distance to the mesh and add 4000 units for both table errors. Omit this option if the second argument exceeds 12. Call the resulting integer \(J\) and use \(y=2(r+1)(J-I)\). When \(m>0\), necessarily \(y\ge m>0\).

## Directed arithmetic

Only use this method on entirely distinct indices and \(m>0\). These restrictions make the volume a full product, and \(B\) equals the preceding denominator divided by seven. Define
\[
 \rho=\left\lceil \frac{2^{32} B K^K}{(s+K)^K}\right\rceil,\qquad
 v=\left\lceil \frac{y\rho}{2^{32}}\right\rceil .
\]
The arithmetic-geometric mean inequality gives \(0<\rho\le2^{32}\) and \(v\le y\). Hence \(v\) bounds \(yB(K/(s+K))^K\) from above. With \(\lambda=j K^2/(64(s+K))\), let \(L=64^K(K+1)!\), \(A_j=j(jK)^K\) for \(j=0,\ldots,96\). The following is a nonnegative lower numerator for the additional term:
\[
 e=\left\lfloor
  \frac{K^2 \max_{0\le j\le96}\{jmL-vA_j\}}{64(s+K)L}
 \right\rfloor .
\]
Indeed substitution into the simplex bound gives each option, and \(j=0\) gives zero. The successive differences of \(A_j\) are increasing, so the maximum is reached at the largest \(j>0\) with \(v(A_j-A_{j-1})\le mL\), or zero if none. The program uses binary search. The separate small-grid verification tries every \(j\), and also tests the unrelaxed simplex inequality with the unrounded \(yB\).

The new candidate is obtained by adding \(e R_0\) to the v14 refined numerator before multiplying by \(10^5N\) and dividing by \(VR_0\). Take the greater of the resulting floor and the previous v14 payment. The v6 exclusions are applied to the difference of the two full payments. On tied cells both payments are unchanged.

For the allowed production denominators, \(s+K\le K N/4\) and the largest bound on \((s+K)^K\) is \(1200^6<2^{62}\). The quantities \(C,A,m,y\) are at most \(4Q(r+1)<2^{55}\), and \(L<2^{49}\), \(A_j<2^{62}\). The products \(y\rho\) and \(2^{32}BK^K\) fit signed 128 bits. The product \(vA_j\) uses at most 117 bits. The maximum score multiplied by \(K^2\) is nonnegative and below \(2^{117}\). The scale product \(Q\gamma\) is below \(3\cdot10^{17}\). The extra numerator \(e\le(96/64)(K/5)m\le1.8m\) since \(s+K\ge5K\). The v14 numerator bounds in compact/grids/ranges.md therefore remain within signed 128 bits on replacing the density multiplier 2.3 by 4.1. With the same replacement the per-bin bound on the ordinary grids is below \(5.4\cdot10^{18}\), still less than \(2^{63}\).

## Reproduction

From this directory, supply the path to the v6 selected cubes on standard input.

~~~sh
g++ -O3 -std=c++17 -fopenmp layer.cpp -o layer
OMP_NUM_THREADS=1 ./layer 4 200 <../../v6/third/selected.txt
python3 -B check.py ../../v6/third/selected.txt
~~~

The five columns are leading grid indices, sum of prior v14 payments, sum of revised payments, and difference on disjoint cells. The first two sums use every cell. The last column alone measures the eligible additional amount before multiplying by the pair weights.

## A diagnostic using the finite box

The auxiliary test logic.py independently rebuilds the eligible masks at the upper corner for every positive surplus in the 200 grid. It checks the earlier strict activity conditions, prefix products and order, and recomputes the threshold by enumerating all 97 choices. It then uses the exact box integral at that choice. By inclusion-exclusion in the positive orthant,
\[
 \mathbb E_*[(\lambda-S)_+]
 =\frac{B}{(K+1)!}\sum_{J\subseteq\{1,\ldots,K\}}(-1)^{|J|}
 \left(\lambda-\sum_{i\in J}\frac{1}{k_i+1}\right)_+^{K+1}.
\]
Indeed the integral on a translated orthant follows by shifting the coordinates indexed by \(J\) through their individual upper limits. This test uses integer arithmetic after clearing denominators. It confirms that the simpler orthant estimate gives a valid lower price for each checked instance. The diagnostic uses no added credit from this comparison.

~~~sh
python3 -B logic.py ../../v6/third/selected.txt
~~~

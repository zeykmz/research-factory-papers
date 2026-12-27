# Direct integration on unit sections

The main check uses the very same directed rational mass bounds, computed by enumerating each of the 8,650,910 sorted fine sections individually. A second, shorter check uses moments about the centroid and gives a slightly wider enclosure.

## Symmetric sums for each cell

For a unit section let \(k_i\) be the left indices, \(j=1000-\sum k_i\), \(1\le j<r\), and \(M\) the product of the factorials of the multiplicities of equal **fine** indices. Use \(Q=2^{48}\), \(A_i=\lceil Q/k_i\rceil\), \(B_i=\lfloor Q/k_i\rfloor\). For the upper calculation put \(G_i=A_i\), \(C_i=A_i\) in even degree and \(C_i=B_i\) in odd degree. For the lower calculation interchange \(A_i\) and \(B_i\) everywhere. The symbol \(G_i\) does not depend on degree.

For a partition \(\lambda\) of degree \(m\), let \(m_\lambda(C)\) denote the sum over the distinct permutations of the exponents, padded by zeros to the number of variables. The entry of upper.txt or lower.txt after the partition code is the integer
\[
 T_{r,j,\lambda}=\sum_{\mathbf k}\Delta\frac{r!}{M}
       \left(\prod_i G_i\right)m_\lambda(C)
\]
over these sections at fixed \(r,j\). For example code 211 denotes exponents \(2,1,1\) and all remaining exponents zero, and 0 denotes the constant. To adjoin a variable, either its exponent is zero, or it takes one of the distinct positive parts \(d\) of \(\lambda\). Multiply the prefix term for \(\lambda\setminus\{d\}\) by \(C_i^d\), add the options, then multiply by \(G_i\). This gives the recurrence in fine.cpp, which uses GMP integers throughout the polynomial operations.

The traversal starts from sorted coarse labels. If the largest height seen so far is \(W\), a new height \(v\) increases the untruncated deficit by at most \(v-(v+W-10^5)_+\le10^5-W\). This yields the pruning bound even for the empty prefix with \(W=0\). All remaining coarse lists of positive deficit meeting the open section have length 4 or 5. Expand each label into individually sorted fine indices. The last fine index must leave a residual between 1 and \(r-1\). Appending a repeated index at run length \(l\) multiplies the multiplicity denominator by \(l\). Hence each sorted positive fine section occurs once with its required weight. All index sums are below 8001, all unscaled deficit operations have magnitude below \(4\cdot10^6\), and the final coefficient \(\Delta r!/M\) is at most \(4\cdot10^5\cdot120\).

For \(\lambda\) padded by zeros let \(I_\lambda(j)\) be the integral of the corresponding monomial on \(\sum x_i=j,\ x_i\in[0,1]\), dropping the last coordinate. Compute it by convolution. A factor \(x^k\) on the unit interval equals \(x_+^k-\sum_{p=0}^k\binom{k}{p}(x-1)_+^p\) away from endpoints. Convolving the normalized powers \(x_+^k/k!\) adds their degrees plus one, and shifts add. Thus
\[
 \prod_{k\in\lambda}\left(k! z^k-u\sum_{p=0}^k\binom{k}{p}p! z^p\right)
    =\sum_{a,b}c_{ab}u^a z^b,
\quad
 I_\lambda(j)=\sum_{a<j,b}c_{ab}
 \frac{(j-a)^{r-1+b}}{(r-1+b)!}.
\]
In this product retain the zeros. Section symmetry makes the same integral apply to every distinct permutation. The contribution before the alternating sign in degree \(m\) and length \(r\) is exactly
\[
 \frac{1000}{10^5 r!Q^{r+m}}\sum_{j,\lambda\vdash m}T_{r,j,\lambda}I_\lambda(j),
\]
with \(j\) running separately from 1 to \(r-1\). The script checks the integral of \((\sum x_i)^m\) against the constant \(j^m\) times the volume at every degree through five.

## Check about the centroid

For an independent enclosure set \(y_i=x_i-j/r,\ b_i=(k_i+j/r)^{-1}\) and \(z_i=b_i y_i\). Use the same section with uniform probability. Write \(\sigma_m=E y_i^m\) and \(S_m=\sum b_i^m\). The moments above give \(\sigma_2,\sigma_3\). The central second and third moments in increasing order of \(j\) are as follows.

| Length | Second | Third |
|---|---|---|
| 4 | 3/80, 3/40, 3/80 | 1/160, 0, −1/160 |
| 5 | 2/75, 58/825, 58/825, 2/75 | 4/875, 72/9625, −72/9625, −4/875 |

Write \(h_m\) for the complete homogeneous polynomial. Since \(\sum y_i=0\), for different positions the moments \(E y_1 y_2, E y_1^2y_2, E y_1y_2y_3\) are respectively \(-\sigma_2/(r-1),-\sigma_3/(r-1),2\sigma_3/((r-1)(r-2))\). Expand the polynomials to obtain
\[
 \begin{aligned}
 E h_1(z)&=0,\\
 E h_2(z)&=\sigma_2\frac{(2r-1)S_2-S_1^2}{2(r-1)},\\
 E h_3(z)&=\sigma_3\frac{(3r(r-2)+2)S_3+S_1^3-3(r-1)S_1S_2}{3(r-1)(r-2)}.
 \end{aligned}
\]
The product \(\prod(1+z_i)^{-1}\) lies between \(1-h_1+h_2-h_3\) and this expression plus \(\sum z_i^2/7500\). For the lower bound note that the fourth derivative of \(\prod(1+t z_i)^{-1}\) on \(0\le t\le1\) is nonnegative. This follows by representing the product as \(E\exp(-t\sum z_i E_i)\) with \(E_i\) independent exponential variables of mean one. Differentiation four times is justified by \(|z_i|\le1/120\).

For the upper bound put \(p_m=\sum z_i^m\). The positive and negative parts of the \(y_i\) each have sum at most \(j(r-j)/r\le1.2\), since \((x_i-j/r)_+\le x_i(1-j/r)\). Also \(\sum y_i^2\le j-j^2/r\). Thus \(\sum|z_i|\le.02,\ |p_1|\le.01,\ p_2\le1/12000\). Now
\[
 24h_4=p_1^4+6p_1^2p_2+3p_2^2+8p_1p_3+6p_4 .
\]
Using \(p_1^2\le5p_2,\ |p_3|\le p_2/120,\ p_4\le p_2/120^2\) bounds \(h_4\) by \(p_2(11\cdot.01^2+3/12000+8\cdot.01/120+6/120^2)/24\). The absolute tail from order five is at most \(3p_2\cdot.02^3/(1-.02)\), by \(h_2(|z|)\le 3p_2\) and \(h_{m+1}(|z|)\le.02 h_m(|z|)\). These two bounds sum to less than \(p_2/7500\).

The center.cpp traversal runs over all fine indices directly with a fixed \(j\). Bound \(10^{12} b_i\) between its integer floor and that floor plus one. In the two displayed moment formulas bound positive and negative terms separately, reversing endpoints for negative third moments. Round the two terms outwards at scale \(10^{16}\), and add the upper remainder \(\sigma_2 S_2/7500\) with the same rounding. The density at the centroid, multiplied by the section volume and the weight correction, is
\[
 \frac{\Delta V r^r}{100(r-1)!M\prod (r k_i+j)}
\]
where \(V\) is the volume times \((r-1)!\). Round this factor outwards at \(10^{26}\), multiply by the preceding bounds, then round again at \(10^{26}\).

All these calculations fit signed 128 bits. The scaled power sums \(S_1,S_2,S_3\) are below \(4.2\cdot10^{10},3.5\cdot10^{20},3\cdot10^{30}\), and the cubic numerator including the moment numerator is below \(3\cdot10^{34}\). The denominator in the last display is at most \(100\cdot24\cdot120\cdot1000^5\) by the arithmetic and geometric means. The numerator after scaling is below \(3.1\cdot10^{34}\) for four labels and \(1.38\cdot10^{36}\) for five. Before multiplying by the moment estimate divide by at least \(600\cdot480^4\) or \(2400\cdot600^5\), respectively. The multiplier is below \(2\cdot10^{16}\) by a checked assertion, so even this intermediate product is below \(2\cdot10^{37}\). The rounded per-section contributions are below \(2\cdot10^{21}\) and there are fewer than \(10^7\) of them.

## Reproduction

Run from this directory with Python 3.11 and assertions enabled. The second command also needs GCC with GMP development headers. Replace WEIGHTS with the path to the v9 weights file.

~~~sh
python3 -B fine.py
python3 -B fine.py WEIGHTS
~~~

The first command checks the section moments, combines the stored integer sums, and compares the enclosure with the wider one from the central moments. The second also recompiles the independent traversals, regenerates upper.txt, lower.txt and center.log, and requires byte agreement on each file.

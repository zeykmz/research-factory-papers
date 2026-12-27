# Switched credits for step weights

## Scope

Use integer bin heights \(W(k)\) with common denominator \(D\), \(1\le D\le100000\) and \(0\le W(k)\le D\). The index \(k\) is the left endpoint of a thousandth interval, \(120\le k<1000\). On the sorted product section with indices \(k_1\le\cdots\le k_r\) define
\[
 \Delta=\left(\sum_i W(k_i)-D-
 \sum_{i<l}(W(k_i)+W(k_l)-D)_+\right)_+ .
\]
The exterior weight is \(\Delta/D\). The program evaluates a **lower bound on the saving** from the uniform switched price \(K=3.232508270266\) for \(r=4,5\). It uses the regional estimates, slots and terminal subtractions of v4, with their analytic justification in the distribution supplements. No exterior height enters any of those estimates. Any other product lengths with nonzero deficit require their own mass bound and price. The program gives them no credit.

Let \(M\) be an upper bound on the weighted mass of the product sections to which \(K\) applies, including the four- and five-factor sections. If the last output column has entries \(c_4,c_5\), the bound on their contribution together with any remaining sections included in \(M\) is
\[
 K M-10^{-18}(c_4+c_5).
\]
The preceding column is a weaker control on the same cells. Only the last column is used.

## Weights and cell prices

Put \(j=1000-\sum k_i\). A section of positive volume has \(1\le j<r\). Its labelled exponents are \((k_i+x_i)/1000\) with \(x_i\in[0,1]\) and \(\sum x_i=j\). For all cuts at integer thousandths the exterior weight is constant up to null faces. The product measure has density \(1000/\prod_i(k_i+x_i)\) in the first \(r-1\) coordinates. Divide by \(\prod_a m_a!\), where \(m_a\) is the multiplicity of index \(a\). This uses the full labelled slice before division even when a rule distinguishes positions within a tied run. The volume of that slice is \(V/(r-1)!\), with successive values \(V=1,4,1\) at four factors and \(V=1,11,11,1\) at five.

Use the v4 estimates for the mean credit on this slice with the reference density \(w_0=\prod_i(k_i+j/r)^{-1}\). In brief, write \(w(x)=\prod_i(k_i+x_i)^{-1}\). Jensen's inequality gives \(Ew\ge w_0\) and \(w/w_0\ge(121-r+j)/121\) pointwise. A guaranteed common credit can therefore be taken in full at \(w_0\). A nonnegative excess over the common part can be taken at the latter density ratio times its mean. The single or split slot estimates apply this inequality separately to each disjoint regional saving. The regional maximum replaces its competing method on the whole region. Their sum plus the terminal rebate competes with the direct price and its possible chords as complete alternatives on the slice. The exterior factor \(\Delta/D\) is constant and nonnegative throughout this comparison, so all inequalities survive multiplication. The regional savings retain the v4 normalization independent of \(D\).

Indeed, each factor of the density ratio is at least
\[
 (k_i+j/r)/(k_i+1)\ge 1-(1-j/r)/121.
\]
Multiply and use Bernoulli's inequality. For the two-bin splits use \(119/242\) times the excess at four factors, and \(118/121\) times \(8/11\) or \(3/11\) at five. The direct-price chord uses \((121-r+j)/121\). The v4 controls replace 121 by 126. A slot with left index below 125 is omitted. The terminal table has zero rows for indices 120 through 124, so those entries provide no improvement over the common starting level. All other applicable subproducts remain available.

Specifically, let \(q\) be the integer credit at scale \(10^{12}\), obtained by subtracting the selected price from \(10^{12}K\). The v4 derivation bounds the integrated saving below by the slice volume times \(1000w_0 q/10^{12}\) before multiplying by the weight and correcting the multiplicities. Hence the integer added for this cell is
\[
 \left\lfloor\frac{10^6\,1000\,\Delta\,V\,r^r\,q}
 {D(r-1)!\prod_{i=1}^r(rk_i+j)\prod_a m_a!}\right\rfloor .
\]
This formula retains the v4 direction of rounding, including at a tie. The terminal computation uses the same 50 subintervals. All possible integer levels \(H\) there lie between 36000 and 37500 after taking the maximum with the fallback, by \(d(n)=\min(1-n,(2+3n)/5)\le5/8\). The code precomputes the v4 rounded expression for every subinterval and every such level. It determines the maximum level before looking up the expression. No monotonicity of a rounded value is needed.

## Exact enumeration and bounds

The first sorted index lies in \([120,249]\) since \(\sum k_i<1000\) and \(r\ge4\). The next index cannot exceed the remaining sum divided by the number of remaining positions. For a chosen prefix write \(P\) for the untruncated deficit of this prefix and \(A\) for its largest chosen height. Adding height \(x\) increases \(P\) by at most \(x-(x+A-D)_+\le D-A\). Thus with \(s\) positions remaining the prefix can be discarded if \(P+s(D-A)\le0\). This argument permits nonmonotone weights.

For the last two indices of sum \(b\), partition the integers \(120\le k\le b/2\) into maximal consecutive runs with \((W(k),W(b-k))\) constant. Each run intersects the order restriction \(k\ge k_{r-2}\) in at most one interval. Subtract all interactions with the prefix and one mutual interaction for the two new heights. The resulting deficit is the same throughout that interval. Evaluate individual cell prices only when it is positive. The construction partitions the possible continuations without deletion or duplication of any positive cell.

The v4 bounds on the price calculations are unchanged. In particular \(C<.055\) in ordinary units bounds the individual table inputs, and the stored slot entries are truncated at \(2\cdot10^9\). The sum of 10400 such entries fits signed 64-bit arithmetic. Both split calculations use signed 128-bit products. For the added weight calculations, partial deficits have magnitude at most \(16D\), and \(0\le\Delta\le4D\). With \(q\le 4\cdot10^{12}\) the numerator displayed above is below \(10^{32}\), and the denominator lies between \(6\cdot480^4\) and \(10^5\cdot24\cdot120\cdot5000^5\). There are fewer than \(7\cdot10^{12}\) cells even by choosing the first \(r-1\) indices freely. The total of the nonnegative quotients is below \(3\cdot10^{33}\). Signed 128-bit arithmetic suffices for the products and the total.

## Reproduction

The input starts with \(D\), followed by lines of two integers giving the left endpoint in thousandths and the weight numerator. The first endpoint is 120 here or 125 for the v4 control, the endpoints increase strictly, and a final line of two integers \(1000\) and \(0\) closes the last interval. The file named `control.txt` gives the original v4 weight. The output rows after the header give the number of factors, positive cell count, control credit and selected credit. Both credits are integer numerators at scale \(10^{18}\).

Run from this directory with Python 3 and GCC. Set the first script argument to the directory containing the original v4 switched sources and logs.

~~~sh
OMP_NUM_THREADS=2 python3 -B replay.py ../prior/prior/prior/prior/switch --original --scale
OMP_NUM_THREADS=2 python3 -B replay.py ../prior/prior/prior/prior/switch --weights ../weights.txt
~~~

The script rebuilds the v4 table by default. With `--table PATH` it accepts an existing little-endian production table after checking its SHA-256 digest. The argument `--expected FILE` compares the weighted run with a recorded output byte for byte. With the original weight the required positive cell counts are 1,247,838 and 6,538,694. The selected credits are 354,437,874,638,098 and 37,120,488,783,142. Rescaling the input by 14,285 multiplies both \(\Delta\) and \(D\) by this integer, leaving every floor unchanged.

The second implementation, independent_switch.cpp, visits coarse positive profiles and then expands their sorted offsets, reversing the order of subproduct masks. It recomputes the regional maximum, terminal rebate and direct chord from the underlying v4 table and sector files. At the production weight it agrees with average.cpp on all three output lines. Its nonnegative partial totals fit in 64 bits since they are bounded by the previously evaluated totals, and its cell products use signed 128-bit arithmetic. The replay script requires agreement for the v8 input.

# Switched products on the full section

We use the seven-unit weight and the levels proved in the preceding notes. All values in this section are normalized by \(2C_2x/\log^2 x\). The direct result is
\[
 \limsup_{x\to\infty}\frac{\pi_2(x)\log^2 x}{2C_2x}
 \le 3.174338094656696315 < 3.174339 .
\]
Here \(\pi_2(x)\) counts twin pairs by their smaller member. The distribution argument and the finite bounds have different verification requirements. The proof uses the stated results of Pascadi and Maynard and the transfer proved in the distribution supplement. It requires no external table of switched coefficients. A second calculation with additional inputs gives the smaller number in §3 below.

## 1. Integrating every proper subproduct

The previous refinement gives a direct cost \(2/d(n)\) on \(1/3<n<2/5\) for a pair of factors, where \(d(n)=\min(1-n,(2+3n)/5)\). The proof works unchanged for the exponent \(n\) of any nonempty proper subproduct. To see this, group the selected prime coordinates into the first variable of [P, Proposition 4.4] and the others into the second. Each coefficient is bounded by \(r!\) by unique factorization. Normalize the sequences before applying the proposition. Roughness follows from the lower cutoff \(1/8\). For small test moduli fix all selected primes but one. A common divisor of the fixed product and the test modulus gives zero for both terms in the discrepancy. For the remaining tuples use the prime number theorem in progressions for the last prime, on an interval of length at most the scale divided by the fixed product. The estimate is obtained by differencing endpoint estimates on the ambient scale. Summing over the fixed primes costs at most a fixed power of the logarithm. For an extra coprimality restriction, excluding products divisible by primes dividing its modulus costs \(O_r(\tau(d')N/X^{1/8})\) at first-variable scale \(N\) by integer counting. The argument for large test moduli and the square-prefix splitting are as in the preceding proof. In particular the first variable need not be shorter than \(X^{1/3}\). The relevant inequalities are (4.15) of [P] itself.

Write \(Nt_i=k_i+u_i\) on a grid of denominator \(N\), now denoting the grid size. Restrict to the section \(\sum t_i=1\), and let \(j=N-\sum k_i\) with \(1\le j<r\). For a subset of size \(m\) with index sum \(a\), the tight closed range of \(Nn\) on this section is
\[
 [l,h]=[a+\max(0,j-r+m),\ a+\min(m,j)].
\]
This follows by allocating the sum \(j\) between the subset and its complement, each coordinate having capacity one. Define
\[
 L=\max\big\{3N,\ \max_{\mathrm{subsets}}\min(5(N-h),2N+3l)\big\}.
\]
A uniform switched cost is \(10N/L\). For \(L>3N\) the maximizing subset is fixed per cell and has exponent strictly in the useful interval. The saving relative to the baseline is \(10(L-3N)/(3L)\).

For finite \(x\), first discard products below \(x/(\log x)^A\) for fixed sufficiently large \(A\). Then \(\sum t_i=1+o(1)\), so the endpoint error disappears within the fixed slack. When applying a discontinuous price table, omit strips of width \(\epsilon\) about all price boundaries and use cost \(10/3\) on them. Each nontrivial proper subset sum varies along the section by moving one selected coordinate against one unselected coordinate. Thus the strips have vanishing section measure as \(\epsilon\to0\). This also justifies ignoring internal cell boundaries and the degenerate sections \(j=0,r\). The argument uses only finitely many cells at a time.

The density \(\prod t_i^{-1}\) is convex since its logarithm is convex. By permutation symmetry the centroid of the section is \(u_i=j/r\). Jensen's inequality gives a lower bound for its mass. Write \(E_{rj}=\sum_{a=0}^j(-1)^a\binom{r}{a}(j-a)^{r-1}\) for the slice-volume numerator. For a sorted cell tuple, let \(p\) be the product of factorials of multiplicities of identical indices. The lower contribution for any nonnegative cost saving \(s\) is
\[
 \frac{D\,N\,E_{rj}\, r^r}{7\,p\,(r-1)!\,\prod_i(r k_i+j)}\,s .
\]
The factor \(1/p\) follows by taking all \(r!/p\) labelled permutations and dividing by \(r!\). This is the same as dividing by the bin factorials in the original unordered sum. Here \(D\) is the integer deficit in the first note. We take only \(r=4,5\), and all omitted savings are nonnegative.

## 2. The direct comparison

The implementation in unified.cpp rounds every nonnegative contribution down separately in units of \(10^{-18}\). The direct sum is the fourth field of the output and uses no price data. The independent program check_direct.py recomputes this field from integer arithmetic alone. The sections for \(r=4,5\) have volume numerators \((1,4,1)\) and \((1,11,11,1)\), respectively.

| Grid | Four-factor saving | Five-factor saving |
|---:|---:|---:|
| 400 | 0.001656553306827111 | 0.000195750554468064 |
| 1000 | 0.001748192507158125 | 0.000207250261458526 |

On grid 1000 exactly 1213397 and 6512971 sorted cells have positive deficit and nonzero section. Subtract the fine savings from the unmodified switched bound after both Buchstab steps. In units of \(10^{-18}\) the calculation is
\[
\begin{aligned}
&3195955232627237977-11253927391292950\\
&\qquad-8407767810632061-1748192507158125\\
&\qquad-207250261458526=3174338094656696315 .
\end{aligned}
\]
These replace the earlier pair-only savings. The upper bound already falls to \(3.176293537425312966\) before either switched improvement.

## 3. Additional comparison under Mingus's price inequalities

Here and in §4 we explicitly assume the estimates in [Mingus, HYBRID](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/HYBRID.md). The numerical data in rows.txt are fields 1, 6, 7 and 9 of [prices1.csv](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/prices1.csv). The last three fields are scaled by \(10^{12}\). They are an upper price for sifting to 0.2, a lower bonus from the next range and an upper price for primality. The first and last have been rounded up, the bonus down. Off the table use \((3.246034,0,3.246034)\). The uniform cost \(K=3.237328\) for every positive deficit follows from the individual-factor argument in the preceding refinement.

For each subset take the largest upper entries and the smallest bonus across all rows meeting the interior of its range. Minimize each upper entry over subsets and maximize the guaranteed bonus. Denote the resulting numbers by \(U,V,P\), respectively. Two valid costs under these premises are
\[
 K_1=\min(K,P),\qquad K_2=\min(K_1,U-V).
\]
The two subsets for \(U,V\) may differ since the first sifted count and the subtracted range are separate counts on the same box. The bonus is never taken off a prime price. One can also just use \(K_1\). Beginning with switched cost \(3KS/10\) where \(S=.096948235740\), use the same section lower bounds with savings \(K-K_i\). These are alternatives to the entire direct switch calculation. Grid 1000 gives
\[
 \begin{aligned}
 K_1\text{ method} &\quad 3.173117794069420117,\\
 K_2\text{ method} &\quad 3.173112103139756006 .
 \end{aligned}
\]
The last two fields in each output row give the saving numerators. The alternative using \(K_2\) is the strongest numerical transfer here and has the most external dependencies.

## 4. A control calculation holding the published cuts fixed

For a separate comparison use [Mingus's own weight and transfer](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md). The original ledger was rerun using its verification script with the ledger option. This reproduced 3.176882036027, below the stated 3.176883. It recomputes the price combinations, the fourth and twofold terms and the final payment. It uses upstream tables as inputs. We matched all 420 rows of the numerical transcription. This test does not establish the external distribution lemmas or recompute every source integral.

For reproducibility set \(L=100000\), with band edges \(12313,16300,21000,26231,27420,L\) in these units. Let \(a,b,c,d,e\) be the band multiplicities, \(k=a+b\). Here the deficit is the negative part of
\[
 4+[a=0]-3k-2c-d+\binom{k}{2}+ac+(a-1)_++b[a>0].
\]
The mass for a sorted list of bands is the integral of the density in §1 over its labelled section, times the deficit divided by the product of all band factorials. Use the original uniform cost \(K\). The program clip.cpp credits savings only on the four- and five-factor parts. It splits the first \(m=r-1\) variables on a grid of integer step 50 or 100, clipping at each band edge. The dependent last variable is clipped to both its band and the interval allowed by the first \(m\) ranges. Every subset or its complement avoids the dependent variable, so the corresponding bounds follow by interval addition and reflection about \(L/2\).

For integer bounds \([l_i,h_i]\) let \(w_i=h_i-l_i\), \(T=L-\sum_{i\le m}l_i\). Inclusion-exclusion gives the volume in the independent coordinates as
\[
 \frac{\sum_{S\subseteq[ m ]}(-1)^{|S|}
 [(T-l_r-w_S)_+^m-(T-h_r-w_S)_+^m]}{m!\, L^m},
 \quad w_S=\sum_{i\in S}w_i.
\]
On complete cells use Jensen at the midpoint. On partial cells use the reciprocal product at the separate upper endpoints. Account for the permutations of independent cells within bands by their multinomial coefficients, leaving the last coordinate fixed. Round down per sorted cell at scale \(10^{18}\). The respective total savings for \(K_1,K_2\) are \(0.002546694132073589\) and \(0.002587471899030215\). With no other changes the original transfer becomes
\[
 \begin{aligned}
 &\big(15.430528360332+.003450184851+K\cdot.192421369233\\
 &\quad-\text{saving}-2(.032613540979+.011307568449\\
 &\quad+.031272407291+.009975512705)\big)/5+10^{-10}.
 \end{aligned}
\]
The respective upper endpoints are 3.176804975823851167 and 3.176796820270459842. These comparisons do not enter the direct result.

All calculations above are reproducible with the commands in the package. For the integer implementations use the documented grids with assertions and signed-overflow traps enabled. Intermediate products in the two grid sums use signed 128-bit integers. For example, the largest possible positive-part input in a clipped volume is at most \(4\cdot200\). With the profile multiplicity at most 24, deficit at most 15 and a scaled price difference below \(2\cdot10^{11}\), the clipped numerator is at most \(15\cdot24\cdot(24\cdot200^4)\cdot10^5\cdot32\cdot10^6\cdot2\cdot10^{11}<2^{127}\). The section computation has \(r\le5,\ N\le1200\) and uses smaller numerators.

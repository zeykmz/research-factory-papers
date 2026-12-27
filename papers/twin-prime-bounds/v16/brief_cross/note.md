# A single extraction on the product side

This calculation concerns the alternative bound starting with \(10M_*/3\) for the original exterior deficit. It saves **2463565713407567** units of \(10^{-18}\) against that price. The regional product-side prices in the longer argument replace the same event and cannot receive this credit as an additional deduction.

## Two choices on the whole section

For \(r=4,5\) sort the \(r\) lower thousandth indices \(k_i\), writing the product exponents as \((k_i+x_i)/1000\). Use the full labelled section \(0\le x_i\le1,\ \sum x_i=j=1000-\sum k_i\), \(1\le j<r\). Equal indices retain distinct labels until after integration. With \(W_i\) the supplied integer height at \(k_i/1000\), use
\[
 z=\left(\sum W_i-10^5-\sum_{a<b}(W_a+W_b-10^5)_+\right)_+ .
\]
Only positive \(z\) matters. Apply the product localization theorem of v14 with unit coefficient on each profile. Multiply by \(z/10^5\) after the bound, including when this number exceeds one. As in the compact argument, omitted profiles keep the uniform price. Repeated primes and inputs at most \(X/\log^6 X\) have negligible contribution.

For each nonempty proper subset of \(m\) positions, put \(a=\sum_{\rm subset}k_i\). Its exponent \(n\) satisfies
\[
 l=a+\max(0,j-r+m)\le1000n\le a+\min(j,m)=h.
\]
Every such interval has width one or two. Let \(d(u)=\min(1-u,(2+3u)/5)\). Work in level units \(1/60000\) and set
\[
 D=\max\{36000,\ \max_{l,h}\min(60000-60h,24000+36l)\}.
\]
For \(40\le s\le208\), define
\[
 H_s=\max\left\{30000+30s,\quad
         D\,\mathbf 1_{D>36000},\quad
         \max_{l,h}\min(60000-60(h+s+1),24000+36(l+s))\right\}.
\]
These last three alternatives are guaranteed lower bounds on the available total levels \(T(t)=(1+t)/2,\ d(n),\ d(n+t)\), respectively, on \(s/1000\le t<(s+1)/1000\), multiplied by 60000. The second alternative is ignored if it equals zero. Each alternative that uses a subset may fix one maximizing subset for the entire interval and labelled section.

Let \(S(y)\) denote the sift of the product shifted by minus two, and \(S_t(y)\) the corresponding cofactor sift after prescribing the prime with exponent \(t\). The prime indicator is at most \(S(.209)\) after the initial removal. The two choices are a direct upper bound at \(D/60000\), or the expansion
\[
 S(.209)=S(.040)-\sum_{.040\le t<.209} S_t(t).
\]
The summation is over primes. In both cases all credits refer to integrated estimates under the common labelled section measure.

For the initial term \(S(.040)\), take a smallest cell label with guaranteed exponent \(n<.26\), which exists since the smallest exponent on the section is at most \(1/4\). Use capacities \((n-2\delta,0,.49-n+2\delta)\). Both distribution exponents are \(.98+4\delta\). The two free groups fit the ordered upper support by its square tests. This term thus costs at most \(25F(12)\), since \(.49/.040>12\) and the upper function decreases.

For a level \(J\) just below the chosen guarantee \(d(n+p)\), with \(p=0\) or \(p=t\), use capacities
\[
 (n-2\delta,\ J-n+2\delta-p,\ p).
\]
The two exponents are \(J+n+p+2\delta\) and \(5J-3(n+p)+10\delta\). They are below 1 and 2 with the required margins by taking \(\delta\) sufficiently small after the level loss. Every winning guarantee exceeds \(1/2\), so \(n+p<1/2\) and the middle capacity is positive. When \(p=t\), place the prescribed prime in the last group. Otherwise put it in either free group with room since \(2t<J\) on the lower-active part. In the direct upper bound there is no prescribed prime. For the fallback \(T(t)\) choose a smallest cell label and use \((n-2\delta,t,J-n+2\delta-t)\). Positivity holds since \(T(t)-t\ge.3955\), and the exponents are \(2J-t+4\delta,\ 2J+3t+4\delta\). Here \(1+4t\le1.836<2\).

All remaining tail factors fit greedily in the two free groups by the square inequalities. A lower bound for \(S_t(t)\) requires both supports. Use only \(J>3t\), giving the first lower-tail square test \(J-t>2t\). Even cubic tests imply the remaining lower-tail tests by order, and odd cubic tests imply the upper-tail tests. Where the guarantee does not exceed \(3t\), use zero. Thus one designated product subset works for every required tail on a piece. Apply the signed integrated theorem on compact interiors at fixed slack, then let the slack tend to zero. The section limit and boundary strips are as in the compact product argument. If \(D=36000\) its direct price provides no positive credit, so a direct placement for this fallback is unnecessary.

## Directed endpoints

Write \(M=200000,\ Q=10^{12}\), and let \(F_i,f_i\) denote the integer tables from the delayed trapezoidal recurrence in v14. At each node the error in table units is at most 25. Indeed, on each integrated delay branch the variation of the derivative is at most 2. The scaled integral remainder is at most \(Q/(4M^2)=6.25\), with flooring and past errors covered by \(s+6.25+25(s-2)\le25s\) on \(2\le s\le12\). The elementary nodes have error at most one.

The direct price is \(\lceil 2Q\cdot60000/D\rceil\) since \((D/60000)/.209\) is between 1 and 3. For the first-factor price write \(H=H_s\) and \(B=H/60000\). The saving from one interval is at least
\[
 \int_{s/1000}^{(s+1)/1000}f(B/t-1)\frac{dt}{t^2}
 =\frac{1000F(H/(60s))}{s}
 -\frac{1000F(H/(60(s+1)))}{s+1}.
\]
The formula holds across \(B=3t\) since the integrand vanishes on the inactive part and \(xF(x)\) is constant through 3. For endpoint index \(u\), use the upper integer \(\lceil1000(F_{\min(12M,\lfloor HM/(60u)\rfloor)}+25)/u\rceil\). The lower integer is \(\lfloor1000(F_{\lceil HM/(60u)\rceil}-25)/u\rfloor\), replacing the entry by \(f_{12M}\) above \(12M\). These directions follow from \(f(12)\le F(x)\le F(12)\) for \(x\ge12\) and monotonicity. Subtract the positive part of the lower left endpoint minus the upper right endpoint from \(25(F_{12M}+25)\) for each interval. This gives the first-factor upper price.

Take \(q\) as the positive part of \(3333333333333\) minus the lesser of the two integer prices. The leading constant is the floor of \(10Q/3\), so it only reduces the credit. Use the greater credit per section, never their sum.

## Section integration

The product \(\prod(k_i+x_i)^{-1}\) is log-convex and the labelled section has mean coordinate \(j/r\) by permutation symmetry. Jensen's inequality therefore gives the reciprocal lower bound \(r^r/\prod(rk_i+j)\) for the mean. Projection deleting one label gives section volumes \(V_j/(r-1)!\) with numerators \(1,4,1\) or \(1,11,11,1\), by simplex inclusion-exclusion. Division by the factorials of equal-index multiplicities \(m_i\) is valid for the full labelled integral. The product event and exterior coefficient are invariant under these permutations. In units of \(10^{-18}\) the integer credit is
\[
 \left\lfloor
 \frac{z\,10^9 V_j r^r q}
 {10^5(r-1)!\prod_i(rk_i+j)\prod_i m_i!}
 \right\rfloor .
\]
Only nonnegative credits are integrated against that density bound.

## Independent computation

The program fixes \(r,j\), enumerates sorted integer indices, and determines the last from the section sum. For a fixed \(s\), the shifted candidate is increasing in \(l+s\) on its first arm and decreasing in \(h+s\) on its second. Widths \(h-l\in\{1,2\}\) put the integer split at \(l+s=373,374\) in both cases. Sorting by \((l,h)\) also sorts \(h\) weakly, because increasing \(l\) by one cannot decrease \(h\). The best pair of each type is therefore adjacent to the split. Scanning \(s\) downwards moves that split only forward. The program checks 6890 sections against direct maximization over every subset at every index.

The delay accumulators and section products use signed 128-bit integers. The absolute numerator of any credit is at most \(4\cdot10^5\cdot10^9\cdot11\cdot5^5\cdot4\cdot10^{12}<10^{32}\). The denominator is at most \(10^5\cdot24\cdot(5\cdot640+4)^5\cdot120<10^{27}\). Each endpoint numerator is below \(1000(2Q+26)\) and 169 endpoint differences together fit signed 64 bits. Row and grand totals use signed 128 bits and are range checked on output. With fewer than \(10^{10}\) section index choices even before testing positivity, the denominator lower bound \(10^5\cdot6\cdot480^4\) suffices for the accumulated totals. For the choice count one may bound the unsorted prefixes by \(\binom{400+4}4\) or \(\binom{520+3}3\), with four or three values of \(j\), respectively.

Rows give \(r,j,k_{\min}\), positive-deficit sections, sections with \(q>0\) before flooring, the first-only total, the direct-only total and the chosen total.

| Length | Sections | Positive credit | First only | Direct only | Chosen |
|---:|---:|---:|---:|---:|---:|
| 4 | 1567829 | 1512724 | 2328551153869427 | 1682718093383814 | 2328782944757564 |
| 5 | 7083081 | 7083081 | 134762303898532 | 125568465008375 | 134782768650003 |

The 710 rows give a combined credit of 2463565713407567. The separate Python count enumerates coarse weight labels and uses offset polynomials to recover each fine count by minimum index, including repeated minimum labels. The following commands use a single thread.

~~~sh
g++ -std=c++17 -O3 merged.cpp -o merged
./merged <../../v14/compact/base/weights.txt >rows.txt 2>merged.log
python3 -B check.py --full
~~~

The checker accepts alternate input paths with --weights and --rows. The optional full run repeats the calculation with the undefined-behavior sanitizer.

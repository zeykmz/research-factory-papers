# A secant bound for one prescribed triple

The integral and placement assumptions are those of the v9 triple deduction. Take \(a=3/25\) and \(.120\le z\le y\le x<.140\). Write \(s=x+y+z\),
\[
 T(b)=\min((1+b)/2,1-3b/2),\qquad
 J=\max\{T(x+y),T(x+z),T(y+z)\}.
\]
For a positive gap \(v=J-s-2a\), the prefix square tests have left sides at most \(.280,.420,.560\). The omitted singleton has square test at most \(.280<1-J\). As \(J>.600\), the selected pair can be used at levels just below \(J\) and above \(s+2a\). Both ordered tail supports satisfy the square tests. With the same localization and removal of margins as in v9, the lower integral for one unordered triple is the integral of
\[
  K((J-s-2a)_+)\frac{dx\,dy\,dz}{xyz},
  \qquad K(v)=\frac{2\log(1+v/a)}{2a+v}.
\]
Here \(0\le v\le 5/8-5a=1/40\), so the elementary formula for \(f(2+v/a)/a\) applies throughout. The designated pair realizes a bound for this triple only once.

## Ordered boxes and their means

Use a denominator \(N\) divisible by 1000 and put \(A=aN\). A fine box has **lower** indices \(i\ge j\ge k\) between \(120N/1000\) and \(140N/1000-1\). First integrate the exact symmetric integrand on the full box. The fraction in the required order is \(1/M\), where \(M\) is the product of the factorials of the multiplicities of equal indices. Coordinate permutations within a tied run preserve the whole box and the exact integrand. The diagonals have measure zero. Any coefficient constant on the ordered coarse block can be extended by the same constant to this box. We can therefore take a fixed, possibly asymmetric, pair as a lower estimate on the **whole box** before dividing by \(M\). Restricting that fixed pair to the ordered simplex and assuming the same symmetry for it would require separate justification.

On the full box use independent uniform offsets \(U,V,W\in[0,1]\). For one fixed pair let \(p\) be the sum of its two lower indices, \(l\) the third index, and \(S=p+l\). The gap in units of \(1/(6N)\), before taking a positive part, is
\[
 H=L(p+U+V)-6(S+2A+U+V+W),\quad
 L(q)=3(N+q)-12(q-N/4)_+.
\]
The slopes with respect to the two selected offsets are \(-3\) or \(-15\), and the slope with respect to the remaining offset is \(-6\). Thus the greatest and least values are at the all-zero and all-one corners. Write
\[
 h_1=L(p)-6(S+2A),\quad
 h_0=\max(0,L(p+2)-6(S+2A+3)).
\]
The mean of the *unclipped* gap is
\[
 b=L(p+1)-6(S+2A)-9-2\,\mathbf 1_{p+1=N/4}.
\]
Indeed the only interior crossing of the break point occurs at \(p+1=N/4\). Then \(\mathbb E(U+V-1)_+=1/6\), obtained by integrating over the triangle \(U+V>1\), so the correction is \(12/6=2\). At an endpoint crossing the affine formula is exact. Independently, with \(t=p-N/4\), the mean of \((t+U+V)_+\) is
\[
 \frac{(t+2)_+^3-2(t+1)_+^3+t_+^3}{6},
\]
by two integrations. The recomputation uses this finite difference.

Maximize \(b\) over the three pairs. At equal values retain the first pair in the order \(i+j,i+k,j+k\). If the maximum is nonpositive, use zero. This also validates the original shortcut when \(8(S+2A)\ge 5N\), since then even the largest possible corner gap is nonpositive. Otherwise the chosen variable \(H_+\) lies in \([h_0,h_1]\) with \(h_0\le b<h_1\) and \(\mathbb E H_+\ge b\). This last inequality allows boxes crossing zero to be included without assigning a negative ordinate anywhere.

## Secant, association and scaling

For \(t=v/a\), apart from a positive constant the function is \(\log(1+t)/(2+t)\). Its derivative has numerator \((2+t)/(1+t)-\log(1+t)\) and denominator \((2+t)^2\). The numerator is positive on \([0,5/24]\) by \(\log(1+t)\le t\), and its derivative is \(-1/(1+t)^2-1/(1+t)\). Hence \(K\) increases and is concave. The secant on the two endpoints, evaluated at \(b/(6N)\), bounds \(\mathbb E K(H_+/(6N))\) below. This follows by integrating the lower chord and using its nonnegative slope and \(\mathbb E H_+\ge b\).

The reciprocal product density and \(K(H_+/(6N))\) are both nonincreasing in every offset. Their covariance is nonnegative under the product law. For one variable, twice the covariance is the expectation of the product of the two differences evaluated at independent copies. Induction by conditioning on the last variable proves the assertion in three dimensions, since the conditional means remain nonincreasing. By independence and convexity the mean of the reciprocal density, including the box volume, is at least
\[
 \frac{1}{(i+1/2)(j+1/2)(k+1/2)}
 =\frac{8}{(2i+1)(2j+1)(2k+1)},
\]
with all three positions retained even for equal indices. The lower integral is therefore at least this factor times the secant value divided by \(M\).

For an integer endpoint \(h\), put \(d=12A+h\), \(u=h/d\), \(Q=10^{13}\). The exact ordinate is \(24N\operatorname{atanh}(u)/d\). At \(0\le u<1\) all omitted terms of the series are nonnegative. Use
\[
 t_0=\left\lfloor\frac{24NhQ}{d^2}\right\rfloor,
 \quad t_m=\left\lfloor\frac{t_{m-1} h^2}{d^2}\right\rfloor,
 \quad F_h=\sum_{m=0}^3\left\lfloor\frac{t_m}{2m+1}\right\rfloor.
\]
Then \(F_h/Q\le K(h/(6N))\). Insert both lower endpoint values into the secant at \(b\), using nonnegative interpolation weights. With
\[
 g=\left\lfloor\frac{F_{h_0}(h_1-b)+F_{h_1}(b-h_0)}{h_1-h_0}\right\rfloor,
\]
the integer credit in units of \(10^{-18}\) is
\[
 \left\lfloor\frac{800000\,g}{M(2i+1)(2j+1)(2k+1)}\right\rfloor .
\]
The factor 800000 equals \(8\cdot10^{18}/Q\). All floors are taken on nonnegative quantities. The coefficient on a coarse block is applied separately. The corresponding exterior cost must still be accounted for.

## Integer ranges and independent checks

For \(N\le60000\), \(h\le .15N\le9000\), \(d\le95400\), and \(h_1-h_0\le36\). All level, offset and index expressions fit signed 32 bits. Use signed 64 bits for \(d^2\) and the cubic finite differences. Since \(\log(1+t)\le t\), \(K(v)\le v/a^2\le125/72\). Thus each endpoint integer is below \(1.74\cdot10^{13}\), and the interpolation numerator is below \(6.3\cdot10^{14}\). The production products \(24NhQ\), \(t_m h^2\) and \(800000g\) fit signed 128 bits. The last may exceed signed 64-bit range. The entire nonnegative sum is at most \(10^{18}(125/72)(.020/.120)^3<10^{16}\), so summing rounded credits fits signed 64 bits. The number of visited fine boxes is at most \(1200^3\).

The independent program precomputes all endpoint values by GMP rational operations, also checking the unrounded four-term series directly. It evaluates the two affine arms separately at each corner and obtains the mean from finite differences of cubes. It visits all coarse blocks, scans fine indices in reverse order without the sum cutoff, and preserves the tie rule by visiting pairs in reverse order and replacing the selection on equality. It subtracts a ceiling from the upper ordinate to form the chord floor. The program checks that every endpoint times 800000 fits unsigned 64 bits before using that type for the final divisions. The identity \(\lfloor\lfloor y/D\rfloor/M\rfloor=\lfloor y/(DM)\rfloor\) for positive integers \(D,M\) permits the two denominators to be applied separately.

Each mesh has 1540 ordered coarse blocks. The code checks the positive-cell count and the integer sum on every block, including omitted blocks with both entries zero. The last three columns count positive-mean cells on which the chosen pair crosses the break point, the untruncated lower endpoint is negative, or fine indices tie, respectively. These three classes can overlap.

| Mesh | Positive blocks | Zero blocks | Positive cells | Unweighted integer sum | Crossing | Clipped | Tied |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5000 | 461 | 1079 | 43942 | 70365814141552 | 1875 | 1140 | 3017 |
| 20000 | 468 | 1072 | 2750649 | 70399364033931 | 30000 | 18133 | 48495 |
| 60000 | 468 | 1072 | 73898614 | 70401355627583 | 270000 | 162971 | 436914 |

For a 64-bit Linux host with GCC and GMP, compile with assertions enabled. Pass the production row file as the second argument to verify all entries, or leave it out to generate the independent rows alone.

~~~sh
g++ -O3 -std=c++17 independent.cpp -lgmpxx -lgmp -o independent
./independent 60000 s60000.txt > reconstructed.txt
cmp reconstructed.txt s60000.txt
~~~

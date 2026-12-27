# Reweighting the short final factors and depths eight and nine

The lower sums here **replace** the corresponding six terms of v5, Parts IV and V, carried into v6. They retain the same analytic levels and all cell tests. At depths four through seven the last factor is restricted to \(.001\le t_D<.020\). At depths eight and nine the full designated last-factor range of v5 Part V is used. All six require the first three exponents to satisfy
\[
 .2\le t_1<.25,\quad t_2<.18,\quad t_3<.125.
\]
The signed correction proof in Part III justifies retaining the extension from .120 to .125 together with the full third correction. Thus these are disjoint from the active replacements on \(t_1<.2\) and from any inactive replacement of a third term, since the earlier third term must be active. At the same depth the short terms are separate from the moment sums with \(t_D\ge.020\). At distinct depths the differences telescope between successive analytic levels, independently of which numerical cells are credited. As in v5 the differences are nonnegative, from decrease of \(F\) at even depth or increase of \(f\) at odd depth.

## Two nonnegative parts

Let \(d\) denote the common denominator in weights.txt. Write \(W_i\) and \(W_j\) for the numerators on the first and second cells and let \(W_0\) be the minimum over the first-coordinate range. For \(W_j+W_0\ge d\) write
\[
 \frac{(W_i+W_j-d)_+}{d}
 =\frac{W_i-W_0}{d}+\frac{W_j+W_0-d}{d}.
\]
If the condition fails discard both terms. For the supplied weights \(d=100000,\ W_0=36977\), and the second-coordinate minimum is 69293. Hence the split is exact everywhere on this domain. With \(C=BN\), the first lower index \(i\) selects the bin at \(i/C\). The second upper index \(j\) selects the bin at \((j-1)/N\). Both grids are multiples of 200, so each cell lies in a constant bin up to null faces. The weights stay constant on all permutations within tied runs of middle indices.

## Directed evaluation

Use \(R=2^{60}\), let \(y_2=j,y_3=k,\ldots,y_{D-1}=v\) be the middle upper indices, and let \(p\) be the product of the factorials of their tied-run lengths. Replace the middle mass in v5 by two integers on every retained tuple.
\[
 M=p\prod_{a=2}^{D-1}y_a,\qquad
 z_1=\left\lfloor\frac{7R}{M}\right\rfloor,\qquad
 z_2=\left\lfloor\frac{7R(W_j+W_0-d)}{dM}\right\rfloor .
\]
Successive divisions by the indices and run lengths implement these floors exactly. Sum the two components separately over the same eligible tuples as in v5 at fixed \(i,k,v,S\), where \(S=\sum y_a\), to obtain \(Z_1,Z_2\). With \(q\) the nonnegative integer from the v5 slice rule at the relevant depth, credit
\[
 \left\lfloor\frac qR
 \left(Z_2+\left\lfloor\frac{(W_i-W_0) Z_1}{d}\right\rfloor\right)\right\rfloor
\]
in units of \(10^{-18}\). The factor seven in the two masses cancels the divisor seven already included in \(q\). Every rounding is downward on a nonnegative term. With the old weights \(W_0=W_i=3,\ d=7\) the first part vanishes and the second reproduces the original integer mass exactly. No further scaling applies to the output.

For bounds on integer sizes, \(7R<2^{63}\). The first weighted product before division by \(d\le10^{12}\) uses signed 128-bit arithmetic. Thereafter the individual middle masses fit signed 64 bits. Each cumulative mass and their combined value are bounded by the sum of the unrounded \(7R/M\), since the total normalized weight is at most one. For \(m=D-2=2\), fixing \(k\) gives an upper bound in units of \(R\) of \(7\sum_{a=3}^{576}1/a\,/3<14\). For \(3\le m\le5\) fix \(k,v\), drop the other constraints apart from order and use the remaining factorials of tied runs. This gives
\[
 \frac7{3^2}\frac{(\sum_{a=3}^{576}1/a)^{m-2}}{(m-2)!}<30 .
\]
For \(m=6,7\) the analogous bound replaces \(3,576\) by \(5,432\) and is again below 30. These bounds follow also from the integral test. By v5, \(q<2.6\cdot10^{18}\), so even \(q\cdot30R<2^{127}\). Products of cumulative masses by weight numerators, final products and totals use signed 128 bits. The latter sum has fewer than \(3200^2\cdot 16000\cdot 3200\) grouped terms, each below \(30\cdot2.6\cdot10^{18}\). The final conversion to 64 bits has an explicit range check.

## Reusing the last-coordinate sum

For fixed \(D,N,B,k_0\), the inner response depends on the indices only via \(v,i,S+\ell,H\), where \(H\) is the integer upper parent bound from v5. The third index \(k\) enters that response only via \(H\). Within each block of fixed \(v\), cache the response by \(i,S+\ell\) (or \(i,S+\ell-m\)) and require an exact match of \(H\) on every reuse. Neither the slice weights nor the middle masses are cached by this rule. The sum is invariant under interchanging the loops over \(k\) and \(v\).

At odd depths there are two additional necessary inequalities before a last index \(r\) can contribute. Write \(h=i+B(S-m+\ell)+B+1\) and \(z=Bv\). The child lower level in units of \(1/(8C)\) is \(V=\min(4(C+i+r),8C-12(i+r+2))\). Therefore
\[
 V>8(h+z+r+1),\qquad V>8(h+3(r+1))
\]
require all four bounds
\[
 r<C+i-2(h+z+1),\quad 5r<2C-3i-2h-2z-8,
\]
\[
 5r<C+i-2h-6,\qquad 9r<2C-3i-2h-12 .
\]
The program uses these to shorten the loop and retains the original tests as well. For a positive upper bound \(ar<b\), the exclusive upper integer endpoint is \(\lceil b/a\rceil\). Nonpositive bounds admit no eligible \(r\).

## Verification

The grouped program sum.cpp uses the threshold prefix sums of v5. The independent program direct.cpp enumerates lower indices on \(N=200\), checks complementary inequalities and representative parent bounds, reconstructs multiplicity by pairwise equality and evaluates the two masses by full denominators. It uses no prefix sums or cached slice responses. Both programs use the same sieve recurrence. The small cases cover three parameter settings per depth. The file reference.txt contains the original v5 rows, and v5.txt gives the old weights on the necessary bins. Both implementations match those eighteen rows and the eighteen new rows in coarse.txt.

Run the following in this directory with Python 3, GCC, C++17 and OpenMP, keeping assertions enabled. The second command additionally repeats the six production sums. The default input is weights.txt in the parent directory. The option --weights accepts another path to the same data.

~~~sh
python3 verify.py
OMP_NUM_THREADS=4 python3 verify.py --full
~~~

The five fields of fine.txt are depth, middle denominator \(N\), multiplier \(B\), lower cutoff index \(k_0\) and integer numerator. The three entries of sum.txt give depths four through seven, depths eight and nine, and the combined deduction.

| Depth | Middle denominator | First and last denominator | Cutoff index | Lower numerator |
|---:|---:|---:|---:|---:|
| 4 | 2400 | 12000 | 3 | 12360585255 |
| 5 | 1600 | 6400 | 2 | 32187945849099 |
| 6 | 1600 | 6400 | 2 | 109545813894817 |
| 7 | 1800 | 7200 | 2 | 676149987956230 |
| 8 | 1200 | 8400 | 3 | 245429088019285 |
| 9 | 800 | 9600 | 3 | 171318098799379 |

The combined deduction for these six terms is **0.001234643295104065**. Only these six production rows are used.

# Section density correction

Consider an ordered set of interval labels for the factors of a complete product, with all positions distinguished before division by label multiplicities. Write the exponents in thousandths. For the \(i\)-th interval use lower endpoint \(\ell_i\), width \(b_i\) and offset \(y_i\). On the limiting product section the sum is exactly 1000, so \(h=1000-\sum_i\ell_i\). We work after passing to the limiting integral as justified in Part IV. A finite product need not have exactly this sum.

For offsets \(0\le y_i\le b_i\) with \(\sum_i y_i=h\), set \(L=\max_i\ell_i\). On every point of the labelled section,
\[
 \prod_i(1+y_i/\ell_i)\ \ge\ 1+\sum_i y_i/\ell_i
 \ \ge\ 1+h/L .
\]
Thus the entire old mass bound for that profile may be multiplied by \(L/(L+h)\). The volume, multiplicity and integer payment are unchanged. When several lower endpoints attain \(L\), the formula uses the ratio once. The estimate applies over the full section and preserves any permutations of equal labels.

In the grouped implementation keep the maximum small endpoint along with the index sum, and the maximum exterior endpoint along with the exterior data. A fixed coarse group permits at most five values for its maximum small endpoint. The extra common denominator can be taken as the least common multiple of 1 through 1000 since \(L+h\le1000\). In ratio.cpp the sorted direct enumeration instead replaces the **last** reciprocal by \(1/(L+h)\). The integer scaling uses separate least common multiples for this coordinate and for the preceding \(r-1\) endpoints. The normalization and price \(10/3\) remain unchanged.

At the chosen coefficients the two procedures agree on the full rational mass for every length. The 3,918,989 positive-volume sections give the following counts of positive payments.

| All labels | Small labels | Charged sections |
|---:|---:|---:|
| 5 | 3 | 12 |
| 5 | 4 | 172 |
| 6 | 5 | 3434 |
| 7 | 6 | 46255 |
| 8 | 7 | 1943 |
| 8 | 8 | 36269 |

Before the density correction the payment is at most 755364659465 units of \(10^{-18}\) after rounding up. Applying the correction and rounding once gives **525458586698** units. The old price is retained only as a comparison. For the two independent checks run the following commands from the mass directory in the archive.

~~~sh
python3 -B verify.py ../coefficients.txt --ratio
g++ -std=c++17 -O3 ratio.cpp -lgmpxx -lgmp -o ratio
./ratio ../prior/prior/weights.txt ../coefficients.txt
~~~

### A sharper enclosure of the switched sum

Run `python3 switch_linear.py 6000` using Python 3 with python-flint.
This calculation uses exact integer polynomial multiplication and rational
arithmetic. Decimals printed for individual rows are for orientation only.

Set \(N=6000, Q=2^{40}, K=N/8\). In a cell write \(Nt_i=k_i+u_i\),
\(0\le u_i\le1\), \(k_i\ge K\) and \(\sum_i u_i=d=N-\sum_i k_i\).
Define \(c_k=\lceil Q/k\rceil\) and \(y_k=\lfloor Q/(k+1)\rfloor\).
Convexity bounds each reciprocal by its chord. Consequently
\[
 \frac1{t_i}\le\frac{N}{k_i}\left(1-\frac{u_i}{k_i+1}\right)
 \le \frac{N c_{k_i}}Q\left(1-\frac{u_i y_{k_i}}Q\right).
\]
Thus the slope in the subtracted term has been rounded down before the
nonnegative bracket is multiplied by a rounded-up constant. Put
\(z_i=u_i y_{k_i}/Q\). Since \(0\le z_i\le u_i/K\), the product of
the brackets is at most
\[
 \exp(-\sum_i z_i)\le 1-\sum_i z_i+\frac{d^2}{2K^2}.
\]
The slice measure in coordinates \(u_1,\ldots,u_{r-1}\) is invariant
under coordinate permutations, so the mean of every \(u_i\) is \(d/r\).
The slice volume is \(A(r-1,d-1)/(r-1)!\), where \(A\) is the Eulerian
number. This is the cube-section formula from inclusion-exclusion, with
\(A(m,j)=(j+1)A(m-1,j)+(m-j)A(m-1,j-1)\) and \(A(0,0)=1\).
Only \(1\le d\le r-1\) matters.

For each bin form \(U=\sum_k c_k Z^k\) and \(V=\sum_k c_k y_k Z^k\).
For a labeled profile of bins multiply their polynomials \(U+eV\)
modulo \((e^2,Z^N)\), yielding \(A_0+e A_1\).
Writing \([Z^j]\) for coefficient extraction, an upper bound for the
profile integral is
\[
 \frac{N}{Q^r(r-1)!}\sum_{d=1}^{r-1}A(r-1,d-1)[Z^{N-d}]
 \left((1+d^2/(2K^2))A_0-\frac{d}{rQ}A_1\right).
\]
The factor \(N\) is \(N^r\) from the reciprocals times \(N^{1-r}\)
from the coordinate change. Multiplying by the profile weights
\(10D/(21\prod m_j!)\) and summing gives
\[
 S\le
 \frac{4856148208071115580364689198321357139728911915020556653218225598645059672747}
 {50090114286467195743686484146061739923709168476423797462747535806645770649600}
 < 0.096948235740 .
\]

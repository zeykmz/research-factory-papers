# An elementary interval for the baseline

The normalized functions satisfy \(F(s)=2/s\) for \(1\le s\le 3\), \(f(s)=0\) below 2, \((sf)'=F(s-1)\) above 2 and \((sF)'=f(s-1)\) above 3. In particular,
\[
 f(s)=\frac{2\log(s-1)}s \quad (2\le s\le4),\qquad
 8F(5)=\frac{16}5\left(1+\int_2^4\frac{\log(v-1)}v\,dv\right).
\]

Let \(a=1/8\) and \(D(t)=\min(5/8,1-3t/2)-t\). The six bins above \(a\) have weights \(6,5,4,3,2,1\). Their endpoints in thousandths are \(125,155,180,200,250,261,277\). In the original control the last two endpoints are \(265,275\). Write \(g=(w(t)+w(u)-7)_+\). By checking the endpoints of the active bins, \(D/a\) is in \([2.46,4]\), and \((D-u)/a\) lies in \([1.54,3]\) on \(a<u<t\) with \(g>0\). For the control these intervals become \([2.50,4]\) and \([1.46,3]\). Thus every function in the baseline is given by the displayed elementary formulas.

The single-factor contribution in a bin \(I\) is
\[
 -\frac{2w(I)}7\int_I\frac{\log(8D(t)-1)}{tD(t)}\,dt.
\]
For a second bin at or below \(I\) let \(l\) be its left endpoint, \(r\) its right endpoint when strictly below, and \(r=t\) on the diagonal. Integrating in \(u\) with
\(1/(u(D-u))=(1/u+1/(D-u))/D\)
gives the pair contribution
\[
 \frac{2g}7\int_I
 \frac{\log(r/l)+\log(8(D(t)-l))-\log(8(D(t)-r))}
 {tD(t)}\,dt.
\]
The diagonal formula already integrates the ordered triangle. The minus sign in the single term and the plus sign in the pair term come from the pointwise weight.

## Rational series

Each integral has the form \(\int\log L(t)/(d(t)e(t))\,dt\) for positive affine functions. For the base integral split \([2,4]\) into four equal parts. Otherwise use the original bins. Write \(t=x+hy\), where \(x\) is the midpoint and \(h\) the half-width. Factor each affine form into its midpoint value and \(1+qy\). The program checks that the three slopes \(a',b',c'\) for \(d,e,L\), respectively, have absolute value at most \(1/4\).

Set \(z=(L(x)-1)/(L(x)+1)\). Approximate \(\log L(x)\) by \(2\sum_{i=0}^{63} z^{2i+1}/(2i+1)\). The omitted tail has absolute value at most
\[
 R_0=\frac{2|z|^{129}}{129(1-z^2)}.
\]
The program checks \(|z|\le1/2\) and that the absolute approximation plus \(R_0\) is below 2. The nonconstant logarithm coefficients are \(-(-c')^k/k\). The coefficients of the reciprocal product begin with \(p_0=1\) and satisfy \(p_k=(-b')^k-a'p_{k-1}\). Multiply these series retaining total degrees below \(n=52\). The average over \([-1,1]\) is obtained by dividing each even coefficient of degree \(k\) by \(k+1\) and discarding the odd ones.

The error from the constant logarithm in the retained polynomial is at most \(16R_0/9\), using both geometric series in absolute value. For degree \(k\), the exact product of the three series has coefficient bounded by \(2\binom{k+2}{2}4^{-k}\). The absolute tail beginning at \(n\) is consequently at most
\[
 \frac{(n+1)(n+2)}{4^n}\left(1-\frac{n+3}{4(n+1)}\right)^{-1}.
\]
Multiply the average and error by \(2h/(d(x)e(x))\). Multiply each error by the absolute value of the outside coefficient before summing. All these operations use rational arithmetic.

Running `python3 -B baseline.py` gives the revised interval
\[
 3.050622034940289528742054\le B\le3.050622034940289528742055.
\]
Thus the upper numerator at scale \(10^{18}\) is **3050622034940289529**, a decrease of 13153592647 from the old numerical upper bound for these weights. The control gives **3050827121535336468** at the same scale. The calculation is independent of sieve tables. It changes no weights, regions or inherited levels.

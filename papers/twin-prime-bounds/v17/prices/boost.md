# Averaging the terminal gain and its excess cost

Use the same choices of \(J,K\) and the same bins as in the full calculation. Keep the earlier price on each interval as an alternative. Write \(A=12000+10s,\ B=A+10,\ L=60000J\) and \(a=A/60000,\ b=B/60000\). The changes here are purely integral estimates. They add no distribution hypothesis.

## The bins with rational ordinates

For \(q\ge107\), put \(u_0=q/1000\), \(u_1=(q+1)/1000\). If \(K>J\), define
\[
 G(v)=\frac{2(K-J)}{(J-v)(K-v)} ,\qquad G_0=G(.200+u_0).
\]
In the included region \(v=t+u<J\). Both factors \((J-v)^{-1}\), \((K-v)^{-1}\) have positive first and second derivatives there, so \(G\) is increasing and convex. The old lower value of the \(u\)-integral in this bin was \(G_0/(q+1)\), subject to downward rounding.

Split \(1/u=1/u_1+(1/u-1/u_1)\). For the first term use \(t\ge a\) and Jensen in the uniform \(u\)-measure. Its integral is at least \(G(a+(u_0+u_1)/2)/(q+1)\). For the second term use \(G_0\) and
\[
 \log(1+1/q)-1/(q+1)\ge \frac{1}{(2q+1)(q+1)}
 \ge\frac{1}{399(q+1)}.
\]
The first inequality follows from the midpoint lower estimate of the reciprocal integral. In the ratio \(G(a+(u_0+u_1)/2)/G_0\), each of the two factors is of the form \(d/(d-\delta)\), with \(\delta=a-.200+.0005\) and \(0<\delta<d\le.625-.200-.107=.318\). Its minimum occurs at the largest allowed \(d\). Therefore for every included bin the earlier lower value can be multiplied by
\[
 \left(\frac{19080}{19080-10s-30}\right)^2+\frac1{399}.
\]
A zero value stays zero. The discarded part of each original quotient is never used. These bounds hold for every \(t\) in the interval, including the shorter list of bins on an interval with \(J<3b\).

Let \(X,Y\) be the old sums at scale \(10^{10}\) over \(q<107\) and \(q\ge107\), respectively. Put \(d=19080-10s-30\) and
\[
 E=X+\left\lfloor \frac{Y(399\cdot19080^2+d^2)}{399d^2}\right\rfloor.
\]
The reciprocal mass of \([a,b]\) is at least \(2(b-a)/(a+b)\), so the benefit in \(10^{-12}\) units is at least \(\lfloor2000E/(A+B)\rfloor\).

## Averaged penalty

If \(J<3b\), keep the earlier requirement of a label allowing the last placement. With such a label the excess cost at \(t\) is bounded above by
\[
 C(t)=\frac{2(3t-J)_+}{(J-t)(.600-2t)}.
\]
Freeze the two factors in this denominator at \(b\), use \(1/t\le1/a\), and integrate the numerator exactly. One obtains
\[
 \int_a^b C(t)\frac{dt}{t}
 \le\frac{(3b-J)_+^2-(3a-J)_+^2}{3a(J-b)(.600-2b)}.
\]
In grid coordinates the upper integer at scale \(10^{12}\) is
\[
 P=\left\lceil
 \frac{10^{12}\cdot60000\{(3B-L)_+^2-(3A-L)_+^2\}}
 {3A(L-B)(36000-2B)}\right\rceil .
\]
Subtract \(P\) from the benefit and compare the result with the old nonnegative band price. Do this before the section floor. Multiplications for the new numerators use signed 128 bits. Since \(d\ge18560\), the rational multiplier is below 1.061 and the largest numerator and accumulated-price bounds in note.md remain valid with a multiplier of 1.07. Both the term \(E\) and its product with 2000 fit signed 64 bits.

The old direct gate \(D\le37135\) remains in boost.cpp. At this gate the active and total amounts are 15202254905254 and 26779241588336 units of \(10^{-18}\), respectively. The total improves the full version by 1336755159124 units. Only one version can be used.

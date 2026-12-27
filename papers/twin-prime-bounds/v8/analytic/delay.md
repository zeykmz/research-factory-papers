# The signed correction at cutoff 0.120

Write \(a=3/25\), \(H=5/8\), \(L(t)=\min(H,1-3t/2)\) and \(G(t,u)=(w(t)+w(u)-1)_+\). In the baseline \(B\) use the exact functions \(F,f\) divided by the cutoff, with residual levels \(H,L(t)-t,L(t)-t-u\) at the empty, single and pair terms. Let \(B_*\) use instead the following three expressions at the respective residual level \(d\) and cutoff \(y=a\).
\[
 \frac2d\left(1+\int_2^{d/y-1}\frac{\log(x-1)}x\,dx\right),
 \qquad \frac2d\log(d/y-1),\qquad \frac2d.
\]
The signed correction is
\[
 39460883328170979203\le 10^{24}(B-B_*)\le39460883328170979204.
\]
Thus the cost in units of \(10^{-18}\), rounded up, is **39460883328171**.

For \(B_*\) the elementary integration of v5 Part VI applies with the new cut. The empty integral ends at \(101/24\) and we give the final subinterval \([4,101/24]\) its own center. In the single term replace \(8d-1\) by \(d/a-1\). The pair antiderivative is unchanged. In baseline.py the checked radius of each normalized affine factor is at most \(1/4\), and \(|(c-1)/(c+1)|\le11/20\) at every logarithm center \(c\). We keep 84 terms of the inverse hyperbolic tangent series and degrees below 56 of the local product series. The omitted logarithm constant has error at most \(2|z|^{169}/(169(1-z^2))\), multiplied by at most \(16/9\) for the two reciprocals. At total degree \(m\) the absolute sum is bounded by \((m+1)(m+2)/4^m\), using \(|\log c|<2\). The geometric tail bound uses the ratio at \(m=56\). An independent complex ball quadrature checks all four intervals reported at scale \(10^{-24}\).

## Three applications of the delay equations

Let \(D_2,D_1,D_0\) be the exact expression minus the displayed substitute for the pair, single and empty terms respectively. Differentiating with respect to the cutoff, using equality on the initial ranges, gives
\[
 \begin{aligned}
 D_2(d,y)&=\int_y^{d/3} f((d-v)/v)\frac{dv}{v^2},\\
 D_1(d,y)&=\int_y^{d/4} D_2(d-u,u)\frac{du}{u},\\
 D_0(d,y)&=\int_y^{d/5} D_1(d-t,t)\frac{dt}{t}.
 \end{aligned}
\]
An integral with upper limit below its lower limit is zero. These formulas apply on \(d\ge y,2y,3y\), respectively. All nonzero corrections involve three variables at least \(a\) satisfying \(t+u+3v<H\). Thus both \(t,u<H-4a=.145\), where the reference level is \(H\) and \(w(t)+w(u)>1\).

Order the first two variables as \(t>u\), leaving \(v\) independent. The pair contributes \(G(t,u)\). In the single correction the prescribed coordinate may be either \(t\) or \(u\), and the other must precede \(v\) in increasing order. The empty correction has the two smaller variables in increasing order, both below \(v\). Consequently \(B-B_*\) is the integral of
\[
 \left[G(t,u)-w(t)\mathbf1_{u<v}-w(u)\mathbf1_{t<v}
                 +\mathbf1_{t<v}\right]
 f\left(\frac{H-t-u-v}{v}\right)\frac{dt\,du\,dv}{tuv^2}
\]
over this ordered domain. Ties have zero measure. The bracket vanishes for \(t<v\), equals \(w(u)-1\) for \(u<v<t\), and equals \(G(t,u)\) for \(v<u<t\).

## Reduction to rational polygons

Put \(h_0=H-t-u\) and define
\[
 Q(r)=\int_0^{\max(r,0)} f(2+s)\,ds.
\]
Changing variables to \(h_0/v-3\) integrates out \(v\). With measure \(dt\,du/(tuh_0)\), the resulting expression is
\[
 G(t,u) Q(h_0/a-3)-w(t) Q(h_0/u-3)+(1-w(u))Q(h_0/t-3).
\]
Use \(x=t/a-1,\ y=u/a-1,\ e=H/a-5=5/24\). For the three summands take \(z=0,y,x\) respectively and set \(p x+q y=x+y+3z\). In each case integrate on
\[
 0\le y\le x,\qquad p x+q y\le e.
\]
Write \(P=e-px-qy\), \(r=P/(1+z)\), \(R(r)=Q(r)/(3+r)\). Apart from its signed weight, each term becomes
\[
 \frac{R(r)}{a(1+x)(1+y)(1+z)}\,dx\,dy.
\]
In particular \(0\le r\le e\), so \(f(2+s)=\log(1+s)/(1+s/2)\) throughout the integration.

## Polynomial error and exact moments

Define \(c_0=d_1=0\) and
\[
 c_j=1/j+c_{j-1}/2\quad(j\ge1),\qquad
 d_k=(c_{k-1}/k+d_{k-1})/3\quad(k\ge2).
\]
The logarithmic series, integration and division by \(3+r\) give
\[
 R(r)=\sum_{k\ge2}(-1)^k d_k r^k.
\]
Here \(0\le c_j\le2\) and \(0\le d_k\le1\) by induction. After substitution, each term apart from the exterior factor \(1/a\) has the form
\[
 (-1)^k d_k P^k(1+x)^{-E}(1+y)^{-F},
\]
where \((E,F)\) equals \((1,1),(1,k+2),(k+2,1)\), respectively. Expand the two reciprocal powers by the binomial series. Keep exactly the terms with \(m=k+i+j\le N=40\), where \(i,j\) are the powers of \(x,y\) in those two expansions.

For fixed \(k,i,j\) the product of absolute binomial coefficients is at most \((m+1)m!/(k!i!j!)\). For example,
\[
 \binom{k+i+1}{i}=\frac{k+i+1}{k+1}\binom{k+i}{i}
 \le (m+1)\frac{m!}{k!i!j!}.
\]
The absolute sum at order \(m\) is therefore bounded by \((m+1)(P+x+y)^m\le(m+1)e^m\). Each polygon has area at most \(e^2/4\) and each signed weight has modulus at most one. The total omitted integral has absolute value at most
\[
 \frac{3e^2}{4a}\frac{e^{N+1}(N+2-(N+1)e)}{(1-e)^2}.
\]

For exact integration use \((X,Y)=(96x,96y)\). The five weight intervals have width 4 in these coordinates. Clip the corresponding squares by \(Y\le X\) and \(pX+qY\le20\). The script checks integral vertices at every intersection. For a counterclockwise polygon and consecutive vertices \(A,B\), the oriented triangle from the origin contributes to its \(X^iY^j\) moment
\[
 \det(A,B)\frac{i!j!}{(i+j+2)!}
 [s^it^j]\frac{1}{(1-A\cdot(s,t))(1-B\cdot(s,t))}.
\]
Indeed, parameterize by \(\alpha A+\beta B\) on the unit simplex and integrate \(\alpha^m\beta^n\) as \(m!n!/(m+n+2)!\). The oriented triangles add to the polygon. The coefficient of total degree \(k\) in the generating function is obtained by multiplying the degree \(k-1\) part by \(A\cdot(s,t)\) and adding \((B\cdot(s,t))^k\). Thus integer and rational operations suffice. The three printed polynomial contributions are diagnostics. Only their exact sum is rounded after adding the error bound.

## Retaining the earlier third-coordinate range

The signed correction above concerns the baseline alone. The actual third-coordinate range now ends at \(a\). The old tables may be used up to \(1/8\), with the current weights, because their **net** correction on the extra range is nonnegative. The following argument proves this before numerical rounding.

Write \(h=.001\), \(\Phi_+(d,y)=F(d/y)/y\) and \(\Phi_-(d,y)=f(d/y)/y\), taking the latter as zero when \(d\le2y\). For any prescribed prefix of exponent sum \(\sigma\), put \(d_*=H-\sigma\) and let \(d\le d_*\) be the available residual level. Define
\[
 \Delta_+(d,y)=\Phi_+(d,y)-\Phi_+(d_*,y),\qquad
 \Delta_-(d,y)=\Phi_-(d_*,y)-\Phi_-(d,y).
\]
Both differences are nonnegative on their respective domains. At an upper node with \(d\ge y\), or a lower node with \(d>2y\), the delay identities give
\[
 \Delta_\pm(d,y)=\Delta_\pm(d,h)+
 \int_h^y \Delta_\mp(d-z,z)\frac{dz}{z},
\]
where the child uses reference level \(d_*-z\). Increasing a child level from \(d-z\) to \(d'\le d_*-z\) gains exactly the decrease of its difference. Further gains are bounded by the remaining difference, by finite induction. An inactive lower bound can be upgraded directly from zero, at a gain no larger than \(\Phi_-(d_*,y)\), with the same induction after activation. No delay identity at an inactive lower bound is required.

Consequently every compatible choice of descendants or alternative third estimates gains at most the original third difference for each fixed triple, after integrating its descendants. Taking complete alternatives on separate regions and withdrawing every displaced gain preserves this assertion. Extra withdrawals only weaken the deduction. Multiplying by \(G(t,u)/(tuv)\ge0\) and integrating proves the nonnegativity of the net correction on \(a\le v<1/8\). Thus an upper enclosure of the entire correction less lower enclosures of its compatible deductions can be used unchanged in range. This argument does not use the extra range to pay for any part of \(B-B_*\).

## Direct three-dimensional verification

Integrate the two nonzero orderings directly in cubature.py with interval arithmetic. In this paragraph set
\[
 (t,u,v)=((96+x)/800,(96+y)/800,(96+z)/800).
\]
Let \(m=20-x-y\). Use \(0<y<10,\ y<x<20-y\). The positive region has \(0<z<\min(y,m/3)\), and the negative region has \(y<z<\min(x,m/3)\) when nonempty. Apart from the signed weight, the integrand is
\[
 \frac{800}{(96+x)(96+y)(96+z)^2}
 \frac{\log(1+d)}{1+d/2},\qquad d=\frac{m-3z}{96+z}.
\]
Split \(y\) at all integers. For \(x\) split at the weight boundaries \(4,8,12,16\) and the lines \(20-4y,(20-y)/4\) inside its interval. All ordering changes of these endpoints in the range occur at integer \(y\). The successive unit-interval substitutions for \(y,x,z\) are affine in each parameter separately, with Jacobian of degree at most two in each. We obtain 42 positive and 18 negative pieces.

For an explicit error bound introduce a complex scale \(r\) multiplying \(x,y,z\) in the denominators and multiplying \(m-3z\) in the numerator of \(d\). The coefficient of \(r^l\) has total degree at most \(l\) in \(x,y,z\). For \(|r|\le4\) all three linear denominators have modulus at least 16. Moreover
\[
 |d(r)|\le 4(20-3z)/(96-4z)\le5/6 .
\]
Thus the logarithmic quotient has modulus below 4 and the integrand below 1. Cauchy's estimate at radius 4 bounds the tail past degree 52 at \(r=1\) by \(4/(3\cdot4^{53})\). The tensor Gauss rule with 28 points per variable is exact up to degree 55 separately, hence on the retained polynomial times the Jacobian. The sum of the weights applied to the Jacobian is the volume. The error for the two regions, allowing for both integration and quadrature, is at most \(4\cdot20^3\cdot4/(3\cdot4^{53})\). The full direct evaluation plus this error lies strictly inside the same interval of width \(10^{-24}\).

As a further check, box.py uses three-dimensional endpoint bounds on a uniform grid. Divide by factorials for tied indices in each ordering. For \(d\ge0\) in this range, the midpoint and trapezoid rules for the convex reciprocal give
\[
 d/(1+d/2)^2\le f(2+d)\le d/(1+d).
\]
Use the upper corner for lower bounds and the lower corner for upper bounds, clipping negative excess to zero. These coarser rational enclosures contain the stated result.

## Reproduction

The following commands use the Python standard library. The second evaluates four additional orders of the series.

~~~sh
python3 -B delay.py ../weights.txt
python3 -B delay.py ../weights.txt 44
~~~

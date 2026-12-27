# Principal estimate and choice of weights

Use \(n=p+2\le X\), at cost \(O(1)\) in the original count. Set \(a=.120,\ h=.001,\ H=5/8\). Remove \(n\le X/\log^6 X\) and integers divisible by a square of a prime at least \(X^h\). This costs \(O_h(X/\log^6 X+X^{1-h})\) in actual counts with the bounded multiplicities used here. For survivors of the sieve to \(X^a\), let \(t_i\) be the exponents to base \(X\) of their prime factors, in decreasing order. Use \(D=100000\) and \(w=W/D\). Take \(W=D\) below \(a\), and zero from .282. The successive heights, on intervals closed on the left, are as follows.

| Start | Width | Numerators |
|:---|:---|:---|
| .120 | .005 | 90836, 88103, 86977, 85048, 83280, 81350, 79743, 77814 |
| .160 | .005 | 75884, 74116, 72186, 69293, 66720, 63023, 57395, 50000 |
| .200 | .005 | 50000, 50000, 50000, 50000, 42605, 42605, 40836, 39068 |
| .240 | .005 | 36977, 36977 |
| .250 | .001 | 34083, 33280, 31672, 30707, 29140, 27814, 26046, 25884 |
| .258 | .001 | 24116, 23794, 22186, 20579, 20257, 18650, 18650, 16720 |
| .266 | .001 | 16720, 14952, 14952, 14629, 13023, 13023, 11897, 11897 |
| .274 | .001 | 11093, 9164, 9164, 9164, 7395, 5628, 3537, 1607 |

Put
\[
 G(t,u)=(w(t)+w(u)-1)_+,\qquad
 R=1-\sum_i w(t_i)+\sum_{i<j}G(t_i,t_j).
\]
For a triple with each exponent in \([a,.140)\) write its bin indices \(i,j,k\) in decreasing order, using \(\lfloor200(t-a)\rfloor\). Let \(P\) sum the following numerators divided by \(D\) over unordered triples of distinct factors, counting all occurrences. Omitted indices have zero coefficient.

| \(ijk\) | 000 | 100 | 110 | 200 | 210 | 211 | 220 | 300 | 310 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Numerator | 46254 | 40203 | 52888 | 44324 | 47641 | 13488 | 42395 | 43360 | 46677 |

Our majorant is \(R+(-R)_+-P+(P-\max(R,0))_+\) on survivors and zero otherwise. It equals one on retained primes. The search for heights and coefficients was numerical. The proof uses the displayed integers only.

## The signed principal sum

Use the normalized upper and lower linear sieve functions \(F,f\) of v7 Part III, with \(F(s)=2/s\) through 3 and \(f(s)=0\) through 2. Write \(\Phi_+(d,y)=F(d/y)/y,\ \Phi_-(d,y)=f(d/y)/y\). Put
\[
 T(t)=\min((1+t)/2,1-3t/2),\qquad L(t)=\min(H,1-3t/2).
\]
Apply v8 Part II to \(R\) alone. For a prefix of primes of length \(j\), write \(S_j(y)\) for the count with cofactor free of primes below \(X^y\). Expand by the least prime identity
\[
 S_j(y)=S_j(h)-\sum_{h\le v<y}S_{j+1}(v),
\]
where \(v\) runs over exponents of primes. Stop at \(h\) or length three. The coefficients on the decreasing prefixes are \(1,-w(t),G(t,u),-G(t,u)\), the last one only at \(v<a\). This follows by distinguishing the number of factors at least \(X^a\) in the prefix. It also uses \(G(t,u)=w(t)\) for \(u<a\).

At \(h\) take the available total levels approaching .600 for the empty term and \(T(t)\) for the next two. The 435 positive pair rectangles with \(t\ge u\ge a\) satisfy
\[
 t+u\le.436,\quad t+4u\le1\ (t<.25),\quad
 5t+4u\le1.995\ (t\ge.25).
\]
The endpoint tests are in account.py. Thus \(2t<T(t)\) since \(t<.282<2/7\), and \(t+2u<T(t)\) in the interiors. The same inequalities for \(u<a\) follow from \(u<.120\). Also \(2u<1-T(t)\), since \(2T(t)\le1+t\). These are the prescribed-singleton tests of v8 Part IV, with boundary strips controlled as in Part IV here. At the endpoint comparison the residual levels exceed \(.064\) in the interiors, so the v2 factorial error is covered by \(2000(1+6+18)/64!<10^{-18}\), using \(\log(282)<6\). We charge one unit.

As in v8 the reference total levels \(H,L(t),L(t),L(t)\) reverse this identity through the delay equations. The resulting baseline is
\[
 \begin{aligned}
 B={}&\Phi_+(H,a)-\int_a^{.282} w(t)\Phi_-(L(t)-t,a)\frac{dt}{t}\\
 &+\int_{a<u<t<.282}G(t,u)\Phi_+(L(t)-t-u,a)\frac{dt\,du}{tu}.
 \end{aligned}
\]
Zero coefficients are omitted. Single arguments lie between \(59/24\) and \(101/24\). Positive pair arguments exceed 1 and are at most \(77/24\). The elementary integration of v8 Part III gives
\[
 3048924828741099644995269<10^{24}B_*<3048924828741099644995270.
\]
The correction to these elementary branches requires \(t+u+3v<H\) with all three variables at least \(a\). Hence \(t,u<.145\), where both weights coincide with v8. The signed correction \(B-B_*\) is therefore unchanged, at most \(39460883328171\) units of \(10^{-18}\).

## Which earlier terms remain

For \(t\ge.25\) the reference level agrees with \(T(t)\). Below .25 the actual third estimate uses \(H_0\) of v8 Part VI and its subsequent improvements. The third correction before deductions is
\[
 \int_{h<v<u<t<.25,\ v<a}G(t,u)
 \left[f((H-t-u-v)/v)-f((H_0-t-u-v)/v)\right]
 \frac{dt\,du\,dv}{tuv^2}.
\]
An unavailable lower estimate is zero. Throughout this range \(G\) is unchanged from v8. Thus the same calculations apply, with two changes. Part V removes the extra strip of the old tables, accounting for its descendants. Part VI replaces the fourth estimate on selected blocks. The other terms have the following combined numerator at scale \(10^{18}\) before strip truncation.

| Deduction | Numerator |
|:---|---:|
| Ordinary depths four through seven | 29464265194199893 |
| Earlier inactive gains | 663218636106502 |
| First remaining factor | 39063533678412 |
| Selected active terms with withdrawals and other fifth terms | 164517213931015 |
| Short last factors and depths eight and nine | 1234643295104065 |
| Depths ten and eleven | 13027959080235 |
| **Total** | **31578735832100122** |

## Full products

The negative part of \(R\) vanishes with at most two positive heights. A product of precisely three positive-height primes has size below \(X^{.846}\), covered by our initial removal. At most eight factors survive. The mass and section estimates of v8 Parts IX and X apply with the listed endpoints. In the reciprocal chord calculation all endpoints are multiples of \(1/6000\). For the section credits they are multiples of \(1/1000\). With a minimum exponent of .120, the density comparison still uses denominator 121, giving the coefficient \(119/242\) at four factors and \(118/121\) times the fractions \(8/11,3/11\) at five.

Sort the bin labels and divide by the factorials of their multiplicities in the full labelled integral. Two enumerations find 29,560 positive deficit profiles at four factors and 45,796 at five. All other lengths give zero on positive-volume sections. The resulting upper mass is at most \(28129973025601377\) units. For pricing we use its full rational bound in mass.txt. Independent offset counts recover 1,567,829 and 7,083,081 positive fine sections. Parts VII and VIII evaluate the price and competing credits. Part III gives a separate treatment of the shortfall introduced by \(P\).

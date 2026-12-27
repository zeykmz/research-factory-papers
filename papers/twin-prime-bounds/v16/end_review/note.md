# Independent checks on the switched terminal estimate

These checks address the terminal subtraction and its numerical enclosures, conditional on the signed localization theorem and the earlier labelled-product calculation. The full price is computed in end/terminal.cpp. The files in this directory give independent checks of the ordinate arrays and tests of the placements and interval choices.

## Signs and competing estimates

Use \(C=.600,\ c=.200,\ H=5/8,\ 1/5\le t\le5/24\). The old price in v13/switch is the maximum **saving** among a sum of regional credits plus the terminal credit, a guaranteed direct saving and a chord saving. Set \(K_*=3.231367129212\). Retain a section only when \(K_*D<2\). The direct saving is then negative. For an admissible subproduct interval \([l,h]\) in thousandths the smaller endpoint value of \(d(x)=\min(1-x,(2+3x)/5)\) is
\[
 \min(1-h/1000,(2+3l/1000)/5)\le D.
\]
Every chord interval used in v13 occurs among those tested for \(D\). Thus at least one endpoint of each candidate chord has a negative saving, before upward rounding of its cost. The chord rule requires two nonnegative endpoint savings. Only the regional plus terminal alternative survives here. This is why an increase in the terminal lower bound can be credited in full on these sections.

Both \(t\) and \(u\) are exponents of primes dividing the shift. The arithmetic term with just \(t\) prescribed has a minus sign. After extracting a smaller prime the child has a plus sign, so it needs an **upper** estimate. With \(d=J-t,\ m=\min(t,d/2)\), the exact lower-sieve model identity is
\[
 \frac{f(d/\beta)}\beta-\frac{f(d/t)}t
 =\int_{\beta}^{m} F((d-u)/u)\frac{du}{u^2}.
\]
Indeed \((sf(s))'=F(s-1)\) for \(s>2\), whereas \(f(s)\) vanishes through 2. For the initial choice \(\beta=.107\), one always has \(2<d/\beta<4\). Clearing the common logarithmic factor \(2/d\), the identity then reduces to
\[
 (d-\beta)/\beta=\max(1,(d-t)/t)\,
                 m(d-\beta)/(\beta(d-m)).
\]
The file points.py checks it exactly at the midpoints of all 50 intervals for all 1501 levels. For the final \(\beta=.035\), the delay identity is still exact. Some values of \(d/\beta\) exceed 12. This ordinate is eliminated symbolically and never evaluated in a table. The largest argument in an actual child query is \((.625-.200-.035)/.035=78/7<12\).

At \(J=.600,\ t=.201,\ u=.20025\) one has \(m=.1995\) and \((J-t-u)/u=265/267<1\). Extending the upper ordinate to that argument or integrating the model through \(t\) would be unjustified. The arithmetic child still occurs and must be paid for. The new upper estimate at residual level \(C-t-u\) and cutoff \((C-t-u)/2\) is \(2/(C-t-u)\), since \(F(2)=1\). Lowering the cutoff increases the sifted count. Integrating the upper estimate against \(du/u\) over \([m,t]\) and using \(u\ge(J-b)/2,\ t+u\le2b\) gives the stated penalty \(2(3b-J)_+/((J-b)(C-2b))\). When the extra placement does not exist and \(J<3b\), skip the proposed change on the whole interval.

In the exact identity the baseline value \(f(d/t)/t\) is at least the one used before the comparison, by monotonicity in the level. The older chord lower sum remains valid. The excess on the child bins minus the tail cost is uniform in \(t\) on each section interval. Take its positive part before multiplying by a lower bound for \(\int_a^b dt/t\). Using \((b-a)/b\) gives the integer factor \(1000/(60000b)\) when converting prices from \(10^{10}\) to \(10^{12}\). The retained positive gain is uniform in the label offsets too, so the previous Jensen lower bound on the section density applies in full including multiplicity factorials. A fresh floor on the added payment is safe because \(\lfloor x\rfloor+\lfloor y\rfloor\le\lfloor x+y\rfloor\). Sections with \(K_*D\ge2\) receive no additional payment.

## Child placements and partition

Use \(q=35,\dots,194\) for all eligible intervals. Here \(u<.195<(C-5/24)/2\), so \(u<m\) throughout their interiors. The remaining five bins, \(q=195,\dots,199\), are used only when \(J\ge3b\). In that case \(u<t=m\) throughout the interiors. Bin endpoints and \(u=m\) are boundary faces.

For a subproduct with \(l\le1000n\le h\), the level
\[
 L=\min(1-(h+q+1)/1000,(2+3(l+q)/1000)/5)
\]
is at most \(d(n+u)\). For one or two labels the width in these units is either 1 or 2. At \(L\ge.605\) the slot \(L-n-u\ge2L-1\ge.210>5/24\) holds \(t\). The last slot is occupied by \(u\). The other two can take the ordered upper tail after \(t\) is assigned. The alternative without a selected child subproduct uses \(p=t+u\), a smallest label \(n\le1/4\) and
\[
 L=\min((1+.200+q/1000)/2,\ 1-3(5/24+(q+1)/1000)/2).
\]
Thus \(L\le\min((1+p)/2,1-3p/2)\) and the capacities \((n,p,L-n-p)\) meet the limiting tests \(2L-p\le1,\ 2L+3p\le2\). If \(L\ge.605\) then \(p\le(1-.605)2/3\), whence \(L-p>1/4\). The second group holds exactly the prescribed pair. In both alternatives all tested children have \(L-t-u>u\) on compact interiors when used to improve \(J\).

At the extra cost level \(C\), grouping \(t\) alone in slot two leaves slots of sizes \(n,C-n-t\). For \(n\le.180\), slot three exceeds \(u\) since \(.600-.180>2(5/24)\). For \(.209\le n\le.390\), slot one exceeds \(u\), and \(C-.390-5/24>0\). The level tests here are \(2C-t\le1,2C+3t\le2\). They remain strict after reducing the total by a small amount and the first slot by a quarter of that amount. These explicit assignments work even at the example where a naive greedy square test would fail. The remaining upper tail has cubic support, hence each new entry fits one of the two free slots by the ordered square tests. The part with only \(t\) prescribed uses both split supports at \(J-t>2\beta\).

For the additional placement checks, points.py uses 12 positive label sections. Two are excluded by the whole-section comparison. Among the others the script exercises direct, singleton and fallback parent levels, the two cost assignments, both kinds of subproduct and the paired fallback. Each test shrinks the capacities, fills the prescribed slots and appends seven support entries. These examples check the inequalities at finite points. They do not replace the boxwise placement arguments. All label decisions depend only on the section indices or on the choice of a smallest label. With the levels fixed on each piece, remaining cuts are in the prescribed variables alone. Separate label and prescribed-variable boundary strips therefore suffice for localization.

## Directions on the fine child bins

Put \(x_L=(L-t-u)/u\) and \(P(x)=-x^2F'(x)/2\). On the required domain \(P\) is nonnegative and nonincreasing. Through 3 it equals 1. Above 3 the delay equation gives \(P=x(F(x)-f(x-1))/2\), hence \(P'=-xf'(x-1)/2\le0\) on the smooth pieces. For \(K>J\), the difference \(F(x_J)-F(x_K)\) is nonnegative and increases with both \(t\) and \(u\). For the second assertion the two derivatives compare \(-F'(x)\) and \(-(x+1)F'(x)\), respectively, at \(x_J<x_K\). Both functions are nonincreasing because they equal \(2P(x)/x^2\) and \(2(x+1)P(x)/x^2\).

For \(35\le q\le106\), take \(t=.200,u=q/1000\) in this difference. The factor for \(du/u^2\) is bounded below by \(1000/(q+1)^2\). For \(q\ge107\), both operative arguments lie in \([1,3]\). Substitute \(F(x)=2/x\), evaluate the resulting difference of reciprocal denominators at the lower corner, and bound the remaining factor for \(du/u\) below by \(1/(q+1)\). In both branches round the subtracted cost up and its counterpart down. The offset for the smaller bins is identical in both costs and cancels exactly. An omitted cost is above every allowed left value. The positive part therefore gives zero for an omitted or inferior level. No rounded price is used to certify a placement.

## Independent ordinate bounds

The verifier exposes the two original table arrays in a temporary build. Its reference calculation uses mesh \(1/400000\), scale \(10^{16}\) and integer intervals with directed division. For the delay integral defining \(sF(s)\), its integrand \(f\) is increasing and concave on the integration range. A trapezoid over two mesh steps gives a lower bound and the midpoint gives an upper bound. For \(sf(s)\), the integrand \(F\) is decreasing and convex, so the midpoint gives a lower bound and the trapezoid an upper bound. On an unpaired step use the appropriate endpoint values. This inductively encloses all required ordinates without assuming a numerical bound on the production trapezoid error.

At 4,400,002 production nodes, the maximum interval width was \(15627\cdot10^{-16}\). Every point in its interval differed from the production entry by at most \(22520\cdot10^{-16}<25\cdot10^{-12}\). The checker also verifies the direction of 247,665 left values and 17,015 finite right values, the handling of 313,150 omitted values, and all 75,050 tail penalties.

~~~sh
python3 -B points.py
python3 -B verify.py
~~~

Use Python 3.11 or later and a C++17 compiler supporting signed 128-bit integers and undefined-behaviour checks. The options --weights and --source select the v9 weights and the terminal source explicitly.

# Lower sums for the four successive integrals

We give the cell inequalities used by ordered.cpp. The input is the continuous integral \(I_D\) in the continuation argument, at depth \(D=4,5,6,7\). This proof uses no previously computed integral values.

## Coordinates and three estimates

Put \(K=D-1,\ k_i=\lfloor Nt_i\rfloor,\ z=k_D,\ s=\sum_{i\le K} k_i\). Write \(Nt_i=k_i+x_i\) for \(i\le K\), \(Nt_D=w\) and \(Y=s+\sum_{i\le K}x_i\). A level is now in units of \(1/(8N)\). Write \(L=8NH_K,\ V=8NH_D\) and
\[
 A(J)=\frac{J-8Y}{8w}-1,\quad
 p=\max(b,A(L)),\quad c=\max(b,A(V)),\quad
 \Delta=\phi(c)-\phi(p).
\]
At even depth take \(b=1,\ \phi=-F\). Previous odd activity implies \(A(L)>1\). At odd depth take \(b=2,\ \phi=f\), which vanishes through 2. Thus the clipping preserves both ordinates. The child retains the parent, so \(c\ge p\) and \(\Delta\ge0\). Both functions are increasing in the weak sense and concave from their respective \(b\), as follows from the delay equations and the monotonicity proved in the sieve argument.

Except for the constant weight \(G\), the measure on the cell is \(N\,dw\,\prod_{i\le K}dx_i\) divided by \(w^2\prod_{i\le K}(k_i+x_i)\). We need three lower bounds on \(\Delta\).

* \(I\) holds at every ordered point.
* \(P\) bounds its mean for ordinary uniform volume.
* \(M_q\) here denotes its mean bound with uniform earlier coordinates and independent uniform \(q=1/w\) on \([1/(z+1),1/z]\). This is the law obtained by retaining the final inverse square.

With any tied indices take \(P=I,\ M_q=0\). The density calculation below the cell estimates uses each mean only with its own measure.

## Valid parent and child levels

Set \(B=5N\), \(C=N/4\), \(\ell(y)=\max(4y,-12y)\). For a selected sum \(X\) in grid coordinates,
\[
 T_N(X)=\min(4(N+X),8N-12X)=B-\ell(C-X).
\]
For a conditional selection, form the ordered complement within its prefix. Let \(m\) be the maximum of the earlier complementary sum plus twice the current entry, or zero for an empty list. The strict test \(T_N(X)>8(X+m)\) is equivalent to
\[
 X+2m<N,\qquad 5X+2m<2N.
\]
Each test can only improve when coordinates decrease. A selection failing at the low corner is unavailable throughout. One passing at the high corner is available throughout. Similarly the margin of an odd activity test for a fixed choice is nonincreasing in each coordinate, since the largest positive level slope is 4 and the sum is subtracted with coefficient 8. Test third activity at the high corner, and for depths six and seven test fifth activity there too. One passing witness suffices. Only the ordered portion of a cell is used.

For the parent retain all potentially available choices, including all earlier prefixes. At three these are the first one, two and three positions, the two conditional pairs, and the special level \(\min(5N-3Nt_3,8N-16Nt_2)\). Later choices select their newest position and at least one prior one, excluding \(\{3,4\}\) and the whole prefix **at four only**. A partial selection records its sum, cardinality and both corner values of the complementary maximum. Appending an unselected index \(k\) updates that maximum by comparing with the previous complementary sum plus \(2k\), and at the high corner using the upper endpoints instead. The two exclusions do not forbid extending these partial selections later. Every future selection adds at least \(N/50\) to the low selected sum, and the complementary maximum never decreases under extension. Thus discarding a state that would already fail with this least addition cannot hide any parent candidate. Other restrictions on visited cells or terminal options may forgo positive integrals.

For a candidate with low sum \(x\) and size \(n\), the least loss on its unrestricted box, twice its midpoint loss and its high-corner loss are respectively
\[
 a_i=\max(0,4(C-x-n),12(x-C)),\quad
 d_i=\ell(2(C-x)-n),\quad e_i=\ell(C-x-n).
\]
For the special level put \(r=3k_3,\ t=16k_2-3N\). The three expressions are \(\max(r,t),\max(2r+3,2t+16),\max(r+3,t+16)\). Use \(e_i\) for activity only when the candidate is available throughout.

Let \(a\) be the least \(a_i\) and \(a'\) the second least, counting different choices even at equal values. Write
\[
 \rho=\min(a+a',\min_i d_i),\quad H=B-a,\quad J=2B-\rho .
\]
Then \(L\le H\). With earlier coordinates reflected by \(x_i\mapsto1-x_i\), write the other level as \(L'\). On distinct indices, \(L+L'\le J\). Different winners give the bound \(2B-a-a'\). A common winner has a concave level formula on the whole box before testing eligibility, so the sum is at most twice its midpoint formula. The midpoint need not itself pass the eligibility test. This argument uses no concavity of the maximum over candidates. The code's argument named p in payment is the **loss** \(\rho\), replaced by \(2a\) on earlier ties.

For a terminal choice with low sum \(x\) including \(z\), size \(n\) and high complementary maximum \(m_h\), require \(x+n+2m_h<N\) and \(5(x+n)+2m_h<2N\). In addition take only \(\ell(2(C-x)-n)<\rho\). This last condition is a restriction on which child levels we use for a lower bound. For tied earlier indices apply the stated replacement \(\rho=2a\) in this filter. These are integer interval tests on \(z\) since \(x-z\) is fixed.

For the retained uniformly admissible terminal choices write \(b_i,e'_i\) for the two endpoint **levels** at all-low and all-high. Define
\[
 m=\max_i\min(b_i,e'_i)=B-u,\qquad
 R=\max_i(b_i+e'_i)=2B-v .
\]
The variables u and v here are the losses single and both in the program. By concavity \(V\ge m\). On reflecting **all** coordinates, including \(w\mapsto2z+1-w\), the two selected sums are complementary about their midpoint. Adding the two endpoint chords for the choice realizing \(R\) gives \(V+V'\ge R\). The choices for these two conclusions may differ.

## A pointwise estimate and an opposite pair

Write \(\bar L,\bar V\) for levels giving the clipped arguments. At even depth leave the levels unchanged and put \(H_c=H,\ J_c=J\). At odd depth clipping is the maximum with \(8(Y+3w)\). Its extremes are \(a_-=8(s+3z)\) and \(a_+=8(s+K+3(z+1))\). Thus
\[
 H_c=\max(H,a_+),\qquad
 J_c=\max(J,H+a_+,a_-+a_+).
\]
Indeed on an opposite pair either neither clips, just one clips, or both clip. In the last case the barriers sum to \(a_-+a_+\). Consequently \(\bar L\le H_c,\ \bar L+\bar L'\le J_c\).

Put \(d=(m-H_c)_+\), \(e=\max(d,R-J_c-d)\) on distinct indices, and \(e=d\) on ties. Each level increment is at least \(d\). On an opposite pair the two increments sum to at least \(d+e\), since they sum to at least \(R-J_c\) and also to at least \(2d\). The common starting argument is bounded above by
\[
 A_0=\max\left(b,\frac{H-8s}{8z}-1\right).
\]
When \(H-8s\le0\) the argument floor alone suffices. Otherwise use \(w\ge z\). A level increment \(l\) gives argument increase at least \(l/(8(z+1))\). Concavity gives decreasing increments with respect to the starting point, hence a lower bound for the gain is
\[
 g(l)=\phi(A_0+l/(8(z+1)))-\phi(A_0).
\]
This function is increasing and concave in \(l\). Therefore \(I=g(d)\) is valid. For the pair, reduce the two increments to a sum of exactly \(d+e\), retaining the lower bound \(d\) on each. The sum of the two gains is bounded below by \(g(d)+g(e)\), since the minimum of \(g(x)+g(d+e-x)\) on \([d,e]\) occurs at an endpoint. Uniform volume is preserved by reflection on a full box. This proves \(P=(g(d)+g(e))/2\). On ties use just the pointwise bound. The two extreme increments need not be attained at actual opposite points.

## An upper bound for the reciprocal parent mean

Now reflect only the earlier coordinates at fixed \(w\), starting again with the **unclipped** parent bound \(J\). Set \(h=H-8s,\ j=J-16s-8K\) and
\[
 U(w)=
 \begin{cases}
 j& D\text{ even},\\
 \max(j,h+24w,48w)& D\text{ odd}.
 \end{cases}
\]
The average of the two clipped parent arguments is at most \(U(w)/(16w)-1\). The first term uses \(Y+Y'=2s+K\). For exactly one clip use \((2+h/(8w)-1)/2\). Two clips give 2. This bound is convex in \(q\), since it is the maximum of affine functions. Its endpoint chord bounds it above, so
\[
 E p\le A_*=\frac{(z+1)U(z)+zU(z+1)}{32z(z+1)}-1,\qquad
 E\phi(p)\le\phi(A_*).
\]
Here and below the expectation uses the reciprocal law. The last inequality is Jensen's inequality followed by monotonicity. Applying the floor only after averaging the raw arguments could underestimate \(E p\).

## A secant lower bound for the reciprocal child mean

Use the terminal choice realizing \(R\). Let \(S\) be the secant of its level as a function of its selected sum, joining the all-low and all-high values. Write \(Z=\max(b,A(\max(m,S)))\). Then \(Z\le c\). Before taking either maximum, \(A(S)\) is affine in each earlier coordinate and in \(q\) separately, since the chosen sum includes \(w\). Its expectation equals its value at the earlier midpoints and
\[
 \widehat w=\frac{2z(z+1)}{2z+1}=z+\frac12-\frac1{2(2z+1)} .
\]
At the ordinary midpoint \(S=R/2\). Its slope is at most 4, so moving to \(\widehat w\) loses at most \(2/(2z+1)\) in level. Substitution gives
\[
 E Z\ge Z_0=\frac{(R-16s-8K)(2z+1)-4}{32z(z+1)}-1 .
\]
The subtraction of 4 accounts for the harmonic shift. For an upper range bound, the lower of the two secant endpoints is at most \(m\), and they differ by at most \(12D\). Thus with \(V_0=\min(B,m+12D)\),
\[
 Z_-\le Z\le Z_+,\qquad
 Z_-=\max\left(b,\frac{m-8(s+K)}{8(z+1)}-1\right),\quad
 Z_+=\max\left(b,\frac{V_0-8s}{8z}-1\right).
\]
A nonpositive numerator again requires only the argument floor. Widen the interval by rounding outwards and round the lower mean down, then raise it to the rounded left endpoint if necessary. The chord of \(\phi\) on this interval is increasing and lies below the function. Its value at the resulting lower mean bounds \(E\phi(Z)\) from below. For equal endpoints use their common value. Subtract the upper parent ordinate and keep the positive part.

## A second child estimate with six nodes

Choose **one** uniformly admissible terminal mask before evaluating its nodes. The code maximizes the sum of its two endpoint levels and twice its midpoint level, then favors smaller size and smaller low sum. The proof works with any such fixed mask. Extend \(\phi\) to \(\psi\) by a line of slope 2 below \(b\) and a constant above 12. This preserves monotonicity and concavity, since the right derivatives at 1 for \(-F\) and at 2 for \(f\) are 2 and 1. If \(X\) is the chosen sum and \(a(x,w)=A(T_N(X))\), then
\[
 \Delta\ge\psi(c)-\psi(p)\ge\psi(a(x,w))-\psi(p).
\]
The first inequality uses \(c\ge p\ge b\), the second uses \(c\ge a(x,w)\). Do not clip each raw node to \(b\). Such clipping introduces an upward jump in the derivative.

At fixed \(x\), \(a(x,w)\) is the minimum of two affine functions of \(q\), since \(X\) includes \(w\). Thus the mean of the composed function is bounded below by the average at \(w=z,z+1\). Fix either endpoint and put \(g(x)=\psi(a(x,w))\). An increase in an earlier coordinate changes \(a\) by a nonpositive amount, since \(T_N\) has slopes at most 4 and \(8Y\) is subtracted. For \(x\le y\), the changes \(d_x,d_y\) for the same step satisfy \(0\ge d_x\ge d_y\), by concavity in the selected sum. Since \(a(x,w)\ge a(y,w)\), concavity of \(\psi\) for a negative step and then monotonicity show that the change of \(g\) is greater at \(x\) in the weak sense. Telescoping gives
\[
 g(x)+g(y)\ge g(x\wedge y)+g(x\vee y).
\]

On a full product midpoint grid replace two incomparable rows by their coordinatewise minimum and maximum. The sum of \(g\) cannot increase. The column multisets do not change, and the sum of squared row sums strictly increases by \(2ab\), where \(a,b>0\) are the sums of the positive and negative coordinate differences in absolute value. There are only finitely many arrangements. The final rows form a chain, so the equal column multisets give diagonal rows. Passing to the limit yields
\[
 E_x g(x)\ge\int_0^1 g(y,\ldots,y)\,dy .
\]
The diagonal function is concave. The two trapezoids on the half intervals give weights \(1,2,1\) divided by 4 at \(0,1/2,1\). Together with the two terminal endpoints this yields six evaluations of total weight 8. Subtract the parent upper ordinate, valid also for \(\psi(p)\), and keep the positive part. Use the better of the two reciprocal mean bounds, without adding them.

## Directed ordinates and conversion

The mesh denominator is \(M=200000\), the value scale is \(Q=10^{13}\). For \(F,f\) use \((sF)'=f(s-1)\) beyond 3 and \((sf)'=F(s-1)\) beyond 2 with initial products 2 and 0 respectively. The table integrates by successive trapezoids, then divides by \(s\) and rounds down before storing \(f,-F\). The slope variation of either delayed integrand on its integration range is at most 2 by convexity of \(F\) and concavity of \(f\). Indeed on smooth portions \(sF''=f'(s-1)-2F'\) and \(sf''=F'(s-1)-2f'\) on the respective branches. The first derivative of \(F\) matches at 3. On a panel of width \(d\) the trapezoid error is at most \(d^2/8\) times slope variation, by the remainder kernel \(x(d-x)/2\). Thus the error in a scaled integral is at most \(Q/(4M^2)=62.5\) before propagation. Starting with the elementary values, the error in an ordinate times \(s\) is at most \(s+62.5+(s-2)2000\le2000s\) through 12 by induction.

For the opposite pair round \(A_0\) up, each argument increment down, and cap the new arguments at 12. Discard the cell if the rounded start is at least 12. Subtract 4000 table units from each resulting difference before flooring at zero. For the reciprocal methods round the parent bound up and skip if it exceeds 12. For the secant method also skip if the rounded upper endpoint exceeds 12. Use the chord on the rounded interval with a downward division even for a negative numerator. The node method uses each raw argument rounded down and a downward final average. For low selected sum \(x\) including \(z\), size \(n\), \(w=z+e\) and earlier offsets \(y/2\), its unrounded node argument equals
\[
 \frac{T_{2N}(2x+2e+(n-1)y)-16s-8Ky}{16w}-1.
\]
This equals the expression in the code since the doubled cusp loss is \(\ell(2(C-x-e)-(n-1)y)\). The slope extension is exact per index since \(M\mid 2Q\). Each weighted average has table error at most 2000. Subtracting 4001 from the difference allows both table errors and another unit for division. All nonpositive lower estimates may be replaced by zero.

Before recovering the reciprocal density, one uniform cell at coefficient \(1/7\) and reciprocal minima has multiplier
\[
 \frac{N}{7(z+1)^2\prod_{i\le K}(k_i+1)\prod_j n_j!},
\]
where \(n_j\) are the multiplicities of all indices. Indeed ordering divides the volume by the factorials of tied runs. Passing from uniform \(w\) to uniform \(q\) with the inverse square retained multiplies the mean bound by \((z+1)/z\). In units of \(Q\) the code gives first for \(I\), pair for \(2P\), and the larger of average and aligned for the reciprocal estimate. These are the inputs to the density formula. A common denominator \(2z\) compares the weighted means. Multiply by \(10^{18}/Q=10^5\) and round the resulting whole cell down. The constant \(7G\) is applied to the resulting block totals as in the continuation argument.

For the local integer bounds use \(4\le z\le k_i<1200\), \(z<576\) and \(D\le7\). The complement indices for the bound table are at most \(7\cdot1200<16000\). Each partial list has at most \(2^K\le64\) selections. The 600 terminal slots of ordered.cpp suffice. The signed tables have magnitude at most \(2Q\) by the trapezoid recurrence. For a chosen terminal mask the high-corner complement maximum dominates the complementary sum. Thus \(T_N(X)>8(Y+w)\) at all six nodes and the raw mesh index is nonnegative. A slope extension below the argument floor has magnitude at most \(4Q\), so the absolute weighted node sum is at most \(32Q\). Each nonnegative lower difference is at most \(2Q\). In a chord interpolation of index width at most 450000 the signed numerator has magnitude at most \(450000\cdot2Q=9\cdot10^{18}\). This leaves room for one division correction of at most 450000 in signed 64 bits. A wider interval uses signed 128 bits. The products of argument numerators with the mesh and endpoint factors fit signed 64 bits, since even \(10^6\cdot2400\cdot M<5\cdot10^{14}\) bounds them. The outer cell multipliers, denominators and accumulation are treated separately with the density bounds.

## Independent attacks on the cell inequalities

Run the following with Python 3.11, GCC with OpenMP, and assertions enabled. The argument is the path to the source of the production kernel.

~~~sh
python3 -B checks/attack.py grids/ordered.cpp
~~~

The script compiles a temporary instrumented copy on grid 200, with no selection data. It reconstructs the masks by direct subset enumeration, the signed ordinate arrays by adjacent trapezoids, the two increment sizes, all rounded arguments used for the parent and secant, and the four final local estimates. Before final cell division it compares 10,840, 32,277, 20,375 and 7,956 records having a positive estimate at the respective depths. This comparison checks the recorded positive cells. Discarding other cells costs no validity.

It then selects 496 cells stratified by ties and the positive methods. It checks actual levels on ordinary and reciprocal midpoint grids with earlier offsets \(1/4,3/4\) and both quarter points of the relevant terminal interval. These tests include 9,952 opposite pairs and 228 additional ordered points on tied cells. The parent mean argument and reflected level comparisons use exact rational or integer arithmetic. The checks using interpolated ordinates are diagnostics. They do not justify replacing continuous integrals by sample averages.

Negative controls exhibit 1,880 violations of a parent test using only the actual level at the midpoint, 39 failures of clipping only after averaging the parent arguments, and 189 cells where the increasing secant arm requires the harmonic shift. Two further controls reject averaging unequal increments before applying a concave gain and clipping a raw node before the concavity argument. These tests target the inequalities proved here. They do not check the arithmetic distribution input.

#set document(title: "A fractional power-sum trial family for the Maynard sieve", author: "Research note · 27 Dec 2026")
#set page(paper: "a4", margin: (x: 22mm,y: 23mm),
  header: context [#text(size: 8pt, fill: rgb("326763"), weight: "bold")[ANALYTIC NUMBER THEORY   /   VARIATIONAL SIEVE] #h(1fr) #text(size: 8pt)[27 December 2026]#v(-3pt)#line(length: 100%, stroke: .6pt + rgb("9dbbb7"))],
  footer: context [#text(size: 8pt, fill: rgb("386766"))[COMPUTATIONAL RESEARCH NOTE    /    UNREFEREED] #h(1fr) #counter(page).display("1 / 1", both: true)])
#set text(font: "Libertinus Serif", size: 12pt, fill: rgb("1a2632"), lang:"en")
#set par(leading: .64em, justify:true)
#show heading: it => block(above:14pt,below:7pt)[#text(fill:rgb("145d5b"), size:14pt, weight:"bold")[#it.body]]
#show math.equation.where(block:true): set block(above:8pt,below:8pt)
#let E = math.bb("E")
#let R = math.bb("R")
#let C = math.cal("C")
#let D = math.cal("D")
#let P = math.cal("P")
#let F = math.cal("F")
#let N = math.cal("N")
#let L = math.cal("L")
#let note(body)=block(width:100%,fill:rgb("edf5f3"),inset:11pt,radius:3pt)[#body]
#text(size:23pt,weight:"bold")[A fractional power-sum trial family\ for the Maynard sieve]
#v(6pt)
#note[*Claim.* With the classical unit simplex and natural logarithms, the trial function specified below gives
$ liminf_(k -> infinity) (M_k - log k) > -0.260853545. $
The argument uses a fixed rational vector and an interval enclosure of a scalar inequality. It does not require conjectures on prime distribution.]
= 1. The optimization problem
Let $Delta_k$ be the set of nonnegative vectors $t$ with $sum_j t_j <= 1$. Extend a real, symmetric, square-integrable $F$ on $Delta_k$ by zero. Write
$ M_k = sup_(F != 0) (k integral (integral F dif t_k)^2 dif t_1 dots dif t_(k-1)) / (integral F^2 dif t). $
Larger values help the Maynard–Tao sieve force primes in translates of admissible tuples. Lewulis #link("https://arxiv.org/abs/2610.41113")[arXiv:2610.41113, Theorem 3] obtains a loss of $0.273572$ using a polynomial in the unused simplex coordinate times a product of reciprocals. Section 6 proposes adding symmetric powers. Fiorin reaches $0.260988637$ and #link("https://github.com/fbhou/maynard-tao-sieve-lean/blob/e8dd275e728e3f096512a7ed9c02669570487aa0/paper5/paper5_exact_constant_and_inverse_log_expansion_2026.tex#L839-L845")[Ju, Paper V] reports a trial loss of approximately $0.260868633$. See the comparison after the appendix. The gain is asymptotic. It yields no new finite-$k$ prime-gap bound.
= 2. Exact reduction
Set $L_0=log k$, $b=-259/1000$, $A=L_0+b$, and $u_j=A t_j$. For a list of coordinates put $X=A-sum_j u_j$ and $P_r=sum_j u_j^r$. Use the trial function
$ F(t) = bold(1)_(X>=0) Q(X,P) product_(j=1)^k (1+k u_j)^(-1), quad
Q(x,P)=sum_(i,R) c_(i,R) x^i product_(r in R) P_r. $
The lists $R$ have labelled entries, repetitions allowed, $r>1$ and $i>=0$. They are fixed as $k$ grows. In #raw("weights.json") a row $[a,[d_1,dots,d_h],v]$ gives $i=a/8$, $r_j=d_j/8$ and $c=v/10^32$. Define $G=Q(X,P)$ for $X>=0$ and $G=0$ otherwise. Let $bb(E)_n$ use $n$ independent variables $u$ with density $k/(1+k u)^2$ on the positive half-line, keeping $A,k$ fixed. Put $D_n=bb(E)_n G^2$. Changing variables gives the quotient exactly as
$ (bb(E)_(k-1) I^2)/(A D_k), quad
I=integral_0^X Q(X-u,(P_r+u^r)_r)/(u+1/k) dif u $
for $X>0$, and $I=0$ otherwise. Indeed each squared factor contributes $1/(A k)$ times a probability measure. The unsquared inner integral contributes $I/(A k)$.
#pagebreak()
= 3. Limiting moments with coordinate powers
Let $s$ have positive real part, with the principal logarithm. For $n=k-1$ or $k$, the transform of $X$ satisfies
$ bb(E)_n e^(s X) -> H(s) = exp(s(log s + gamma + b)). $
Here $gamma$ is Euler's constant. Integration by parts gives
$ bb(E) e^(-s u) = 1 - s/k integral_0^infinity e^(-s u)/(u+1/k) dif u
= 1 - s/k (log k - gamma - log s + o(1)). $
The last expansion follows from the exponential integral at zero. For $a>1$, dominated convergence gives $k bb(E)[u^a e^(-s u)] -> Gamma(a-1) s^(1-a)$.

For a list $R$, group equal coordinate indices when expanding $product_(r in R) P_r$. A partition $pi$ of its labelled positions into $h$ blocks has $n(n-1) dots (n-h+1)$ choices of distinct indices. For each block $B$ let $a_B$ sum its powers. Define
$ W_R(s)=sum_pi w_pi s^(-ell_pi), quad
w_pi=product_(B in pi) Gamma(a_B-1), quad ell_pi=sum_(B in pi)(a_B-1). $
The empty list has $W=1$. The preceding transform calculation then gives
$ bb(E)_n [ e^(s X) product_(r in R) P_r ] -> H(s) W_R(s). $
In particular these expectations stay bounded at every fixed real $s>0$, including for repeated lists. On the vertical line $s=4+upright(i) tau$ (here $i$ denotes the imaginary unit), the limiting transform is integrable by exponential decay. The finite positive measures in $X$ weighted by $e^(4 X) product P_r$ converge weakly by the continuity theorem, after normalization. Their limit has a continuous density by Fourier inversion.
= 4. The endpoint and the logarithm
We record a uniform density estimate for unweighted $X$. Let $phi$ be the characteristic function of $V=k u$, of density $(1+v)^(-2)$. For $0<q<=1$, restrict independent copies to $2/q <= V <= 3/q$ and $V'<=1$. This event has probability $>>q$, and $q(V-V')$ lies in $[1,3]$. Hence $1-|phi(q)|^2=bb(E)[1-cos(q(V-V'))] >> q$. On $[1,4]$ the maximum modulus is strictly below one. Integration by parts gives $|phi(q)|<=2/q$ beyond 4. Therefore $k integral_(bb(R)) |phi(q)|^n dif q=O(1)$ for large $k$, giving uniformly bounded densities by inversion.

For $0<X<delta<1/2$, the absolute value of $log(X+1/k)$ is bounded by $|log X|$ for large $k$. Cauchy–Schwarz, the density bound and the repeated-list moment bound make this part $O((integral_0^delta log^2 x dif x)^(1/2))$. At large positive $X$, exponential moments dominate any fixed powers and logarithms. Thus the limiting functional $cal(L)$ on these tests is legitimate even with a logarithm. 
#pagebreak()
= 5. The limiting quotient
Write $P_R=product_(r in R) P_r$. Denote a monomial by $Q_(i,R)=X^i P_R$. Let $H_i=psi(i+1)+gamma$ be the generalized harmonic number, with $psi$ the logarithmic derivative of the gamma function. For $X>0$, the limit of $I-L_0 G$ on each monomial has the form
$ T Q_(i,R) = X^i P_R (log X - H_i) +
sum_(emptyset != S subset.eq R) "B"(a_S,i+1) X^(i+a_S) P_(R without S), $
where $a_S=sum_(r in S)r$, $S$ runs over labelled subsets and $"B"$ is the beta function. To see this, expand the product after adding the coordinate $u$. When no factor uses it, separate $X^i log(X+1/k)$ after subtracting $L_0 X^i$. The remaining integral divided by $X^i$ is
$ integral_0^1 ((1-v)^i-1)/(v+1/(k X)) dif v -> -H_i. $
Its magnitude is bounded by $H_i$. A nonempty subset gives an integral with numerator $u^(a_S)(X-u)^i$, bounded by its limiting beta integral. These convergences are uniform on compact subintervals of $X>0$. The endpoint estimates in §4 justify averaging after multiplication by $G$. In particular
$ D_(k-1) -> D = cal(L)(Q^2), quad bb(E)_(k-1)[G (I-L_0 G)] -> cal(L)(Q dot T Q), $
with all tests zero on the negative half-line. The same limit $D$ holds for $D_k$.

The leading terms require a rate for their *difference*. Couple the last variable to the first $k-1$. When $u_k>X$ the new squared term is zero. For $0<=u_k<=X<=A$, every power sum is bounded by $A^r$, and every positive exponent in $X$ is at least $1/8$. The power rule and Hölder continuity on $[0,A]$ give an upper bound $O((1+A)^C u_k^(1/8))$ for the increase of $G^2$ for some fixed $C$. Since $bb(E) u_k^(1/8)=O(k^(-1/8))$, we have $D_k<=D_(k-1)+o(1/L_0)$.
Dropping the nonnegative square of $I-L_0 G$ gives, if $D>0$,
$ liminf_(k->infinity) (M_k-L_0) >= N/D, quad N=2 cal(L)(Q dot T Q)-b D. $
= 6. Reducing the computation to scalar moments
For real $p>=0$ put $E_p=(2 pi)^(-1) integral_(-infinity)^infinity H(s) s^(-p-1) dif tau$, with $s=4+upright(i) tau$. Inverting the transforms in §3 and integrating over $X>0$ gives
$ cal(L)(X^m P_R)=Gamma(m+1) sum_pi w_pi E_(m+ell_pi). $
For the additional factor $log X$, differentiate in $m$ under the integral. This introduces $psi(m+1)-log s$. On this contour, integration by parts replaces $log s$ in the $p$-th integral by $(p+1)/s - (1+gamma+b)$, since $H'(s)=(log s+1+gamma+b)H(s)$. The exponential decay makes both boundary terms zero.
#pagebreak()
= 7. Auditing the scalar certificate
For two basis entries $(i,R)$ and $(j,S)$ write $m=i+j$. In each partition of their concatenated lists put $p=m+ell_pi$ and $w=w_pi Gamma(m+1)$. The bilinear contributions to $D$ and to the part of $N$ without a selected coordinate subset are
$ w E_p, quad w[(2 H_m - H_i - H_j + b + 2) E_p - 2(p+1) E_(p+1)]. $
To the latter add the moment of the nonempty-subset terms in $(T Q_(i,R)) Q_(j,S)$ and those with the entries exchanged. Multiply by $c_(i,R) c_(j,S)$ and sum over ordered pairs. This is the calculation in #raw("verify.py"). No eigenvalue approximation enters the inequality.

*Quadrature.* Integrate along $s=4+upright(i) tau$ with mesh $1/16$ and nodes $|tau|<=256$. The infinite trapezoid rule differs from the integral by the sum of nonzero Fourier modes at frequencies $2 pi dot 16 n$ by Poisson summation. The integrand and all derivatives decay exponentially. Shift each frequency integral to the appropriate edge of $|op("Im") tau|<=3$. For $1<= op("Re") s<=7$ and $y=|op("Im") s|$, the integrand $H(s)s^(-p-1)$ is bounded by
$ e^14 (7+y)^7 e^(-3y/2). $
Indeed $arg(s)$ in absolute value is at least $pi/2-7/y$ for $y>0$ and $|s|>=1$. The two-sided integral of this envelope is below $10^16$ by translating $7+y$ and using $7!/(3/2)^8$. Thus the alias error before division by $2 pi$ is bounded by $2 dot 10^16/(exp(96 pi)-1)$. The truncated tails cost at most twice the integral of the envelope from 256 to infinity, bounded by $2e^14 263^7 e^(-384)$ because the logarithmic slope is below $-1$ there. The total is below $10^(-105)$ per moment. We add that radius before forming the quadratic expressions.

#note[*Certificate result.* At 384 bits, Arb encloses the 571-term witness in the following outward-rounded intervals.
$ 4.2107950696 dot 10^(-9) < D < 4.2107950697 dot 10^(-9), $
$ 3.06057 dot 10^(-19) < N + 0.260853545 D < 3.06058 dot 10^(-19). $
In particular $N/D$ lies between $-0.2608535450$ and $-0.2608535449$.]
A second implementation uses $op("Re") s=2.5$, a midpoint mesh, the original logarithm and a different partition enumeration. It agrees numerically. The appendix gives a third method with a separate analytic error bound. All three use the same arithmetic library.

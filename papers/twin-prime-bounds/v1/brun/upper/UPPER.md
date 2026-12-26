# A secant estimate for the pole integral in the twin-prime reciprocal sum

This calculation sharpens an **upper** bound on Brun's constant. It uses the analytic reduction and the external hypotheses of [Coleman, fixed source](https://github.com/c1theo/c81a-brun-hypoexponential-certificate/tree/849bce87d3eac351392b238819c89771438fdeb1) and [Gu, §3](https://github.com/fireflySentinel-experiments/optimization-constants-llm-experiment/blob/e0d28fe12260aabd03ae5b9250213e120a7ddb4f/brun-constant/PROOF_upper.md). The new inequality below for a specific integral is independent of those hypotheses. Deducing the estimate for primes requires them.

## What is assumed

Let $B_2$ count both reciprocals in each twin pair, counting the prime 5 twice. Let $R(v)$ be zero below $V=43.399$, one above $L=V+0.35$, and $s^2(3-2s)$ between, where $s=(v-V)/0.35$. The series $T$ weights each reciprocal of a prime $p$ by $R(\log p)$. We use these two inputs.

1. The reduction for the survival weight $W(x)=(5e^{-x}-e^{-5x})/4$ gives $T\le Z+P_0$ with the integral bound specified below. This uses the explicit-formula estimate for the zeros, including the [December 11 zero theorem](https://github.com/openai/math/tree/0a7d702/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026), and the estimate $C<1.320324$ for twice the twin-prime product. The reductions are unrefereed. We re-evaluate the numerical inequalities, without claiming a new proof of the zero theorem or its application.
2. We first take $B_2-T\le 1.84158884967281558953693$ from Gu. This uses Platt and Trudgian's starting bound and Chaffin's counts. A separately labelled comparison instead uses the smaller upper bound $1.841558960942748296898273594209$ from [Mingus, counting the overlap once](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/paper/main.tex), which assumes further data at $10^{17}$ and on the last two decades. The ramp in that calculation is identical. Neither prefix needs a new observation above $10^{19}$.

## Numerical hypotheses and the change to the certificate

The original two programs, kept under their MIT license, give respectively 2.075814702579 and 2.075814702560 for the original full upper bound. The second certificate changes only the geometric mesh ratio from 1.03 to 1.003, the number of ramp panels from 64 to 512, the zeta sum length from 100 to 300 and the prime product cutoff from 150 to 500. The panel mesh still advances by at least one tick on a grid of denominator 10000. The prime split, the witness, the exponential weight, the zero input and the finite complement stay fixed.

| Outward bound | Original rational code, refined inputs | Original fixed-point code, refined inputs |
|---|---:|---:|
| weight error for $W$ | 1.15037976 | 1.15037970 |
| weight error for $W^2$ | 1.84094121 | 1.84094111 |
| $\epsilon$ | 0.0019490729 | 0.0019490728 |
| zero part $Z$ | 0.005024667222 | 0.005024667207 |
| old pole method | 0.229184580606 | 0.229184580597 |
| total before new integral estimate | 2.075798097500 | 2.075798097476 |

For each calculation one may use the following common outward constants. These slightly relax the **upper bounds** after completing the zero estimate, without modifying its test function. Put

$$
\eta=3.068161073455,\quad d=2.037855391111,\quad
\epsilon=0.001949074,\quad D=4(1.840943)/101.763,\quad Z\le 0.005024668 .
$$

Indeed $101.763^2<10355.775155\le z_0$. Set $H(v)=1/[v(v+\eta)^2]$, $G(v)=(v+\eta-d)H(v)$ and $E(v)=\exp(-(v-V)/8)$. In Gu's main term, replace the second weight sum by that for $W^2$ as in Coleman's §4. Its normalized upper bound is $(v+\eta-d+DE(v))/4$. The first weight normalization supplies $(1+\epsilon E(v))H(v)$. Thus the pole bound we need is

$$
P_0\le 8(1.320324)\int_V^\infty R(v) [G(v)+J(v)]\,dv,\qquad
J=\epsilon EG+D E(1+\epsilon E)H .
$$

This is the step before bounding the error terms separately in Coleman's argument. It retains the ramp, both denominator shifts and the second exponential.

## Proof of the secant bound

All functions $G,H,E$ are positive, decreasing and convex on this half-line. Indeed $G=v^{-1}[(v+\eta)^{-1}-d(v+\eta)^{-2}]$. For the bracket and its first two derivatives the sign after multiplication by $(-1)^j$ is positive since $v+\eta>(j+1)d$. Products of nonnegative decreasing convex functions are convex by the product rule. It follows that $G+J$ and $J$ are bounded above by their secants.

Divide the ramp into 64 equal panels in $s$. On each panel $[a,b]$ integrate its secant exactly against the ramp. The right ordinate has weight

$$
\frac{[3s^4/4-2s^5/5]_a^b-a[s^3-s^4/2]_a^b}{b-a}.
$$

The left ordinate has the remaining weight, and both weights are multiplied by 0.35. The unweighted tail of $G$ integrates to

$$
\frac{\eta-d}{\eta^2}\log(1+\eta/L)+\frac{d}{\eta(L+\eta)}.
$$

For $q=\eta/(2L+\eta)$, use twice the sum of $q^j/j$ over odd $j\le21$ plus $2q^{23}/(23(1-q^2))$ as an upper bound for the logarithm. Integrate $J$ by secants on $[L,L+160]$ at spacing $1/64$. Beyond the final point $Y$, $J(Y+x)\le J(Y)e^{-x/8}$, so the tail is at most $8J(Y)$. For $0\le x\le1$ the degree 16 Taylor polynomial for $e^{-x}$ is an upper bound by the alternating-series test. Every inexact rational reduction in the positive sums is rounded upwards on a $10^{-32}$ mesh.

The rational result is $P_0<0.229178214703$. Adaptive interval integration of the same majorant, with the full integrand integrated out to $L+320$ and its remainder bounded analytically, places the majorant in $(0.22917821463,0.22917821464)$. The difference is the cost of using secants. With the first complement the result is

$$
B_2<2.07579174.
$$

With the second complement the result is $B_2<2.07576185$. Both comparisons improve the printed upper endpoint $2.075815$ in the [81a table as checked](https://github.com/teorth/optimizationproblems/blob/ce3f5bfc89f32f8264a8f468eabc867f92e5a777/constants/81a.md). The calculation with the first complement uses the same outside inputs as that entry.

## Audit

Run `python3 pole.py --regenerate` to regenerate the summaries with both unmodified MIT-licensed programs by Theo Coleman. The only differing target in the rational run is an extra check at 2.075803. No bound is inferred from that target. The short command `python3 pole.py` treats the summaries as data and checks the new integral and three adverse controls. Run `python3 integral.py` for a separate Arb calculation with python-flint 0.9.0. Source hashes are checked before loading the upstream verifiers. The accompanying LICENSE covers these third-party files.

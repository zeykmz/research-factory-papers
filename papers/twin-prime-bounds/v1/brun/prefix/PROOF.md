# Improving a finite lower bound for Brun's constant at two fixed cutoffs

Let $B(Y)$ sum both reciprocals of every twin pair with centre $c<Y$. The pair $(3,5)$ and the pair $(5,7)$ each contribute a term for 5. Let $X_1=10^{19}$ and $X_2=10^{19}+6\cdot10^{13}$.

Under the numerical inputs below, the new strict lower endpoints are

| Cutoff | Earlier endpoint from Mingus's reported charges | New endpoint |
|---|---:|---:|
| $X_1$ | 1.841801697048966723398140312167 | 1.841801697054522222486032587638 |
| $X_2$ | 1.841801705326896121853679977963 | 1.841801705332452788160416150838 |

Each new endpoint also bounds $B$ from below. The second comparison gains $5.556666306736172875\cdot10^{-12}$ over the sum of the two previously reported charges. These are finite inequalities, with no claim about infinitude.

## Numerical inputs and scope of the calculation

The source is Brian Mingus's [paper, section “A check using Brun's constant”](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/paper/main.tex). The relevant data at the same revision are [expected.json](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/brun/expected.json), [the 20 extension counts](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/calculator/extension.csv), [the 320 subcounts](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/calculator/recount.txt) and [their cuts](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/calculator/recount.py). The input data in the checker and subblocks.txt are numerical transcriptions from those sources. The 320 observations are checked against all 20 totals.

The foundation is the same as in that paper. Assume $B(10^{17})\ge 1.834700669441$ from [Sorenson and Webster, §4.1](https://arxiv.org/abs/1807.08777), [Chaffin's corrected counts](https://benchaffin.com/prime-races/prime-races.html) in the [Henriksson archive](https://doi.org/10.5281/zenodo.24686577), and the cumulative [counts](https://oeis.org/A007508) and [sums of both primes](https://oeis.org/A118552) at $10^{17},10^{18},10^{19}$. No twin crosses one of these cuts. The first starting inequality is an assumed enclosure of a reported floating-point estimate. The $X_2$ result also assumes the public subcounts are lower bounds. None of these empirical inputs is a fresh enumeration in this note.

Run `python3 check_prefix.py` for the exact calculation. It takes the two published lower charges (loBill) and histograms as data, with the definitions below. It reconstructs both earlier endpoints and proves the improvements without the raw block file. A second mode, `python3 check_prefix.py --blocks chaffin-twin-blocks.txt.xz`, can instead recompute both charges and histograms from the original XZ member at `verification/certificates/chaffin-twin-blocks.txt.xz` inside `Brun_Constant_v1_Lean.zip` from Zenodo record 24686577. The SHA-256 of this input is `f4d044da832be3dff4b86b73972ff231c7a8a740c6f9dcc766ddb155892bb748`. The aggregate calculation does not verify the file itself. Even the file-based mode takes its counts as given.

## 1. Old summary statistics

Work on one decade $[X/10,X)$, with $X=10^{18}$ or $10^{19}$. Let $N$ be its number of centres and $M$ twice their sum. Write $n$ for a block count on $[a,b)$, with even endpoints. A centre is even, so counting the larger prime or the centre on this block gives the same number. The older computation chooses the largest of the five integers

$$
z_i=\max\left(0,\left\lfloor 3\cdot10^{12}(n-2E_i)/R_i\right\rfloor-1\right)
$$

with pairs $(R_i,E_i)$ indexed from 0 to 4 as in `OLD`. Break ties by larger index. Write $z=\max_i z_i$. Let $u$ be the supplied tilt, $T=u/X$, and $h$ be $u$ clamped to $[a+z,b-z]$, then divided by $X$. Write $K=10^{30}$. The assumed lower charge is

$$
L=\sum_{\mathrm{blocks}}\left\lfloor2K n X(h+T^2/h)\right\rfloor.
$$

The corresponding histogram counts the selected indices. With $F(y)=(y-T)^2/y$ we have

$$
\sum nF(h)\ge G:=L/(2KX)-2TN.
$$

All positions below are normalized by $X$ unless otherwise stated.

## 2. Integrated rank bounds

The new computation uses a family of globally valid linear upper bounds for the number of admissible centres in any interval. Before processing primes, a progression of step $d$ in a closed interval of length $w$ contains between $w/d-1$ and $w/d+1$ members. Process all primes $p$ from 5 through 997. After each step the bounds are valid for any progression whose step is coprime to all processed primes, counting only positions avoiding $\pm1$ at those primes.

For a new prime, each of the two classes to remove is a progression of step $dp$. Thus from old upper and lower lines $rw/(Dd)+e$ and $sw/(Dd)-f$, with $D=10^{21}$, a valid upper update subtracts twice a lower bound for the removed classes. Given an old lower line $(v,d_0)$ this replaces $(r,e)$ by $(r-2\lfloor v/p\rfloor,e+2d_0)$. A valid lower update uses an old upper line $(u_0,b_0)$ and replaces $(s,f)$ by $(s-2\lceil u_0/p\rceil,f+2b_0)$. The old upper bound and the zero lower bound are also valid. The grid in `lines()` only selects permissible combinations of these inequalities. The lines hold for all $w$, including between grid points.

Every twin centre in these decades is a multiple of six, so take $d=6$. The kth centre by distance to either end of its block lies at distance at least $6D(k-e)/r$ from that end, for each final upper line $(r,e)$. These are distances before normalization. Consequently their sum is bounded below by

$$
I(n)=\int_0^n \max\left(0,\max_{r,e}6D(v-e)/r\right)\,dv .
$$

Indeed the integrand is nondecreasing, so the right-endpoint sum dominates the integral. The checker chooses 187 valid affine pieces, integrates them and rounds each completed piece down. Their maximality is unnecessary for a lower bound.

The exact comparisons in `compare()` verify that $I(n)\ge nz$ throughout $0\le n\le10^{18}$ and

$$
I(n)\ge n(z+548000000)\quad (10^9\le n\le10^{18}).
$$

To see the comparison, on a piece $[l,r']$ with slope $2s$ and intercept $-2se$, the lower integral is $A+s((n-e)^2-(l-e)^2)$ with $A$ the accumulated integer lower bound. Subtract $n[3\cdot10^{12}(n-2E_i)/R_i+m]$ for each old index, with $m$ the requested extra displacement. Check the resulting quadratic at both endpoints and its internal minimum, if any. For the zero branch of $z$ use nonnegativity when $m=0$. All five old real lines are positive on $n\ge10^9$. The upper limit exceeds each decade count. A deliberately larger $m=550000000$ fails this test.

In particular, the true normalized block mean $y$ lies in the old interval and, for $n\ge10^9$, stays an extra $q=548000000/X$ inside both ends. If $h\ne T$ this forces $y$ at least $q$ farther from $T$ than $h$ on the same side.

## 3. Passing the improvement through aggregate charges

Put $C=17/2$ and $\lambda=12/5$. On $1/10\le h\le1$ the exact tilt in each decade satisfies

$$
|F'(h)|\ge C F(h)+\lambda(T-h).
$$

For $h<T$ multiply by $h^2/(T-h)$ and check $(C-\lambda)h^2+(1-CT)h+T\ge0$. For $h>T$ the polynomial is $(\lambda-C)h^2+(1+CT)h+T$. The equality case $h=T$ is immediate. Both interval tests use exact rational arithmetic.

On a large block the identity

$$
F(y)-F(h)=F'(h)(y-h)+\frac{T^2(y-h)^2}{yh^2}
$$

implies the following bound. The first term is at least $q|F'(h)|$ by the displacement result, also valid when $h=T$. The remainder is at least $T^2(y-h)^2$. Completing the square gives

$$
F(y)-F(h)\ge q[C F(h)+\lambda(T-y)]-\frac{\lambda^2 q^2}{4T^2}.
$$

On a smaller block the left side is nonnegative by clamping. The bracket is at most 19, since $F(h)\le2$, $T\in[.54,.541]$ and $|T-y|\le1/2$. Hence subtracting $19q$ makes the inequality valid there too.

If $n<10^9$ and lane 3 or 4 wins, all $z_i$ must vanish. Indeed the unrounded line for index 2 exceeds each of those two lines by more than 1, verified at both ends of $[0,10^9]$. In a zero tie the selected index is 4, and the line for index 0 forces $n<13000000$. Thus, with the five histogram values $H_i$, at most

$$
S=10^9(H_0+H_1+H_2)+13000000 H_4
$$

centres lie in small blocks.

The two reciprocals at centre $c$ sum to more than $2/c$. Add $2c/u^2$ per centre and apply convexity within each block. The original lower bound in this decade is $(L/K-M)/u^2$. Since $\sum ny=M/(2X)$, the additional lower contribution just proved is

$$
\frac{2}{XT^2}\left(q\left[CG+\lambda\left(TN-\frac{M}{2X}\right)-19S\right]
-\frac{N\lambda^2 q^2}{4T^2}\right).
$$

The checker rounds each contribution down at scale $K$. The two extra numerators are 5097822897397430629 and 457676190494844842.

## 4. The extension

Divide each of the twenty published blocks of length $3\cdot10^{12}$ into its sixteen equal subblocks, length 187500000000. Each endpoint is 4 modulo 6 and cannot split a twin. For each subblock with right endpoint $b$ and at least $n$ pairs, choose $n$ such pairs. By the tangent inequality $2/c\ge2/b+2(b-c)/b^2$, its total is at least $2n/b+2I(n)/b^2$. Add the individually rounded-down contributions. No centre past $X_2$ is used and a further disjoint count may begin there.

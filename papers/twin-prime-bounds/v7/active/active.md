# Replacing only credited active third terms on the fixed v6 selection

Use the original seven-unit weight and the selected 3,490 cubes of side \(1/800\) in v6, Part V. Each is a union of \(20^3\) fine cells with denominator \(N=16000\). Keep every previous decision outside the selected cubes and every previously uncredited fine cell inside them. On the other fine cells compare the old and new direct lower numerators and keep the larger. This changes no ownership of fourth through seventh terms and no decision on the competing fifth terms. All earlier withdrawals remain in force. In particular this calculation does not require a new cut or a second subtraction for descendants.

| Quantity | Result |
|---|---:|
| Selected cubes | 3,490 |
| Cubes strictly improved | 476 |
| Original positive fine cells | 21,578,570 |
| Fine cells strictly improved | 2,806,707 |
| Previous direct numerator | 601757562726363 |
| Revised direct numerator | 601799878617553 |
| Additional deduction | **42315891190** |

The denominator is \(10^{18}\). The last row is the increment over the old direct sum, before any change of weights. It cannot be credited in addition to the revised direct sum.

## Previous direct calculation

On a fine cell write the lower exponents as \((i,j,k)/N\) with \(t>u>v\) on its ordered portion. The selected indices stay in \(.160\le t<.200,\ .100\le u<t,\ .035\le v<\min(u,.110)\). Use the v6 conditions \(t+4u<.98\) and active third estimate \(H_0>D=t+u+3v\) at the upper corner, which suffice throughout the ordered interior. Here \(H_0\) is the original third level including the conditional pair tests. The parent bound \(P\) in units \(1/(8N)\) is the v6 upper bound for \(8NH_0\). The previous lower level \(b_0\) in the same units is calculated using the two flexible pair placements, the v5 bridge and the 36-pair v6 criterion.

The header previous.hpp retains the v6 table generation, weight, parent bounds, active test and gap formula. The outer loops run on the selected cubes only. The program recomputes each of their previous direct sums and rejects any discrepancy with reference.txt. This reference is the join of the v6 files selected.txt and active16000.txt on the three cube indices.

## Additional level test

For an integer \(b>b_0>P\), set \(J=b/(8N)\) and \(\epsilon=1/(24N)\). Use the narrowed second-group capacity interval
\[
 L=2J-1+\epsilon,\qquad U=(2-2J)/3-\epsilon,
 \qquad S=J-L,\quad w=U-L.
\]
Require \(w\ge0\). For each partition of the three prescribed factors into loads \(x,y,z\), use subscripts \(-,+\) for their lower and upper cell bounds. Exclude \(y_+>U\), and intersect all its scale intervals with
\[
 [x_+,\min(S-z_+,J-y_+-z_+)] .
\]
For each \(0\le p\le14\), put \(l=pv_+\) and \(r=(p+1)w\). The three alternatives add the following intervals before intersection.

1. Use \([x_++l,x_-+r]\) for the first group.
2. Use the whole feasible scale interval if \(U-y_+\ge l\) and \(U-y_-\le r\) for the second group.
3. Use \([S-z_--r,S-z_+-l]\) for the third group.

These conditions place at least one of the three separate residuals \(a-x,U-y,S-a-z\) in \([pv,(p+1)w]\) at each point of the cell. Each residual is at most \(S<1/2\), and \(15v\ge .525\), so larger counts cannot pass. The chosen level must cover \([0,1/3]\) by the union of the resulting closed intervals. The check is sufficient on the entire ordered cell and imposes the joint capacity restriction explicitly.

To recall why the packing works, if the second or third residual is at most \(w\), close that group at its current load. Otherwise the capacities separately available in these two groups sum to their joint residual plus \(w\). If the first residual is at most \(w\), one of the last two groups can take the next factor by the ordered square test. Repeat until a group closes or the tail ends. For \(p>0\), put successive factors larger than \(w\) into the tested group until an immediate condition holds or \(p\) factors have been inserted. They fit because each exponent is at most \(v\), and until closure the untested flexible group has residual greater than \(w\), so the joint bound is respected. After \(p\) insertions the tested residual is below \(w\). If a tail factor of exponent at most \(w\) occurs sooner, all later ones are at most \(w\). Place them in group two until its load reaches \(L\) or the tail ends. Once a group closes the remaining two accept the suffix by the square tests. This proves the needed part of the v6 repeated-factor rule independently of the exact gap characterization.

Since \(J>H_0>D\) and \(t+4u<.98\), all prescribed square tests hold. The split lower sieve tails satisfy the remaining square tests as in v6. The narrowed interval supplies margins \(\epsilon,3\epsilon\) in the two nontrivial scale tests because \(2J-B\le1-\epsilon\) and \(2J+3B\le2-3\epsilon\) for every final second capacity \(B\in[L,U]\). Use a representative tuple at each fixed scale, freeze its assignment on relative prime boxes and take the usual interior limits. No hypothesis about the winning flexible pair level is needed for this explicit sufficient test.

## Lower numerators and verification

Use the same normalized sieve function table and error allowance as v6, Part V. Put \(M=200000\), \(Q=10^{13}\),
\[
 a_0=\left\lceil\frac{M(P-8(i+j+k))}{8k}\right\rceil,
 \qquad d_b=\left\lfloor\frac{M(b-P)}{8(k+1)}\right\rfloor .
\]
Ignore \(a_0\ge12M\). Activity gives \(a_0\ge2M\). The upper starting argument and lower increment permit the table difference by concavity and monotonicity of the lower sieve function above 2. With table entries \(f_n\) at scale \(Q\), use
\[
 A_b=\max(0,f_{\min(12M,a_0+d_b)}-f_{a_0}-4000).
\]
For original pair weight \(g\), the direct numerator is
\[
 C_b=\left\lfloor
 \frac{10^5 N g A_b}{7(i+1)(j+1)k(k+1)(1+1_{i=j})}
 \right\rfloor .
\]
The density factor comes from integrating \(1/v^2\) and using lower bounds on \(1/t\) and \(1/u\). The only possible ordering triangle is \(i=j\). The earlier direct amount is \(C_{b_0}\). Skip zero earlier amounts. If a new level passes use \(\max(C_{b_0},C_b)\), which credits a single lower bound for this cell. All scaled numerator products in the division use signed 128-bit arithmetic. Each is below \(10^{24}\) from \(g\le7\) and \(A_b\le Q\).

The search in delay.hpp starts at \(b_0+1\) and bisects only after success. Only tested successes enter. A missed success cannot increase the result. The implementation stores at most \(8+27(1+2\cdot14)=791\) intervals in 800 slots. It combines intervals sharing the first-subset start. At every strictly improved cell, interval_check.hpp independently enumerates all 27 labelled assignments in base three and all 15 count choices, then sorts and merges the intervals without the search implementation's pruning. The program aborts if this complete test fails.

The two data files reference.txt and revised.txt have the same four integer columns, namely the three lower indices at denominator 800 and the direct numerator. The latter file replaces the former on the selected cubes. In addition to the internal checks, verify.py compares the full key sets and tests all 3,490 inequalities using arbitrary-precision integers. Its optional argument checks the exact prior selection and every reference amount against the original v6 files.

From this directory run

~~~sh
g++ -O3 -std=c++17 -Wall -Wextra -fopenmp replay.cpp -o replay
./replay > repeated.txt 2> repeated.log
cmp repeated.txt revised.txt
cmp repeated.log replay.log
python3 -B verify.py
~~~

With a copy of the v6 source tree one can also run

~~~sh
python3 -B verify.py /path/to/v6/third
~~~

The loop requests three OpenMP threads. Compiling without OpenMP runs the same integer calculation on one thread.

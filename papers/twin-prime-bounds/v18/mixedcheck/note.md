# Interval check of the mixed first-term improvement

The old computation is the run-based independent traversal in v13/switch/cross.cpp. It uses the v8 slot and terminal rules, the v9 weights, and the v13 upper charges for first and second extractions. The new calculation alters the first charge only. The adaptive placement extension is required here. The more restrictive localization statement in the compact proof of v14 alone asks for one fixed designation to cover all tails at each point.

## A separate cover test

Use thousandths for the exponents in this test. For each positive labelled profile collect all nonempty proper subset enclosures \([l,h]\) on its constrained section of total exponent 1000. For \(J\in\{604,609,614,619\}\) put
\[
 L=2J-1000,\quad S=1000-J,\quad U=\lfloor2S/3\rfloor,\quad w=U-L .
\]
Keep all spans with \(h\le S\). The available set consists of \([0,w],[L,U]\) and, for each retained span, the intervals
\[
 [h-w,l-1],\qquad [S-l-w,S-h].
\]
These are the closed fitting intervals for the independent capacity argument in the window proof. The first outer group reserves a full unit of slack. Different tails may use different designated subsets. On each separated tail box freeze the designation and partition before applying signed transfer. The margins persist as in the adaptive localization argument.

A slot \(i\) denotes the closed interval \([i,i+1]\). Integer endpoints make slot coverage equivalent to union membership of the entire slot. A level is accepted for \(40\le z\le199\) if slot \(z\) is covered, or if each \(0\le u\le z\) has either slot \(u\) covered or both slots \(z+u,z+u+1\) covered. This latter pair is precisely the sum of two unit intervals. The first exponent itself is below 200 in the interiors, so \(3t<J\) there, including the last interval at the lowest tested level.

The interval implementation sorts the enclosures by increasing left endpoint. Since each width is 1 or 2, the right endpoints are nondecreasing in that order. Thus the two outer lists are monotone in opposite directions. Merge them with the middle interval to obtain the missing slot ranges. A missing \(u\in[a,b]\) with \(u\le z\) and a missing sum slot in \([c,d]\) witness failure exactly when
\[
 \max(a,c-1-z)\le \min(b,z,d-z).
\]
After ignoring vacuous inequalities this is
\[
 \max(a,c-1-b,\lfloor c/2\rfloor)\le z\le d-a.
\]
The program skips any initial rejected segment certified this way. At all unresolved indices a two-pointer scan directly checks for an intersection with a missing sum slot. Every length, section number and leading index has an independent first-profile test with a boolean array and a literal loop over all \(u\), repeated on every 1024th profile thereafter.

The initial level array is zero. The value 599 is never used. There is no test against the old level or its previous price during the coverage calculation. Each higher successful level replaces a lower one. The inherited interval code also computes slots beyond 199, but the price lookup is confined to 40 through 199. A positive stored level is \(10J\), so its index in audit::direct is \(60J-36000\), one of 240, 540, 840 or 1140.

## Which charge changes

Let \(a_z\) be the v13 least upper charge for the first term on a thousandth interval. Where the new test succeeds take
\[
 a'_z=\min\{a_z,\operatorname{direct}[60J-36000,z]\}.
\]
Use the value at the highest successful \(J\) only. This keeps a valid earlier charge even if endpoint roundings differ. It does not require monotonicity of the rounded table. The constant level lies above \(T(t)\) on the whole priced range. The affine and five-piece evaluations of the upper charge therefore remain applicable. No direct level .600 is inferred when there is no designated subproduct attaining it.

For every hundredth band \(I\), keep the previous sum \(b_I\) of the improved pair prices, including all regional alternatives. Write \(T_I\) for its previous reference budget rounded down to the charge scale. The revised regional credit is
\[
 P'=\sum_I\max\{b_I,T_I-\sum_{z\in I}a'_z\}.
\]
The second argument takes the place of **all** pairs and their descendants in the same band. Before the section factor the updated saving is
\[
 q'=\max(P'+B,C,L_c),
\]
where \(B\) is the old v13 terminal saving, \(C\) the nonnegative guaranteed direct saving and \(L_c\) the chord saving. Only the first comparison includes \(B\). Keep the v13 denominator, Eulerian section volume, multiplicity factorials and positive weight deficit. With the same section multiplier \(A\), the amount to replace is \(\lfloor Aq\rfloor\) by \(\lfloor Aq'\rfloor\). No new full gross deduction is added.

## Compatibility with the v17 terminal saving

The first-term replacement has prescribed least exponent below .200. The terminal improvement concerns the disjoint interval from .200 to \(5/24\). Nevertheless the **whole-section** direct and chord estimates must still be compared separately. The following argument checks this comparison.

Use the v17 notation for the uniform terminal gain \(G\), its guarded value \(G_*\) for the selected chord, and the separate simpler terminal lower value \(T\). Its comparison does not require a relation between \(B\) and \(T\). Let
\[
 e=\max\{G_*,G-(L_c-\max(T,C))_+\}.
\]
The v17 comparison proves \(0\le G_*\le G\). The three values \(P'+B+G, T+G, C+G\) are available by the same arguments as before. For zero direct credit the former suffices. The adapted first-term estimate does not alter the level or the sign in the terminal subtraction. The chord argument gives \(L_c+G_*\), and its designated-subset rule is unchanged.

If \(q'=P'+B\) or \(q'=C\), use \(e\le G\). If \(q'=L_c\), then \(L_c+G_*\) is available. The other candidate is no larger than \(\max(T,C)+G\), also available. Thus \(q'+e\) is a valid saving in every case. This uses the actual v17 fallback loss, which does not assume the old regional price won. The existing v17 section payment \(\lfloor Ae\rfloor\) remains valid because \(\lfloor Aq'\rfloor+\lfloor Ae\rfloor\le\lfloor A(q'+e)\rfloor\). A fresh estimate of \(G\) cannot also be added to this same payment.

## Data and checks

The production table was generated with two OpenMP threads. In the old columns the complete v13 result for each length was recovered, including all three control amounts. The revised table matched the separate forward computation on all 710 rows byte for byte. The independent interval and original-price controls were performed on 1736 and 7102 profiles, respectively for four and five labels. Of 8650910 profiles, 76492 had a larger final section floor.

| Labels | Profiles | Previous amount | New amount | Increase |
|---:|---:|---:|---:|---:|
| 4 | 1567829 | 330061483622115 | 330116601726606 | 55118104491 |
| 5 | 7083081 | 21503580428289 | 21504057166041 | 476737752 |

Amounts are in units of \(10^{-18}\). Replacing this one component of v17 reduces the coefficient by 55594842243 units. No other change enters that difference.

Each row lists the number of labels, the section number, the least label index, the profile count, the sum of previous section floors and the sum of revised section floors. The two price calculations share the established v13 charge definitions and raw slot data. The different traversals and coverage tests cross-check their implementation. The stress test repeated 54 complete leading rows with 270176 profiles. The tests do not supply an independent proof of the signed discrepancy input.

To rebuild both mixed traversals run the following from the version root. The combined command regenerates the v4 slot table and uses the v9 replacement of sector 3. It compares the result with the archived outputs of both methods. In the included v8 file the entry point is renamed and never called. Some compilers warn about its implicit return.

~~~sh
python3 -B reprice.py --part mixed
~~~

# Independent check of the four-factor proof

I find no incorrect payment in the audited direct.cpp or its stated placement conditions. The argument uses the v14 compact signed transfer, split sieve, placement lemma, base integrals and deficit upper mass. On the switched side this review checks how the chosen v16/brief credit enters the bound. It does not independently reprice the millions of product cells.

## Scope and signs

Use the original third level \(H\), \(s=x+y+v\), and \(G=(w(x)+w(y)-1)_+\). The third term enters the count with coefficient \(-G\). At \(H\le s+2v\) its old lower ordinate is zero. If a selection \(D=\min(T(a),1-m)\) satisfies \(D>s+2v\), then the third term alone can use the new lower ordinate. The existing first and second square tests persist at the higher level. The new inequality gives the third test and the first test for the lower tail. Both large-prime branches in the split lower estimate are included. No child is attached to this improvement.

At \(H>s+2v\) expand the third count by the least remaining prime down to .005. The negative boundary uses the same \(H\), giving lower-sieve slack because \(H-s>2v\). The child is positive. The delay equation for \(f\) with unchanged \(H\) gives the exact same boundary and old child in the continuous term. The child may use any level \(U>H\) admitted at its four-factor point, thus saving \(G[F((H-s-z)/z)-F((U-s-z)/z)]\) times the reciprocal measure with a further \(1/z\). Here \(H-s>2v>2z\) ensures a valid upper argument strictly above one. Even if an earlier selection is the winning child witness, the gain starts at the old \(H\). There is no separate third payment in this case.

Every improving selection reaches a value strictly above \(1/2\). Work first at total level \(J\) strictly between \(H\) and the new level, also exceeding the new activity threshold if required. In the prescribed-factor lemma the complement's square test is needed only through the last selected position. There \(J<1-m\) and the selected sum lies strictly between \(2J-1\) and \((2-2J)/3\). Later positions use the ordinary ordered square tests, already inherited or supplied by the new activity. The new fourth test follows from \(s+2z<H\). This argument applies on compact interiors with power slack fixed before the arithmetic limit. On exterior strips negative counts may be omitted and the positive fourth child has prefix exponent \(s+z<H<5/8\). The ordinary prefix strip lemma applies. Equalities on cell faces cost zero in the limit.

The disjoint third cases and the fourth child form a single alternative to the old continuation. Do not subtract the old depth-four or deeper credits as well. The switched contribution is a separate term, the majorant's nonnegative deficit. Its profile coefficients already include the weight normalization and label multiplicities. The full v16/brief credit belongs to the compact upper mass if that entire mass is used. There is no scaling by the fraction of third cells improved. The v16 extended switched credits belong to another calculation.

## Cell tests

For an old conditional selection the low-corner test is necessary because \(a+m<T(a)\) is equivalent to \(a+2m<1,\ 5a+2m<2\). Its eligibility implies \(T(a)+m<1\), allowing the extra cap on the parent upper bound. Every candidate has slope at most \(1/2\) in each coordinate on each affine piece. Subtracting \(x+y+3v\) makes it decreasing in all coordinates. A high-corner conditional witness remains eligible everywhere below it. Thus the high-corner value \(A\) controls the activity *difference*. It need not itself be a lower bound for \(H\). For instance at \(N=200,(t,u,k,l)=(14,13,12,7)\) the low and high parent levels in units \(1/(8N)\) are 964 and 968, with \(P=968\) and child lower bound 984. The current code uses the difference correctly.

The inactive criterion \(P\le8(t+u+3k)\) forces a start of 2. The lower increment uses the high-corner threshold \(8(t+u+3k+5)\). On active children the upper start uses the low corner of the sum and terminal exponent, and the lower increment uses the high terminal exponent. Concavity of \(f\) on \([2,\infty)\) and of \(-F\) on \([1,\infty)\) permits the two rounding directions together. At or beyond 12 skipping a cell is safe. If the end alone crosses 12 one can truncate it. The two ordinate allowances total 50 units. The earlier three masks with last position omitted and selected sets \(\{1\},\{1,2\},\{1,2,3\}\) have guaranteed levels at most \(P\). The other masks were checked by enumerating selected positions directly, including the single fourth selection.

All used leading bins have constant heights up to but excluding .250. The program's strict inequality between the last two indices separates the terminal interval from all preceding ones. At a tie among earlier indices the factorial divides the symmetric integral on their common cell, including the run of length three. For an earlier index \(i\), convexity of the reciprocal gives a lower integral \(2/(2i+1)\). For terminal index \(r\), the exact integral of \(dt/t^2\) is \(N/[r(r+1)]\). With \(g=10^5G\) and the ordinate saving \(q/10^{12}\), multiplying by \(10^{18}\) gives the factor \(10gq\). The two floors, per cell at scale \(2^{30}\) and per leading pair after dividing by this scale, preserve the bound.

For \(N\le8000\), the raw numerator is at most \(2^{30}\cdot10^6\cdot8000\cdot8\cdot2\cdot10^{12}<2^{107}\). The preceding denominator is below \(6\cdot4000^3\), in signed 64-bit range. Full denominators are below \(6\cdot4000^3\cdot 2000^2<2^{61}\). In the inactive branch, if the numerator in the ceiling helper is negative, the clamp at \(2M\) renders the signed division immaterial. The start rounded before any clamp has magnitude below \(2\cdot10^9\) already using \(r\ge N/200\). More directly the positive part before division by \(M\) is below 125, with \(M=200000\). The scaled differences and threshold products fit signed 64 bits. Table integrals use 128 bits, and each table pairwise sum uses at most \(4\cdot10^{12}\). Addition begins below \(2^{121}\) by the preceding check, so adding the raw cell bound cannot overflow a signed 128-bit total before the next check. The conversions and final 64-bit sums have explicit checks. These checks require assertions enabled, as enforced by the source.

## Reproduction

In this directory run Python 3.10 or later and GCC with undefined-behavior checks.

~~~sh
python3 -B trace.py
~~~

The program builds the original C++ source and an instrumented copy in a temporary directory. Each build runs without OpenMP. The two ledgers and total lines must be byte-identical. Python computes the tables independently by doubled partial sums minus endpoints. It evaluates the old level at the high corner, checks all ordered corners, and enumerates the subsets through the last selected index. It checks every reported \(P,A,V,K,q\) where applicable and the actual integer difference of each C++ accumulator. It also evaluates every fourth choice before the C++ start and level pruning, and requires each omitted payment to be zero. The output trace hashes identify the per-cell comparisons. The source hashes identify the reviewed versions.

At \(N=200\), all 15,847 triple records, 1,667 inactive evaluations and 36,874 fourth evaluations match. There were 92,377 possible fourth cells, of which the program skipped 55,503. Exactly 8,875 fourth cells paid. The 483 output rows agree byte for byte and pay 2,191,231,472,266,273 units. The inactive payment vanishes on this mesh, so I also checked the entire inactive branch at \(N=400\). All 14,458 evaluations match, including 10 positive cells totalling 9,927,808,070,769 units. The first paying cell \((75,67,33)\) has \(P=A=1904\), low and high thresholds 1928 and 1968 and a witness selecting positions 2 and 3 with lower level 1976.

For the compact inputs of this check, in units \(10^{-18}\), the available starting numerator before any four-factor payment is
\[
 3049112845227181922+49915822729226402+93766215481725695+1
 -2463565713407567=3190331317724726453.
\]
The coarse \(N=200\) result is 3188140086252460180. It is a diagnostic. No high-density endpoint is certified by this run.

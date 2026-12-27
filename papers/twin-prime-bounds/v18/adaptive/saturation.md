# Completing a sieve tail removes the extra freedom in (4.16)

An apparent gain from the weaker power conditions on [page 21 of Pascadi, arXiv:2505.00653v2](https://arxiv.org/pdf/2505.00653v2#page=21) disappears when the placement must work for an entire sieve support. The comparison below concerns feasibility. It uses no exponential sum bound, and it remains valid at a fixed positive lower cutoff on the tail.

## Two tests

Let \(n\) be the logarithmic scale of the designated inner variable, and let \(x,y,z\) be the three loads of an assignment of an ordered list of exponents to groups. The original conditions with common margin \(c>0\) are
\[
 x\le n-c,\qquad 2n+y+2z\le1-c,\qquad
 2n+5y+2z\le2-c.                                      \tag{A}
\]
We compare the following relaxation, with \(\kappa>0\),
\[
 x\le n-\kappa,\qquad 2n+y+2z\le1-\kappa,\qquad
 39n+11x+125y+50z\le50.                               \tag{B}
\]
In (4.16) the exponent \(\theta=7/32\) gives the coefficients \(39/25,11/25\) on \(n,x\) in the last test. Here its margin has been removed completely, and the test \(71n+93y+50z<50\) has also been dropped. Thus (B) covers even this further relaxation of (4.16). Conversely, (A) implies (B) with \(\kappa=c\) and a saving of \(36c\) in the last test. The omitted test also holds with a saving of \(71c/2\), since
\[
 71n+93y+50z\le21(2n+y+2z)+\tfrac{29}2(2n+5y+2z).
\]
Fixed power margins suffice for these comparisons. The exact multiples of the small parameter in the analytic theorem can be obtained by reducing that parameter.

## Support and result

Take a prescribed prefix of nonincreasing positive entries of sum \(P\), total level \(J\ge1/2\), residual \(d=J-P>0\), and cutoff \(b>0\) no larger than the last prescribed entry when present. Require the square tests
\[
 \sum_{i<j} t_i+2t_j\le J
\]
on the prefix. Use either upper tails with \(d\ge b\), or lower tails with \(d\ge2b\). A tail is a strictly decreasing list below \(b\), including the empty list, whose cubic tests
\[
 \sum_{i<j}s_i+3s_j\le d
\]
hold at odd tail positions for the upper support and even ones for the lower. The concatenation satisfies all square tests. At an untested tail position use the preceding cubic test and order, or \(2b\le d\) for the first lower position.

**Proposition.** Fix \(n\), \(0<\nu\le\kappa/200\) and \(b\ge2\nu\). Suppose for every tail in the chosen support with entries at least \(\nu\), the concatenation admits some assignment satisfying (B). Then every tail in this support, even with arbitrary strictly positive entries, admits an assignment satisfying (A) with \(c=\kappa/6\). The assignment may change with the tail. For the lower sieve apply the result to both supports. When \(n\) comes from a fixed subset of labels, keep that subset throughout.

## Proof

A completion operation will be used twice. Start with the prefix and an allowed tail with all entries above \(2\nu\), possibly empty. If its remaining level is \(R\), put
\[
 k=\max(0,\lfloor R/\nu\rfloor-3).
\]
For \(k>0\) append the \(k\) entries
\[
 u_i=\nu\left(1+\frac{k+1-i}{(k+1)^3}\right),
 \qquad 1\le i\le k.
\]
They decrease strictly between \(\nu\) and \(2\nu\). All additional cubic tests hold regardless of parity because
\((k+2)(1+(k+1)^{-2})<k+3\le R/\nu\).
For \(k=0\) append nothing. The final unused level is \(0\le r<4\nu\) in both cases.

Choose a successful assignment of the completed list and write \(\Delta=n-x\ge\kappa\). Substituting \(z=J-r-x-y\) into (B) gives
\[
 \begin{aligned}
 y&\ge 2J-1+2\Delta+\kappa-2r,\\
 y&\le(2-2J)/3-(13/25)\Delta+2r/3,\\
 z&\le1-J-n-\Delta-\kappa+r.
 \end{aligned}                                                    \tag{1}
\]
In particular \(r<\kappa/50\). Put
\[
 a=n-\kappa/6,\qquad L=2J-1+\kappa/2,\qquad
 U=(2-2J)/3-\kappa/2,\quad S=J-L,\quad w=U-L.
\]
Equation (1) yields \(y>L+2\kappa\), \(y<U\), \(x\le a\), \(z\le S-a\), using \(13/25-1/75>1/2\).

First complete the empty tail. The inequalities imply \(0\le L<U\le J\), \(0\le a\le S\), \(w>2\kappa\), in particular \(w>2\nu\). They already rule out \(J\ge5/8\).

Now take any allowed positive tail. Keep all prescribed entries and only tail entries larger than \(w\). This is a valid initial segment. Complete it as above. By (1), removing the appended entries leaves an assignment under the three independent caps \((a,U,S-a)\). In particular the sublist of **all** entries larger than \(w\) fits these caps.

For completeness we give the conversion to capacities of sum \(J\). Replay such an assignment of the large entries in order, stopping when the second load reaches \(L\) or the third reaches \(J-U-a\), checking the initial state too and giving the third priority at an initial tie. If the second load triggers first, set \(B\) equal to it. Then \(L\le B\le U\), and the third load is at most \(J-U-a\). If the third triggers first, set \(B\) equal to \(J-a\) minus that load. Then \(L\le B\le U\) and the second load is at most \(L\). If neither triggers, add the remaining entries to group two until it reaches \(L\) or the list ends. None exceeds \(U-L\), so the second load stays at most \(U\). In the latter case take \(B=L\). Once a group has reached its capacity, the two other capacities left over sum to at least twice the next entry by the square test. Continue by placing each next entry in one of those two groups. Thus the entire list fits \((a,B,J-a-B)\). This is the ordered square argument of v14/compact/base/placement.md.

Finally the last two left sides of (A) are bounded by
\[
 2J-B+\kappa/3\le1-\kappa/6,\qquad
 2J+3B+\kappa/3\le2-7\kappa/6.
\]
The first side uses \(x\le a\). This proves the result.

## Exact finite reduction

At fixed \(J,n\) and under the assumptions above, the consequence is stronger than conversion of the last power inequality. Only tails with all entries above \(w\) must be inspected for the independent capacity test. If \(m\ge1\) is their length, \((m+1)w<d\) follows from their final square test. For each such tail, including the empty one, list the triples of loads \((x,y,z)\) achieved on entries above \(w\) with \(y\le U\). Their intervals \([x,S-z]\) cover precisely the values of \(a\) permitted by the independent capacities. The condition on \(a\) is membership in the intersection of these unions over tails. For each fixed positive \(w\) the dimension is bounded. Failure has a finite linear description with quantification over the tail entries and the scale, allowing strict inequalities. This does not replace those real quantifiers by a sample grid.

## Varying the permitted scale

The same equivalence applies to the rule in adaptive.md allowing a choice of \(n\) from a fixed set of available label sums **after** seeing the tail. For each required tail suppose some scale and assignment satisfy (B), with the same \(\kappa\). On completing the empty tail use any resulting scale to infer \(w>2\nu\), which is independent of the chosen scale. For each later completion take the scale supplied for that completion, use \(a=n-\kappa/6\), and retain that choice only while replaying the assignment on the particular original tail. Equation (1) ensures \(a\in[0,S]\) for this choice too. The proof does not require two completions to use the same scale. Thus relaxing the load inequalities alone still gives no extra feasibility under the adaptive rule.

The exact scale test above changes accordingly. Each tail's union of intervals must contain some available \(a\). Requiring that their intersection contain a single available \(a\) is the stronger fixed choice. The separation example in adaptive.md distinguishes these two conditions. Both arguments require the stated freedom to append small entries. Further restrictions on the support can exclude the completions.

## A printed inequality on page 21

The second line of (4.17) in the cited v2 PDF contains the intermediate comparison \(X^{2-18\epsilon}\ll(N^2Q_2Q_3^2)^2\). For \(Q_i=1,\ N=X^{1/4},\ M=X^{3/4}\) and \(\epsilon=1/1000\), the scales satisfy (4.15), yet this comparison would require \(X^{1.982}\ll X\). The needed conclusion follows by placing the factors in the other order, using \(N,Q_3\gg1\) and (4.16),
\[
 Q_1(Q_2Q_3)^2\le (NQ_2Q_3)^2/N
 \ll (N^2Q_2Q_3^2)^2/N
 \le X^{2-18\epsilon}/N
 \ll MX^{1-18\epsilon}.
\]
This local correction says nothing about the other analytic steps in the proof of Proposition 4.4.

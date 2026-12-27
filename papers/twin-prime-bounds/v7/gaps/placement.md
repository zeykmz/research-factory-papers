# A placement for an arbitrary prescribed prefix

Consider a prescribed ordered prefix of total exponent \(\sigma\) followed by a nonincreasing tail with each exponent at most \(v>0\). Assume the ordered square tests at the working level \(J>1/2\) for the whole sequence. Thus the sum of exponents preceding each factor, plus twice its exponent, is at most \(J\). Select a subset of the prefix with total \(A\). For the complementary factors \(b_i\) in decreasing order put
\[
 M_*=\max_i\left(\sum_{j<i} b_j+2b_i\right),
\]
with value 0 for an empty complement. Write \(T(A)=\min((1+A)/2,1-3A/2)\). For an integer \(p\ge0\) put
\[
 V_p=\min\left(1-M_*,\ \frac{3+5p+3A}{6+8p},\ 1-\frac32(A+pv)\right).
\]
For \(1/2<J<V_p\), all scales \(0\le a\le1/3\) admit a packing into groups of capacities \((a,B,J-a-B)\) with \(2J-B<1\) and \(2J+3B<2\). The statement for \(p=0\) is the flexible placement of v5, Part VIII. The other values require no new test on the tail support.

**Proof.** In the notation \(L=2J-1,\ U=(2-2J)/3,\ S=1-J,\ w=U-L\), the three strict inequalities are
\[
 S>M_*,\qquad L-pw<A<U-pv .
\]
In particular \(J<5/8\). If \(A>L\), the ordinary flexible placement applies because \(J<\min(T(A),1-M_*)\). Here is the argument for completeness. When \(a>J-A\), set \(B=J-a\). Both remaining bins pack the entire sequence by the ordered square tests. We have \(B<A<U\) and \(B-L=S-a>0\). Otherwise put the selection into group two at \(B=A\) and try to place the complement in groups one and three. If this succeeds, continue with the tail by the square tests. At a first failure \(b_i\), write \(P=\sum_{j<i} b_j\) and let \(r\) be the load in group one. Then \(a<r+b_i\) and \(J-a-A<P-r+b_i\). Close group three at \(C=P-r+b_i\), keeping just the selected factors preceding \(b_i\) in group two. Its capacity \(B=J-a-C\) satisfies \(L<B<A<U\) because \(a+C<P+2b_i\le M_*<S\). The preceding selected factors fit by the ordered square test at \(b_i\), since their sum is at most \(J-P-2b_i<B\). Release all later factors and pack them in original order into groups one and two.

For \(A\le L\), first choose a small positive narrowing \(L'=L+\epsilon,\ U'=U-\epsilon\) so that the three strict inequalities persist with \(S'=J-L',\ w'=U'-L'\). In particular \(S'>1/3\). Place the selection in group two, and the complementary factors in groups one and three with separate limits \(a,S'-a\). The latter assignment is greedy, since the combined space before placing \(b_i\) is \(S'-\sum_{j<i}b_j>2b_i\). Calling the loads \(x,A,z\), this gives \(a+A+z\le S'+A<J\). The second residual satisfies
\[
 pv<U'-A<(p+1)w'.
\]
Thus the repeated large tail factor rule of v6, Part IV applies to group two. It leaves the tail packable with some final \(B\in[L',U']\). This proves the assertion. The argument also works on compact boxes with fixed positive lower bounds on the three strict gaps. In the first branch one can split at \(A=L+\epsilon\) instead of \(A=L\) to keep a fixed margin to \(L\), using the narrowed second branch whenever \(A\le L+\epsilon\). On that branch the weak joint inequality \(a+A+z\le J\) suffices, including at equality.

For a triple \(t,u,v\) the choices \(A=t+v\) and \(A=\sigma\) have \(M_*=2u\) and 0 respectively. Their values therefore cost only affine comparisons alongside the earlier levels. With a lower cutoff for \(v\), only finitely many \(p\) matter because \(pv<U<1/3\). At a fixed point with \(A<1/4\), the second entry of \(V_p\) increases with \(p\) and the third decreases, so one can maximize their minimum by comparing the adjacent integers at their crossing and the endpoint 0. When \(A\ge1/4\) the two entries are nonincreasing. A higher pointwise level does not automatically improve a numerical bound that also credits descendants.

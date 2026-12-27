# A choice between two sieve estimates

Let \(\pi_2(X)\) count primes \(p\le X\) for which \(p+2\) is prime. Write
\[
 C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right),\qquad
 \Pi_2(X)=\frac{2C_2X}{\log^2 X}.
\]
We obtain the following upper estimate in the normalization used in [version 3](https://github.com/zeykmz/research-factory-papers/tree/ad07d0357900bbfe7df64da505ab91bfb9b091c1/papers/twin-prime-bounds/v3), denoted v3 below.
\[
 \limsup_{X\to\infty}\frac{\pi_2(X)}{\Pi_2(X)}
 \le 3.162251601650749382 < 3.162252.
\]
The analytic dependencies of v3 are retained. The estimate allows finitely many twin primes.

## Local choices

A count with three prescribed prime factors enters the sieve majorant with a minus sign. We can raise its lower estimate directly by reassigning factors in a convolution modulus. We can also expand the count further by Buchstab's identity, with new opportunities to strengthen the estimates at later terms. These two savings are measured from the same starting point. Combining both in full would count part of the saving twice.

A second problem arises because the earlier integral estimates average over boxes. Replacing a small piece of a box can make the estimate for the whole box unusable. We put the new savings and the old boxes into one finite optimization problem. A minimum cut selects a family of triples on which to stop. The cut gives a short certificate of the choice. Only the value of that choice is needed for the bound.

## Inputs and notation

We use the definitions and proof of v3 by reference, in particular the [transfer to convolution estimates](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/count/supplement.md) using [Pascadi, §§4–5](https://arxiv.org/pdf/2505.00653v2) and [Maynard, §§4–5](https://arxiv.org/pdf/2006.07088v1). The attached reproduction archive contains the proof texts and numerical sources for the prior endpoint. As in v3, the main analytic issue is separation of the sieve weights into admissible convolution factors with uniform margins on the chosen boxes. All new depths are fixed before any limit is taken.

The weight \(w\) has values \(7,6,5,4,3,2,1,0\) on bins starting at \(0,.125,.155,.180,.200,.250,.261,.277\). Put \(g(t,u)=(w(t)+w(u)-7)_+\). For the decreasing exponents \(t_i\) of prime factors of \(p+2\), work on the set sifted to \(X^{1/8}\). With
\[
 R=7-\sum_i w(t_i)+\sum_{i<j}g(t_i,t_j)
\]
the weight \((R+(-R)_+)/7\) majorizes the desired indicator for large primes. The first summand supplies the principal sieve. The second, a nonnegative deficit, is estimated after switching. All new principal deductions are computed before switching.

Write \(\sigma_j=\sum_{i\le j}t_i\) and use the v3 levels \(H_j\) and auxiliary cutoff \(h=.001\). The normalized linear sieve functions satisfy \(F(s)=2/s\) for \(1\le s\le3\), \(f(s)=0\) up to 2, and \((sF(s))'=f(s-1)\), \((sf(s))'=F(s-1)\) beyond the initial ranges.

## Numerical statement

In units of \(10^{-18}\), the principal upper numerator in v3 is
\[
 3050622048093882176+47153536343122023+1-28809642962569359.
\]
The one unit pays for the earlier cutoff. All changes use exact differences after the corresponding Buchstab expansions at fixed inherited level. They do not require a further cutoff charge.

| Change | Reduction of the upper numerator |
|---|---:|
| Replacing selected third terms, net of all withdrawals, and adding eligible fifth terms elsewhere | 103213397696283 |
| Tenth term | 19096291412060 |
| Eleventh term | 10586914512378 |
| Replacing the switched estimate | 37425153723832 |
| Total reduction | **170321757344553** |

The original switched numerator 93455981933659094 is replaced by 93418556779935262. Thus the new endpoint is
\[
 3.162421923408093935-0.000170321757344553
 =3.162251601650749382.
\]
In this table every change is relative to v3. In particular the full positive third and fifth sums before selecting a strategy are diagnostic only.

The [public calculation of Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) gives 3.176883 in the same normalization. The work here is an AI-assisted preprint with internal verification. The comparison is with specified sources. No external validation of the analytic argument or worldwide priority is claimed.

## Why selecting together matters

Here is one decision that changes when shared costs are included. Index each of the first three exponents by the floor of 800 times its value. In cube \((155,153,55)\), direct replacement earns 156256079529 units and forgoes 7087778358 units of the additional fifth term. If this were the only replacement, it would displace 238856653689 units of earlier estimates. The net change in the deduction would be negative.

In the selected family, 142182236043 of those displaced units are already lost through other selected cubes. Adding this cube to the rest of the family therefore has the positive marginal value
\[
 156256079529-7087778358-(238856653689-142182236043)
 =52493883525.
\]
In all, 379 of the selected cubes would have a negative balance if used in isolation. Computing the loss independently in every fine cube gives a valid but weaker total deduction of 86778846427604 units for Parts II and III together. The shared-cost calculation raises it to 103213397696283. This comparison holds the analytic inputs and integration grids fixed.

The finite choice is verified twice. The first program reconstructs the cut from the edge lists. The second reads the selected indices as a witness and computes the direct sum without a graph algorithm. Both require correct integration bounds and a complete list of the previously credited cells. Part II describes their construction and the independent small-grid checks.

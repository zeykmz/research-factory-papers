# A seven-factor sieve estimate for twin primes

Let \(\pi_2(X)=\#\{p\le X:p,\ p+2\text{ prime}\}\), and let \(C_2=\prod_{\ell>2}(1-(\ell-1)^{-2})\) over primes. Put \(L_2=\limsup_{X\to\infty}\pi_2(X)\log^2 X/(2C_2X)\). We obtain two upper bounds for the same quantity.

* **Stand-alone computation.** \(L_2\le 3.162177757381564458\). Parts II–XIV give the proof with the estimates on progressions specified in Part II. The numerical inputs and code are in the compact directory. None of the earlier versions is required for this bound.
* **Extension of the earlier calculation.** \(L_2\le 3.156296420543426384\). Part XV reuses the other estimates in [version 13](https://github.com/zeykmz/research-factory-papers/tree/23d76b4f77780d197f03049835b8c9492e25dbf6/papers/twin-prime-bounds/v13) and its antecedents. It only changes the third integral and the lower estimates on eligible cells at four subsequent depths.

The common arithmetic input is [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20). We check the hypotheses of that signed estimate and the reduction to it. We do not prove Proposition 4.4 itself. The argument never requires a bound on the absolute error for each prescribed tuple.

## The stand-alone computation

We begin with a quadratic weight in the prime divisors of \(p+2\). Its negative part costs at most \(10M_*/3\) by applying the upper sieve to a product of primes shifted by minus two. For the remaining signed terms we reverse the sieve equations to obtain the principal term \(B\) and a third-coordinate charge \(C\). We then improve four successive estimates, retaining each improved level when continuing. This gives the following integer ledger in units of \(10^{-18}\).

| Term | Direction | Numerator |
|:---|:---|---:|
| Principal expression \(B\) | upper | 3049112845227181922 |
| Third integral \(C\) | upper | 49914180035651916 |
| Small cutoff | upper | 1 |
| Charge \(10M_*/3\) | upper | 93766215481725695 |
| Sum before continuation | upper | 3192793240744559534 |
| Four successive deductions | lower | 30615483362995076 |
| **Result** | **upper** | **3162177757381564458** |

The calculation can also omit the refined integration of \(C\) and use the cruder bound in Part V. This gives 3.164711314165194996. The two values for \(C\) are alternative upper estimates of a single integral.

## Comparison and scope

[Pascadi, p. 32](https://arxiv.org/pdf/2505.00653v2#page=32) gives 3.20254. A [working manuscript by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) reports 3.176883. Both comparisons use the same normalization. Our estimates are asymptotic, with no effective starting point. An upper estimate is compatible with finitely many twin primes. The calculations do not improve a bound for the gaps between consecutive primes. This preprint has not been externally refereed. The comparisons do not certify worldwide priority.

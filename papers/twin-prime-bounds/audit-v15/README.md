# Applying the unit-weight estimate to a product deficit

**Verification supplement to [v15](../v15/) and its [compact input](../v14/compact/).** This note makes explicit where to multiply by a coefficient exceeding one. The resulting product charge and both v15 endpoints are unchanged. All checks here are internal.

## A domain check that fails

The [localization theorem](../v14/compact/sieve/note.md) allows a weight between zero and one. For a fixed labelled product profile let
$$
d=\left(\sum_i w_i-1-\sum_{i<j}(w_i+w_j-1)_+\right)_+,\qquad c=\prod_B m_B!,
$$
where the multiplicities are for repeated bins. The five exponents
$$
(.186,.196,.201,.206,.211)
$$
sum to one and lie strictly inside five different bins. The first weight is .63023 and the other four are .5. The pair cost is four times .13023, giving $d=1.10931$ and $c=1$. There is a relatively open neighborhood in the section giving the same value. Even $d/c$ cannot be used without restriction as the localization weight.

## Unit weights first

Fix the bins before applying the [product estimate](../v14/compact/base/principal.md). On the corresponding labelled section, with any subdivisions needed to fix the designated scale, apply the upper estimate to its indicator with weight **one**. The number of original bin profiles is fixed independently of $X$. On each, $d/c$ is a fixed nonnegative scalar. Multiply the resulting inequality by this scalar and sum over the finitely many profiles. Equivalently the number of factors is at most eight, so $0\le d\le 7$. One can apply the theorem to $d/7$ and restore the factor $7/c$ outside. Neither argument inserts an unrestricted coefficient into the signed progression estimate.

For a sorted profile of length $r$, the labelled computation has permutation multiplier $r!/c$ and global divisor $r!$. With the integer deficit $z=100000d$, the coefficient used by [the polynomial summation](../v14/compact/mass/tensor.py) is exactly
$$
\frac{z(r!/c)}{100000\,r!}=\frac{z}{100000c}=7\frac{z}{700000c}.
$$
This is a rational identity before any rounding of reciprocal integrals. It applies to each directed moment. The independent fine-index formulation uses the corresponding multiplicities of the fine indices. Consequently the charge remains $10M_*/3$ in the shorter route. Where the extended route uses a finer product bound, the same argument applies separately on each subregion with fixed deficit, with the original individual prices left in place.

## Profile enumeration

The [direct enumerator](profiles.cpp) does not prune by deficit. It appends bins in nondecreasing order and stops only at the length limit or when the lower endpoint sum is already at least one. A section has positive volume exactly when its lower endpoint sum is below one and its upper endpoint sum exceeds one. The pair sum uses monotonicity of the step heights, verified from the input. The [comparison](check.py) checks each positive coefficient against the original Python summation by exact rational arithmetic.

| Length | Profiles of positive volume | Positive deficit | $d>1$ | $d/c>1$ | Maximum $d$ |
|---:|---:|---:|---:|---:|---:|
| 4 | 34,344 | 29,560 | 0 | 0 | .5 |
| 5 | 177,580 | 45,796 | 69 | 1 | 1.5 |
| 6 | 100,079 | 0 | 0 | 0 | 0 |
| 7 | 9,227 | 0 | 0 | 0 | 0 |
| 8 | 44 | 0 | 0 | 0 | 0 |

All **75,356** positive coefficients agree. The five-factor example occupies the unique bin profile with $d/c>1$. The numerical comparisons use the v14 compact weight file. The general unit-weight argument needs only the bound on the number of labels and nonnegative fixed exterior coefficients.

## Reproduce

Run in this directory in the repository with Python 3.11 or later, python-flint 0.9.0, and a C++17 compiler with the undefined behavior sanitizer. Keep assertions enabled.

~~~sh
sha256sum -c SHA256SUMS
python3 -B check.py > /tmp/twin-profiles.log
cmp /tmp/twin-profiles.log check.log
python3 -B probe.py > /tmp/twin-signs.log
cmp /tmp/twin-signs.log probe.txt
~~~

The [second script](probe.py) checks six pinned input files, the profile example, the eligible leading pair cells, convolution signs, two zero axes of the discrepancy matrix, and finite split-sieve inequalities. These checks test particular failure modes. They do not prove the analytic distribution input or establish worldwide priority. See [v15 verification](../v15/README.md) for the full numerical archive.

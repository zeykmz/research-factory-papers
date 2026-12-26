# Overlapping windows and zero correlations for Goldbach numbers under RH

**v2 · 27 December 2026 · Conditional research draft · Unrefereed**

[Paper (PDF)](paper.pdf) · [中文说明](README.zh.md) · [TeX source](Goldbach.tex) · [Reproduction archive](reproduction.zip) · [Previous edition on GitHub](https://github.com/zeykmz/research-factory-papers/tree/main/papers/goldbach-overlapping-windows/v1)

## Proposed result

Assume the Riemann hypothesis for the Riemann zeta function. Let $L=\log x$. The argument in this draft gives, for every sufficiently large real $x$, at least $10^{-12}L^2$ distinct even integers in

$$
(x,\ x+0.559L^2]
$$

with at least $10^{-9}x/L^2$ ordered prime representations each. Both primes must exceed $10^{-5}x$. The whole interval has at least $2\cdot10^{-9}x$ ordered pairs. The starting threshold is unknown. Individual exceptions remain possible. The binary Goldbach conjecture remains open.

## Which steps carry the improvement?

- **0.738** was the coefficient in v1, using two overlapping windows.
- **0.671** follows from fifteen windows, a capped quadratic inequality and a smoothed prime-pair estimate. This row uses Sections 2–3 and 5–8. It is independent of the zero-correlation argument in Section 4.
- **0.559** also uses a proposed factor of $5/6$ in a signed mean-square bound. Section 4 uses the restricted-support theorem of Rudnick and Sarnak with repeated indices included. It does not assume Montgomery’s pair-correlation conjecture.
- For **0.560**, the same proof gives stronger explicit counting constants. See the table on page 11. Appendix A gives noncomputational variants at 0.968 and 0.807.

The figures concern asymptotic leading coefficients. The draft makes no claim of priority or an effective range.

## Reproduction

From this directory or the unpacked archive, run the exact check with Python 3.9 or later. It uses the standard library. Do not enable Python optimization.

```sh
python3 -B verify.py --controls
```

[Verifier](verify.py) · [Rational data](weights.json) · [Expected output](checked.txt) · [File digests](SHA256SUMS) · [Release manifest](release-manifest.json)

The verifier tests 32,768 subsets by reducing them to 1,045 nonempty minimal blocks, bounds a trigonometric integral by integer arithmetic and checks the three rows on page 11. Two deliberately corrupted inputs must fail. A comparison at 0.5589 also exceeds this certificate's reach.

An optional second calculation requires NumPy. It tests all 27,232 nonempty blocks without reduction and evaluates the filters directly at midpoints. The floating-point output is diagnostic only.

```sh
python3 -B crosscheck.py
```

The checks cover the finite inequalities. The analytic deductions and the cited inputs require separate review. The manuscript and supporting programs were created with AI. Review to date has been internal and AI-based. No journal submission has been made. No additional open license is granted. Cited materials remain the property of their respective rights holders.

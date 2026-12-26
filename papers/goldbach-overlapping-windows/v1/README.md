# Two overlapping windows for Goldbach numbers under RH

**v1 · 27 December 2026 · Conditional research draft · Unrefereed**

[Paper (PDF)](paper.pdf) · [Source](Goldbach.tex) · [Reproduction archive](reproduction.zip) · [中文说明](README.zh.md)

The proposed result assumes the Riemann hypothesis for the Riemann zeta function. For every sufficiently large real $x$, a positive proportion of the even integers in $(x,x+0.738(\log x)^2]$ each have at least a fixed positive multiple of $x/(\log x)^2$ ordered representations as sums of two primes, both larger than $10^{-5}x$.

The argument allows individual exceptions. It does not settle the binary Goldbach conjecture. Neither the threshold for $x$ nor the proportion is explicit. No claim of priority is made.

## How to check this edition

Appendix A gives the simpler coefficient 0.968 without numerical integration. Sections 2–5 give the analytic inputs. Sections 6–7 reduce the stronger constant to a finite integral and bound it by integer arithmetic. Section 8 passes from pairs to distinct sums.

Run from this directory or the extracted archive with Python 3.9 or newer.

```sh
python3 -B verify.py --controls
```

[Verifier](verify.py) · [Expected output](checked.txt) · [Digests](SHA256SUMS) · [Manifest](release-manifest.json)

The computation checks the finite certificate only. It cannot verify the analytic deductions, the cited results or the Riemann hypothesis. The archive contains the original files with their own internal digest list. The PDF is named Goldbach.pdf inside the archive.

This manuscript and its computation were developed with AI assistance. Review to date has been internal and AI-based. No journal submission or external peer review is claimed. References remain the property of their respective rights holders. No additional open license is granted.

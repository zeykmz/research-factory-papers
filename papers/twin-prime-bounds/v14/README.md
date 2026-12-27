# A seven-factor sieve estimate for twin primes

[Preprint](paper.pdf) · [Reproduction archive](reproduction.zip) · [Results](main.md) · [Extended ledger](account.txt) · [Manifest](release-manifest.json)

Let π₂(X) count primes p ≤ X with p+2 prime, and divide by 2C₂X/log² X. This unrefereed calculation gives two upper bounds on the limiting upper ratio.

| Proof | Upper coefficient | Inputs |
|---|---:|---|
| [Stand-alone](compact/README.md) | **3.162177757381564458** | The current proof and computations in compact/ |
| [Extended](extension.md) | **3.156296420543426384** | The new estimates and the earlier work through [v13](../v13/) |

The stand-alone result improves the [v2](../v2/) value of 3.164762200427594469 by 0.002584443046030011. It needs none of the earlier placement tables, regional substitutions or product stopping credits. The extended result improves the v13 value by 0.000048220224014306. Both proofs rely on the [signed distribution argument](compact/signed.md) and [localization](compact/sieve/note.md).

## What changed

- [Integrating one coordinate](compact/section/note.md) replaces the full third charge. A line sweep and a [separate arrangement of all crossings](compact/section/independent.md) agree on the 1,201 grouped rows at each of three resolutions. The largest run covers 105,442,620 horizontal cells. The net saving over v13 is 0.000004161175344360 after accounting for the earlier face improvement.
- [Successive estimates](compact/continuation.md) use the full inherited levels at all four depths, including where a coarser lower sum paid nothing. [Cell means](compact/means.md) and [the reciprocal product](compact/grids/ordered.md) improve the integration. The complete lower sums are used only in the stand-alone proof.
- [Accounting for intersections](extension.md) leaves intact the previous withdrawals on 3,490 selected cubes. Only increases of the cell floors on disjoint cells enter the extended proof. The new density contribution decreases its coefficient by 0.000044059048669946. Both programs agree on the 2,647 nonzero rows at the production resolutions.
- [Adversarial checks](compact/checks/checks.md) include a tuple where the fifth improvement is zero although restarting at the third level would give an apparent saving. In addition, both traversals agree on 1,541 coarse rows. The finite checks include 71,448 positive local estimates, 10,560 complete frequency identities and 4,914,240 sieve inequality checks.

## Verification

Extract the archive into a fresh directory. From its root use Python 3.11 or newer with assertions enabled. The basic replay uses only the standard library.

~~~sh
python3 -B verify.py --prior
python3 -B faults.py
~~~

The first command reconstructs the results, checks the earlier ledgers and copies the compact calculation alone to a temporary directory to test its independence. The second challenges the arithmetic and ledger checks with fifteen alterations, including charging intersecting cells, forgetting the earlier face improvement and rounding a deduction up. File hashes are bypassed in these fault tests.

For the following checks use a 64-bit Linux system with GCC supporting C++17, signed 128-bit arithmetic, OpenMP and the undefined behavior sanitizer.

~~~sh
OMP_NUM_THREADS=4 python3 -B verify.py --checks --prior
OMP_NUM_THREADS=4 python3 -B verify.py --full --prior
~~~

The checks mode adds the algebra, sieve, primitive, mask and small-grid checks. The full mode also regenerates both complete integrations of the third term and both production traversals with exclusions. To rebuild the older principal and mass calculations, add --base and install the GMP development headers and python-flint 0.9.0. For a separate run without any earlier versions follow [these instructions](compact/README.md). The nested prior directories preserve the other computational sources. Rebuild the PDF with Pandoc, Typst 0.15.2 and PyMuPDF by running build_paper.py.

## Scope and sources

The main external input is [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20). That preprint gives 3.20254 on [page 32](https://arxiv.org/pdf/2505.00653v2#page=32). A [working manuscript by Mingus](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) reports 3.176883 in the same normalization. The authors of those works have not been asked to endorse these calculations. The independent implementations here are internal checks and share the analytic assumptions. The comparisons do not certify worldwide priority. Neither upper estimate proves that infinitely many twin primes exist.

# Upper bounds for twin primes and two related sieve problems

**Version 1 · 27 December 2026 · Unrefereed research preprint**

[Read the paper](paper.pdf) · [Source and verification archive](reproduction.zip) · [Checksums](SHA256SUMS)

Let $\pi_2(x)$ count primes $p\le x$ for which $p+2$ is prime. Write $C_2=\prod_{p>2}(1-(p-1)^{-2})$. Our main claim is

$$
\limsup_{x\to\infty}\frac{\pi_2(x)\log^2 x}{2C_2x} < 3.174339 .
$$

The proof uses a seven-unit majorant, two additional Buchstab expansions, and a choice among proper subproducts on each simplex section. Its integer calculation gives **3.174338094656696315**. The mathematical step requiring the most scrutiny is the use of distribution estimates for divisors with prescribed prime factors. The [distribution supplement](count/supplement.md) gives this argument separately.

### Comparisons

| Calculation | Upper endpoint | Dependencies |
|---|---:|---|
| [Mingus's published working calculation](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) | 3.176883 | The upstream ledger replay gave 3.176882036027 |
| [Starting weight](count/note.md) | 3.195956 | Baseline only, retained to make each successive subtraction auditable |
| [Additional fourth and fifth factors](count/refinement.md) | 3.176294 | Direct estimate using the original switched coefficient |
| [All proper subproducts](sieve/TRANSFER.md) | **3.174339** | Direct distribution argument, no external price table needed |
| Alternative with single prices | 3.173118 | Adds the switched inequalities and table in [Mingus's HYBRID note](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/HYBRID.md) |
| Alternative with separate estimates | **3.173113** | Also optimizes the first-stage upper estimate and the subtracted range separately |

The final three rows are alternatives. Their savings cannot be added. For comparison with the earlier calculation at *its own* cuts, the independent cell integration in [Section IV](sieve/TRANSFER.md) gives 3.176797 using its hypotheses. The [ledger replay](sieve/external-replay.log) used the upstream verification script with its ledger option at commit c997accfe89b43bbeda6ca5826402e689acf865b. It checks combined prices and final terms with tabulated inputs. We did not rerun the upstream all-inputs option.

**Scope.** The numerical endpoints improve on the indicated public benchmarks. Absolute priority, independent external validation and formal verification of the analytic argument have not been established. An upper estimate does not prove that infinitely many twin primes exist. The estimate for the smallest gap occurring infinitely often is unchanged.

### Further results

- **Maynard's simplex functional.** A fixed [571-term trial](maynard/weights.json) gives $\liminf (M_k-\log k)>-0.260853545$. The [two interval verifiers](maynard/appendix.md) enclose a quotient near −0.260853544927316. This exceeds the upper end of [Ju's reported trial interval](https://github.com/fbhou/maynard-tao-sieve-lean/blob/e8dd275e728e3f096512a7ed9c02669570487aa0/paper5/paper5_exact_constant_and_inverse_log_expansion_2026.tex#L839-L845) by more than 0.0000150875. The inverse-log coefficient is for this trial only. See [prior work](maynard/priority.md).
- **Brun's constant.** The [secant method](brun/upper/UPPER.md) gives $B_2<2.07579174$ under the analytic and empirical inputs of [Coleman's calculation](https://github.com/c1theo/c81a-brun-hypoexponential-certificate/tree/849bce87d3eac351392b238819c89771438fdeb1), compared to 2.075814702560. With Mingus's stronger finite complement the bound is $2.07576185$.
- **Finite data.** The [prefix refinement](brun/prefix/PROOF.md) and [ten additional blocks](brun/scan/SCAN.md) yield $B_2>1.84180170533986017365$ under the stated prefix inputs. With an extra empirical prime-quintuple table the endpoint becomes 1.84180181230750812558. The new scan itself counts precisely 37,037,150 pairs of the form $30m\pm1$ in the given blocks. Two separate implementations agree on all ten counts. We used the published aggregate prefix data and did not enumerate the entire preceding interval.

### Reproduce

Run from the directory containing this README. Python 3.10 or later is recommended. Keep assertions enabled. The default check uses the standard library and the stored data. Each flag below adds new computations. The longest jobs can take many minutes on a shared host.

~~~sh
python3 -B replay.py
python3 -m pip install python-flint==0.9.0
python3 -B replay.py --integrals
python3 -B replay.py --direct
python3 -B replay.py --grid
python3 -B replay.py --upper
python3 -B replay.py --scan
~~~

- The default run checks source hashes, cell geometry, final rational arithmetic, prefix computations, small test blocks, agreement of both production logs and the new secant majorant.
- The integrals option runs the two rigorous interval calculations and one diagnostic comparison for the Maynard witness. It also checks the pole integral by adaptive integration and the switched mass by exact polynomial convolution. The optional discovery run is `python3 -B maynard/search.py`. Only the fixed-vector checks enter the Maynard proof.
- The direct option enumerates the two proper-subproduct grids in plain Python without reading any external price rows. The grid option rebuilds the C++ integral and section programs and checks their outputs, including the separate table-dependent comparisons. The upper option reruns Coleman's two verifiers with both sets of inputs. The scan option reruns both prime enumerations. Use a 64-bit Linux system with GCC, G++, OpenMP and support for signed 128-bit integers.
- To typeset the paper from source, use `python3 build_paper.py` with Pandoc, the typst Python package 0.15.2 and PyMuPDF. The PDF includes a navigation outline. The source archive excludes the generated PDF.

### Provenance

AI-assisted research and computation, published for examination. No journal submission or endorsement by cited authors is implied. The two upstream verifier scripts and their certificate retain [Theo Coleman's MIT notice](brun/upper/LICENSE). Transcribed numerical data are identified in their respective notes. No additional license is granted here.

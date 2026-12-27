# Adaptive sieve assignments in an upper bound for twin primes

[Preprint](paper.pdf) · [Reproduction archive](reproduction.zip) · [Main argument](main.md) · [Integer ledger](account.txt) · [Release manifest](release-manifest.json)

For the asymptotic count normalized by the Hardy–Littlewood prediction \(2C_2 X/\log^2 X\), the extended argument gives **3.156024453624991470** as an upper coefficient. The shorter argument gives **3.159348665813577339**. These estimates do not imply infinitely many twin primes. This research preprint has undergone internal replication only. External acceptance and worldwide priority remain open.

## Main changes

* The [localization argument](adaptive/adaptive.md) permits the group of labelled factors to vary across separated sieve-tail boxes. A [finite example](adaptive/certificate.txt) excludes all 14 fixed choices. The [continuous cover](window/coverage.md) and [independent check](windowcheck/review.md) explain the five-level rule in the shorter calculation. A [test for a missing adjacent bin](join/note.md) shows why both intervals in the sum must be covered.
* The [extended calculation](join/proof.md) uses four of those levels for its regional estimate. It compares whole alternatives after continuing the sieve. Its [first comparison](mixedcheck/note.md) and [complete calculation](fused/README.md) share earlier distribution inputs. The 710 groups have matching counts and credits. The three computations are explained below.
* On the prime side [pairing reflected points](paired/paired.md) improves the density floor. The [nonlinear argument](paired/argument.md) splits the available integral without reusing it. A [real cell on the 4800 grid](gridreview/note.md) rules out a pointwise strengthening. See also [arithmetic checks](adversary/note.md) and the [earlier simplex argument](paired/simplex.md).
* The external analytic input is [Pascadi, Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20). We check [the limiting model](adaptive/audit.md), [saturation and the order of inequalities in (4.17)](adaptive/saturation.md), and [the difference restriction after (4.18)](adaptive/dependency.md). These checks leave the rest of the quoted theorem as an external dependency.
* See the [manuscript comparisons](comparison.md) and [conditional results in other sources](sources.md). The standalone [fifth-step supplement](https://github.com/zeykmz/research-factory-papers/tree/04dd7b97f13dc684896b7ad4811c9db80f7c7b87/papers/twin-prime-bounds/direct-five) has its own baseline.

## Erratum to version 17

The witness in part III of version 17 and its small assertion script use 1607 at index 280, which belongs to index 281. The correct deficit is 3537. [The corrected test](erratum.py) reads the production weights, reruns that script with the two constants corrected in memory and preserves the original historical files. The comparisons of endpoints and all production totals are unchanged. [The trace](fused/thorough.log) includes a second witness on which crediting a mean as a pointwise bound would change the answer.

## Reproduction

Extract the archive in an empty directory, or use the version directories side by side from a complete checkout. Use Linux on a little-endian 64-bit machine, Python 3.11 or newer with assertions enabled, Bash, GCC with C++17, OpenMP and signed 128-bit integers. The expanded checks use python-flint 0.9.0 and the dependencies of the included earlier checks. Run from this version's directory.

~~~sh
python3 -B verify.py
python3 -B verify.py --checks --prior
python3 -B reprice.py
python3 -B verify.py --full
~~~

The first command checks the source manifest, ledgers, finite witness, guard, correction and 16 mutations. It compiles a small guard program. The second adds independent geometry, all 9369 recorded terminal-rate checks, smaller-grid tests, selected sanitizer checks and the preceding verification chain. The third rebuilds the price calculations and the 4000-resolution slot table. Use the part option for a single calculation. The last command includes repricing and regenerates both full grid traversals. Allow several hours of CPU time. Separate instructions are in [paired](paired/README.md) and [direct](direct/README.md). Recomputing earlier raw grids requires the corresponding earlier scripts. A successful ledger run alone does not regenerate all the cells.

The [first traversal](join/complete.cpp) uses the mixed calculation and an added terminal comparison. [The alternate traversal](join/cross.py) uses the other mixed implementation and the v17 reference. It compares columns 1 through 8 of [the grouped ledger](join/join.txt). The [third traversal](fused/fused.cpp) uses some of the same component routines with a new enumeration and jointly checks all 11 columns. Columns give the product length, section parameter, least index, count, original and repriced regional credits, earlier terminal increment, joint credit, floor carry, further gain from comparison and a diagnostic count. Only the joint credit remains in the final product calculation. Earlier columns are controls.

The archive includes its own checksums and the preceding reproduction archive expanded under the prior directory. The PDF and manifest are distributed beside the archive. To rebuild the PDF install Pandoc with Typst output, typst 0.15.2 and PyMuPDF, then run build_paper.py. All data and programs are research materials. See the source acknowledgements in the linked notes and earlier versions.

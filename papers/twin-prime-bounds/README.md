# Verification of the twin-prime bounds

## Version 18 · 27 December 2026

[Research preprint and code](v18/) · [PDF](v18/paper.pdf) · [Source and verification archive](v18/reproduction.zip) · [Argument](v18/main.md)

The extended upper estimate is **3.156024453624991470**. A shorter route gives **3.159348665813577339**. We allow [the label subset to depend on separated sieve-tail boxes](v18/adaptive/adaptive.md), compare [complete product estimates](v18/join/proof.md) on each section and use [reflected pairs](v18/paired/argument.md) in the density calculation. [Reproduction and scope](v18/README.md) describes the common analytic assumptions. Neither infinitude nor worldwide priority is established.

**Erratum for version 17.** In the witness of [the continuation note](v17/prices/robust.md), index 280 has weight 3537. The value 1607 belongs to index 281. The [corrected example](v18/erratum.log) preserves the endpoint comparisons. The production computations read the original table and require no change.

## Version 17 · 27 December 2026

[Research preprint and code](v17/) · [PDF](v17/paper.pdf) · [Source and verification archive](v17/reproduction.zip) · [Argument](v17/main.md)

The [continuation of the competing product estimates](v17/prices/robust.md) yields **3.156040591679242234**, a decrease of 0.000002337360880591 from v16. A [separate proof through four prescribed factors](v17/four/proof.md) yields **3.176764108751099120**. Its inputs can be extracted independently of all later grids. Two traversals agree on 755 rows. The [review of the analytic assumptions](v17/analytic/review.md) includes counterexamples to dropping separation or a distribution assumption.

See [verification and scope](v17/README.md) and [comparisons](v17/comparison.md). These are unrefereed upper bounds. They do not establish infinitude or worldwide priority.

### Stand-alone verification supplement

[Direct fifth-term proof](direct-five/proof.md) · [Programs and data](direct-five/) · [Download the complete verification package](direct-five/reproduction.zip)

A calculation from one weight file gives **3.176734156792086133**. Holding the fourth level fixed removes the need for a fourth grid. The fifth term uses only an elementary logarithm. Two separate implementations agree on all 571 production rows. The proof gives a weaker bound than the main v17 result and shares its external analytic inputs. The two deductions must not be combined.

## Version 16 · 27 December 2026

[Research preprint and code](v16/) · [PDF](v16/paper.pdf) · [Source and verification archive](v16/reproduction.zip) · [Argument](v16/main.md)

The upper coefficient is **3.156042929040122825**, a decrease of 0.000039598281903129 from v15. An [additional subtraction on shifted products](v16/end/note.md) and a [new placement at the eighth step](v16/eight/proof.md) enter this calculation. An alternative [shorter argument](v16/brief_cross/note.md) gives **3.159624045825177364**. Its larger deduction from a different starting price cannot be added to the extended result.

See the [checks of earlier substitutions](v16/legacy/review.md), [reproduction instructions](v16/README.md) and [comparisons](v16/comparison.md). These upper estimates are unrefereed. They do not imply infinitude or establish worldwide priority.

## Version 15 · 27 December 2026

[Research preprint and code](v15/) · [PDF](v15/paper.pdf) · [Source and verification archive](v15/reproduction.zip) · [Argument](v15/main.md)

The upper coefficient for the count of twin primes is **3.156082527322025954**, a decrease of 0.000213893221400430 from v14. A [shorter calculation](v15/reduced.txt) using only the compact proof of v14 and two of the three new estimates gives **3.162087611538584931**. The two traversals match on 2,647 [ordinary rows](v15/grids/note.md), 786 [short rows](v15/grids/short.md) and 15,466 [rows in a second region](v15/side/proof.md). An [integer replay](v15/exact/note.md) gives a counterexample to omitting the parent-level allowance.

The [verification supplement](audit-v15/) explains how to apply the unit-weight theorem to product deficits greater than one. It checks all 75,356 positive profile coefficients. Both endpoints are unchanged.

See [verification and scope](v15/README.md) and [comparison](v15/comparison.md). These are unrefereed estimates. They do not establish worldwide priority or the infinitude of twin primes.

## Version 14 · 27 December 2026

[Research preprint and code](v14/) · [PDF](v14/paper.pdf) · [Source and verification archive](v14/reproduction.zip) · [Argument](v14/main.md)

The [stand-alone calculation](v14/compact/) gives **3.162177757381564458** with no need for the preceding numerical files. The [extended calculation](v14/extension.md) gives **3.156296420543426384**, a decrease of 0.000048220224014306 from v13. Two integrations of the [third coordinate](v14/compact/section/note.md) agree on all 1,201 blocks at each of three resolutions. The [four subsequent deductions](v14/compact/continuation.md) have been recomputed by two programs on 2,647 production rows.

See [scope and reproduction](v14/README.md). The estimates are unrefereed. The comparison does not establish worldwide priority or the infinitude of twin primes.

## Version 13 · 27 December 2026

[Research preprint and code](v13/) · [PDF](v13/paper.pdf) · [Source and verification archive](v13/reproduction.zip) · [Argument](v13/main.md)

The upper coefficient for the count of twin primes is **3.156344640767440690**, a decrease of 0.000134990422913696 from v12. Two traversals recover [247 rows of disjoint contributions](v13/cross/note.md) in previously excluded blocks. An [affine integral](v13/switch/note.md) sharpens the first stopping estimate. Two independent summations of [reciprocal moments](v13/mass/note.md) agree on 22 exact rational terms. A [centroid calculation](v13/mass/fine.md) checks the resulting enclosure of one auxiliary mass.

See [scope and reproduction](v13/README.md). This is an unrefereed upper estimate. It does not establish worldwide priority or the infinitude of twin primes.

## Version 12 · 27 December 2026

[Research preprint and code](v12/) · [PDF](v12/paper.pdf) · [Source and verification archive](v12/reproduction.zip) · [Argument](v12/main.md)

The upper coefficient for the count of twin primes is **3.156479631190354386**, a decrease of 0.000981107466638072 from v11. [Ordered integration](v12/density/note.md) uses six values to bound a term on a multidimensional cell. [Stopping at an earlier factor](v12/switch/note.md) replaces every later charge on the same region. Two programs agree on all 2,642 nonzero grid rows and two calculations agree on the charges summed over 8,650,910 product sections.

A [shorter argument](v12/short/principal.md) with two [pointwise deductions](v12/short/point.md) gives **3.175738523821185646** without any earlier numerical tables. The arguments share the [distribution input](v12/source/signed.md) and [localization theorem](v12/sieve/note.md). See [scope and reproduction](v12/README.md). This preprint is unrefereed. Neither estimate proves infinitude or establishes worldwide priority.

## Version 11 · 27 December 2026

[Research preprint and code](v11/) · [PDF](v11/paper.pdf) · [Source and verification archive](v11/reproduction.zip) · [Argument](v11/main.md)

The directed upper endpoint is **3.157460738656992458**, a decrease of 0.000006568155162358 from v10. A [rational dual certificate](v11/dual.md) bounds what all nonnegative triple weights can achieve with twenty fixed intervals and the specified earlier density rule. The [product constraint](v11/mass/ratio.md) gives a larger deduction than that ceiling. A [second arithmetic check](v11/audit/note.md) verifies all 1,540 constraints and all 3,918,989 positive-volume product profiles.

See the [scope and reproduction steps](v11/README.md). This is an unrefereed counting upper estimate. Infinitude and worldwide priority remain unestablished.

## Version 10 · 27 December 2026

[Research preprint and code](v10/) · [PDF](v10/paper.pdf) · [Source and verification archive](v10/reproduction.zip) · [Argument](v10/main.md)

The directed upper endpoint is **3.157467306812154816**, a decrease of 0.000010389754885433 from v9. [Exact volume integration](v10/face/face.md) gives a saving in 5,927,178 cells. A [second integration](v10/face/audit.md) checks each recovery against the original price. Two shorter arguments give [3.198723542785995875](v10/brief/note.md) and [3.176432354971420521](v10/short/note.md) with fewer numerical inputs.

See the [scope and reproduction steps](v10/README.md). The result is an unrefereed counting upper estimate. It establishes neither infinitude nor worldwide priority.

## Version 9 · 27 December 2026

[Research preprint and code](v9/) · [PDF](v9/paper.pdf) · [Source and verification archive](v9/reproduction.zip) · [Final arithmetic](v9/main.md)

The directed upper endpoint is **3.157477696567040249**, a decrease of 0.000234218149201967 from v8. A [weight on triples](v9/triple_proof.md) requires a payment on 232 positive-volume sections. Two enumerations and two volume formulas agree on this cost. The calculation also [truncates the previous tables](v9/slab/note.md), [selects the fourth estimate by block](v9/fourth/note.md) and [recomputes competing credits](v9/bonus/note.md).

See the [scope and reproduction steps](v9/README.md). This unrefereed upper estimate does not establish infinitude or worldwide priority.

## Version 8 · 27 December 2026

[Research preprint and code](v8/) · [PDF](v8/paper.pdf) · [Source and verification archive](v8/reproduction.zip) · [Final arithmetic](v8/main.md)

The directed upper endpoint is **3.157711914716242216**, a decrease of 0.000878800893834965 from v7. Moving the sifting threshold to 0.120 requires a [signed correction](v8/analytic/delay.md). Two integrations agree to an interval of width 10⁻²⁴. The [fourth factor](v8/fourth/note.md) gives a further deduction after a positive replacement of an inactive lower bound. Two independent traversals reproduce the [switched credits](v8/switch/credit.md) from the same underlying tables.

See the [scope and reproduction steps](v8/README.md). This unrefereed upper estimate does not establish infinitude or worldwide priority.

## Version 7 · 27 December 2026

[Research preprint and code](v7/) · [PDF](v7/paper.pdf) · [Source and verification archive](v7/reproduction.zip) · [Final arithmetic](v7/main.md)

The directed upper endpoint is **3.158590715610077181**, a decrease of 0.002863559711317024 from v6. The [new weight](v7/grid/integration.md) has 31 positive heights. A [new placement](v7/first/note.md) uses the first remaining prime in the sieve divisor. Two algorithms obtain exactly the same rational [mass of the deficit](v7/switch/mass.md). Separate ledgers verify the [component totals](v7/account.txt).

See the [scope and reproduction steps](v7/README.md). The preprint is unrefereed. This upper estimate provides no positive lower bound on the count. Worldwide priority remains unconfirmed.

## Version 6 · 27 December 2026

[Research preprint and code](v6/) · [PDF](v6/paper.pdf) · [Source and verification archive](v6/reproduction.zip) · [Final arithmetic](v6/main.md)

The directed upper endpoint is **3.161454275321394205**, a decrease of 0.000106290575216994 from v5. The [packing argument](v6/packing/note.md) postpones the choice of a filled group. A [criterion using 36 pairs of gaps](v6/criterion/criterion.md) is exact for that rule. A [stronger sufficient condition](v6/large/extension.md) uses the order of the tail factors.

See the [accounting for displaced estimates](v6/third/integration.md) and [reproduction instructions](v6/README.md). This work is unrefereed. The upper estimate cannot imply infinitely many twin primes. Worldwide priority remains unconfirmed.

## Version 5 · 27 December 2026

[Research preprint and code](v5/) · [PDF](v5/paper.pdf) · [Source and verification archive](v5/reproduction.zip) · [Final arithmetic](v5/main.md)

The directed upper endpoint is **3.161560565896611199**, a decrease of 0.000691035754138183 from v4. The [placement proposition](v5/third/lemma.md) gives a sharp criterion in a restricted model for three prescribed primes. We account for the displaced estimates, improve six later lower sums and verify the sieve tables independently.

The [switched argument](v5/analysis/switch.md) supplies the missing localization of boundary strips in the prime factors of the product. See the [distribution argument](v5/analysis/primes.md) and [reproduction instructions](v5/README.md). The work is unrefereed. The one-sided estimate cannot establish infinitude. Worldwide priority is unconfirmed.

## Version 4 · 27 December 2026

[Research preprint and code](v4/) · [PDF](v4/paper.pdf) · [Source and verification archive](v4/reproduction.zip) · [Final arithmetic](v4/main.md)

The new directed endpoint is **3.162251601650749382**, a decrease of 0.000170321757344553 from v3. We compare the direct third estimate with the expansion it would displace, extend the principal expansion through the eleventh step and average the switched estimates over sections.

The [certificate](v4/trade/selected.txt) selects 1,897 cubes. Run [the independent integer check](v4/trade/certificate.py) to recompute the value of that decision without solving a flow problem. See [reproduction instructions](v4/README.md). This is an unrefereed upper bound. Infinitude and worldwide priority remain unestablished.

## Version 3 · 27 December 2026

[Research preprint and code](v3/) · [PDF](v3/paper.pdf) · [Source and verification archive](v3/reproduction.zip) · [Final arithmetic](v3/main.md)

The directed endpoint is **3.162421923408093935** in the same normalization, a decrease of 0.002340277019500534 from v2. The [placement lemma](v3/placement/placement.md) gives a new positive contribution on a region where the old third term vanished. The calculation includes cell averages, smaller last factors and expansions through the ninth step.

The finite placement check covered 558,024 scale assignments. Separate small-grid implementations test the integral calculations. See [reproduction instructions](v3/README.md) and the [review of the earlier reduction](v3/placement/review.md). The checks are internal. The analytic argument remains unrefereed. This upper bound does not establish infinitude or worldwide priority.

## Version 2 · 27 December 2026

[Research preprint and code](v2/) · [PDF](v2/paper.pdf) · [Source and verification archive](v2/reproduction.zip) · [Final arithmetic](v2/main.md)

The new directed enclosure is **3.164762200427594469** in units of the Hardy–Littlewood main term. This lowers the direct v1 endpoint by 0.009575894229101846. The calculation uses new outer bins, two more Buchstab terms and an internal bound for switched products.

The two section programs agree on 7,786,532 contributing sorted cells and both aggregate credits at each factor count. A separate polynomial interpolation reproduces the exact switched mass. The independent coarse implementation matches the four gain numerators at grid 200. A decimal diagnostic checked 2,000 quadrature cells. These are internal checks. The paper still requires mathematical review and makes no claim to worldwide priority or to a proof of infinitely many twin primes.

Run `python3 -B verify.py` in v2 to check the hashes and recompute the final bound from the stored data. Add `--checks` for the small independent replays or `--full` for the production grids. See the [prerequisites](v2/README.md).

## Version 1 · Original verification record

[Research preprint and code](v1/) · [Pinned PDF](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/paper.pdf) · [Verification package](https://github.com/zeykmz/research-factory-papers/blob/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1/reproduction.zip)

**27 December 2026.** This note records local checks of the [v1 source tree](https://github.com/zeykmz/research-factory-papers/tree/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1). Independent implementations here are programs written and run within the same research project. This is a computational record, with no external referee or formal proof implied.

## Independent integer replay

From the v1 directory run `python3 -B sieve/check_direct.py 1000`. This calculation reads no switched-price table. The Python code generates the cells, computes the section-volume numerators by binomial inclusion-exclusion and forms all proper subproducts via combinations. Its final comparisons use columns 1–4 of [the C++ output](v1/sieve/box1000.txt). The four fields after the status message are the factor count, grid size, number of positive-deficit cells and the lower numerator at scale $10^{18}$.

~~~text
independent sums agree 4 1000 1213397 1748192507158125
independent sums agree 5 1000 6512971 207250261458526
~~~

All 7,726,368 active cells are represented in these sums. The two cell counts and both lower numerators agree exactly. The coarser [grid 400](v1/sieve/check400.log) also agreed. These checks compare the totals at each factor count. They do not compare every cell individually.

A separate recompile of [certify.cpp](v1/count/certify.cpp) and [refine.cpp](v1/count/refine.cpp) reproduced the stored baseline, correction, fourth and fifth bounds. To repeat those runs with GCC and OpenMP, start in v1/count.

~~~sh
g++ -O3 -fopenmp -std=c++17 certify.cpp -o certify
g++ -O3 -fopenmp -std=c++17 refine.cpp -o refine
./certify 0 400000 | diff - baseline400000.log
./certify 8000 120000 | diff - replay8000.log
cat gain4b.out gain5b.out > expected-gains.txt
./refine 3200 1600 | diff - expected-gains.txt
~~~

The direct integer bound after both Buchstab terms is 3.176293537425312966. Subtracting the two independently evaluated savings gives **3.174338094656696315**. The smaller value 3.173112103139756006 requires the additional external inequalities identified in [Section IV](v1/sieve/TRANSFER.md). Neither number is a lower bound on the frequency of twin primes.

## Other checks

Running `python3 -B maynard/search.py` from v1 with python-flint 0.9.0 regenerated the supplied vector.

~~~text
trial 571 [-0.2608535449273160295837443 +/- 1.01e-26]
PASS rebuilt all integer coefficients
~~~

This discovery run does not include a rigorous quadrature error. The relevant scalar enclosures are in [the trapezoidal verification](v1/maynard/primary.log) and [the adaptive verification](v1/maynard/direct_integral.log). They use the same arithmetic library.

The scan for twin pairs of the form $30m\pm1$ returned the same four fields for each of ten blocks in [C++](v1/brun/scan/counts.txt) and [C](v1/brun/scan/recount.txt). The sum is 37,037,150 pairs. Earlier counts required by the finite-prefix argument are explicitly external inputs.

## Release integrity

The Git objects of the 86 v1 files were checked against the local release after publication. The verification package was extracted into a fresh directory and its default replay passed. Source hashes and the external license are in [the manifest](v1/release-manifest.json).

| GitHub artifact | SHA-256 |
|---|---|
| paper.pdf | `b4d058fa83d6a14d8f31f74a4dfa0a56509755af5a5b460213c181606ac20b6d` |
| reproduction.zip | `b44ba08748ae6769bfd4ce5a2a5cae89d6b0acd2c532615861a803f174f5e5e6` |

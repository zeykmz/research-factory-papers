# Comparison in the same normalization

For a count of primes \(p\le X\) such that \(p+2\) is prime, all entries below use the denominator \(2C_2X/\log^2 X\). Equivalently,
\[
 C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right)
 =\prod_{\ell>2}\frac{1-2/\ell}{(1-1/\ell)^2}
\]
with products over primes. Using the larger member of a pair as the cutoff changes the count by at most two. A bound on small gaps between primes and a record for the size of a single pair do not measure this quantity.

| Source | Reported coefficient | Use in this paper |
|:--|--:|:--|
| [Pascadi, Corollary 1.4](https://arxiv.org/pdf/2505.00653v2#page=3) | 3.203 | Statement of the corollary on arXiv |
| [Same preprint, proof on page 32](https://arxiv.org/pdf/2505.00653v2#page=32) | 3.20254 | Printed numerical evaluation, disputed below |
| [Henriksson, v1, pp. 1 and 5](https://zenodo.org/records/24217434) | 3.18895 | Draft statement and computation |
| [Ibarra, v1, p. 23, Theorem D](https://zenodo.org/records/24545780) | 3.18703 | Strict limsup bound as stated |
| [Mingus, working manuscript](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) | 3.176883 | Proposed coefficient in an unrefereed manuscript |
| [Earlier calculation, version 16](https://github.com/zeykmz/research-factory-papers/tree/1a2ac8776e74506b30855ca70fe60ea383be50e7/papers/twin-prime-bounds/v16) | 3.156042929040122825 | Earlier result |
| [Version 17](https://github.com/zeykmz/research-factory-papers/tree/0f3c9e8a1479d0b1fab80e63c7eb14ffb0d6b8b6/papers/twin-prime-bounds/v17) | 3.156040591679242234 | Extended input |

A separate [computational note, section 15](https://github.com/jerryckim16/twin-primes/blob/0c5c60fde428eb5157a019bf79a597498efa322f/notes/twin-upper-lichtman-pilot.md) reports an enclosure \([3.2026645,3.2026765]\) for its reconstruction of the numerical formula used in Pascadi's calculation. That interval is consistent with the stated corollary but excludes the printed finer value. We have not independently established the reconstruction. None of those three numbers enters our calculation. The arithmetic input is [Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20). We use a separate signed reduction and integrate a different expression.

The comparisons identify the normalization and specific public statements. They do not establish exhaustive coverage or independent external acceptance. All new computations in this paper were checked internally. Even a correct upper estimate of this kind is compatible with finitely many twin primes.

Compared with the proposed Mingus value, the extended coefficient is smaller by \(0.020858546375008530\). A [standalone fifth-step calculation](https://github.com/zeykmz/research-factory-papers/tree/04dd7b97f13dc684896b7ad4811c9db80f7c7b87/papers/twin-prime-bounds/direct-five) previously gave 3.176734156792086133, using only one deduction beyond its initial estimate. This is an alternative check with fewer dependencies. It supplies no increment to either estimate here.

## Resolving a discrepancy in the citations

We checked the PDF previews and the version lists on Zenodo on 27 December 2026. The v1 note of Adam Henriksson, dated 14 November, states 3.18895 on page 1. Its combination on page 5 reports an upper endpoint below 3.188944642. As a check, its rounded initial value and five deductions on page 5 give the following integer calculation in units of \(10^{-12}\).
\[
 \begin{aligned}
 &3196717452116-6722453531-562382771\\
 &\quad-177635557-214526304-95812853
 =3188944641100 .
 \end{aligned}
\]
This is 900 units below 3.188944642 and 34641100 units above 3.18891. In that note the product denoted by \(C_2\) agrees with ours. The v1 paper of Kelsey Ibarra, dated 26 November, includes the factor 2 inside its \(C_2\) on page 1. Its \(\Pi_2\) is therefore exactly our denominator. The proof of Theorem D ends on page 24 with the finer bound 3.187026454.

Ibarra's comparison on pages 1–2 attributes 3.18891 to Henriksson and cites record 24217434 in reference 3. This is smaller than the statement in the cited v1 note. We use 3.18895 for that version. We have verified the source statements and normalizations, without independently validating all derivations in these external drafts. A repository search cannot establish completeness.

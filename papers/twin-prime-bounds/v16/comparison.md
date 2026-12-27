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
| [Mingus, working manuscript](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md) | 3.176883 | Proposed coefficient in an unrefereed manuscript |
| [Earlier calculation, version 15](https://github.com/zeykmz/research-factory-papers/tree/89813aee73dec510c9f098756e51cb3c2848e5cd/papers/twin-prime-bounds/v15) | 3.156082527322025954 | Previous result in this series |

A separate [computational note, section 15](https://github.com/jerryckim16/twin-primes/blob/0c5c60fde428eb5157a019bf79a597498efa322f/notes/twin-upper-lichtman-pilot.md) reports an enclosure \([3.2026645,3.2026765]\) for its reconstruction of the numerical formula used in Pascadi's calculation. That interval is consistent with the stated corollary but excludes the printed finer value. We have not independently established the reconstruction. None of those three numbers enters our calculation. The arithmetic input is [Proposition 4.4](https://arxiv.org/pdf/2505.00653v2#page=20). We use a separate signed reduction and integrate a different expression.

The comparisons identify the normalization and specific public statements. They do not establish exhaustive coverage or independent external acceptance. All new computations in this paper were checked internally. Even a correct upper estimate of this kind is compatible with finitely many twin primes.

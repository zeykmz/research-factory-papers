# A direct five-factor check of the twin-prime count

[Proof](proof.md) · [Three-program calculation](verify.py) · [Control results](check/trace.log)

This stand-alone supplement gives **3.176734156792086133** for the limsup of the twin-prime count divided by \(2C_2 X/\log^2 X\). It keeps the fourth level fixed and takes just one deduction on the fifth term. The programs require no data from any other version. The longer [v17 argument](https://github.com/zeykmz/research-factory-papers/tree/0f3c9e8a1479d0b1fab80e63c7eb14ffb0d6b8b6/papers/twin-prime-bounds/v17) gives a stronger estimate. These calculations are alternatives. Neither implies infinitely many twin primes.

## Reproduction

From the directory containing this README, the first command checks the files and recomputes the integer ledger. The second regenerates the three principal calculations directly from base/weights.txt. The final command also rebuilds the independent programs, runs the finite sieve controls and verifies individual payments on the small mesh. Use Python 3.11 or newer with assertions enabled. Regeneration requires only a 64-bit Linux system with GCC, C++17, OpenMP and signed 128-bit integers. There is no dependency on a computer algebra package or a network service.

~~~sh
python3 -B verify.py
OMP_NUM_THREADS=2 python3 -B verify.py main
OMP_NUM_THREADS=2 python3 -B verify.py full
~~~

For a shorter test use `python3 -B verify.py check`. It exercises both traversals at 200 and recalculates all seven mass totals. Reproduction logs are internal checks of arithmetic. The underlying [signed distribution estimate](signed.md) takes the explicitly cited external results as inputs.

## What to challenge

The [principal calculation](base/principal.md) uses a zero extension for the inactive lower ordinate. The fifth payment starts from the full conditional third level. A strict failure example occurs at the center of cell \((29,23,22,19,7)\) with denominator 200. In units of \(1/3200\), the full third level is 1968 and dropping its conditional choices gives 1928. Searching the full placement set gives 1992 at both four and five. Thus raising the fourth level to 1992 already uses up the change that would be claimed from a fifth start at 1968. The fifth payment from 1992 to 1992 must be zero. The [cell verifier](check/trace.py) reconstructs this example. At this point the fifth lower ordinate is active and the fourth upper ordinate is on its strictly decreasing branch.

The [comparison sources](https://github.com/zeykmz/research-factory-papers/blob/0f3c9e8a1479d0b1fab80e63c7eb14ffb0d6b8b6/papers/twin-prime-bounds/v17/comparison.md) use the same counting convention. The result here is smaller by 0.000148843207913867 than 3.176883 as stated in [the unrefereed Mingus manuscript](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md). This specific comparison establishes neither independent peer review nor worldwide priority. No additional license is granted.

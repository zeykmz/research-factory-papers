# Which twin-count estimates are conditional?

All comparisons here use the Hardy–Littlewood main term \(H(x)=2C_2x/\log^2x\), with \(C_2=\prod_{p>2}(1-(p-1)^{-2})\) over primes.

* [Mingus, A Calculator for Twin-Prime Bounds, v3, p. 103](https://hexagonmath.org/pdf/2612.06377v3#page=103), Table 2, E20, marks **both** 3.185724292952299 and 3.185136280952299 as “If”. The legend identifies the unit as \(H(x)\) and requires a further estimate. [Pages 75–77](https://hexagonmath.org/pdf/2612.06377v3#page=75) discuss the outstanding prime sums and total error. The [version page](https://hexagonmath.org/2612.06377v3) points to Lean files at commit c997accf.
* The separate [GitHub proposal at that commit](https://github.com/mingusb/twin-primes/blob/c997accfe89b43bbeda6ca5826402e689acf865b/src/sieve-count/combined/RESULT.md#L123-L144) gives 3.176883. The text states that the analytic reductions have not been formalized. An exact check of **only** the final arithmetic gives
  \[
  \frac{15430528360332+3450184851+620769693304
       -2(32613540979+11307568449+31272407291+9975512705)+500}
       {5\cdot 10^{12}}
  =3.1768820360278.
  \]
  The 500 includes the \(10^{-10}\) allowance. The Lean checks advertised for the Hexagon paper cannot be cited as verification of this separate proposal.
* [Kim, Remarks and limits](https://github.com/jerryckim16/twin-primes/blob/0c5c60fde428eb5157a019bf79a597498efa322f/papers/twin-upper-f8/main.tex#L396-L410) reports a distinct parameter choice at \(\theta=0\), \(\tau_2=1/5\). Kim qualifies the calculation by the analytic inputs. The [s103 output](https://github.com/jerryckim16/twin-primes/blob/0c5c60fde428eb5157a019bf79a597498efa322f/runs/s103/cert/assemble_retune_s103.out) prints the same interval \([3.19364791,3.19366288]\). This is separate from Kim’s reconstruction of Pascadi’s computation.

Public searches of indexed papers, Zenodo records, Hexagon, GitHub repositories and public issue threads returned no stronger outside result or independent review of this series. Search coverage is incomplete. Neither priority nor external validation follows from this check.

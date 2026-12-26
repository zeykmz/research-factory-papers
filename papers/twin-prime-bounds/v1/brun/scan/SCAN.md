# Ten additional blocks beyond the finite prefix

Let \(A=10^{19}+6\cdot10^{13}\), \(M=\lfloor A/30\rfloor+1\), and \(N=2^{29}\). For \(0\le b<10\), count twin pairs \(30m-1,30m+1\) in
\[
 M+bN\le m<M+(b+1)N .
\]
The smallest lower member is 10000060000000000019 and the greatest tested upper member is 10000060161061273591. Only this residue class of twin pairs was counted. It is disjoint from the prefix.

The C++ implementation builds the odd sieving primes by a segmented sieve. The two roots for each prime \(q\ge7\) are obtained by solving \(30m=\pm1\bmod q\). A bit is marked if either member is divisible by \(q\). Independently, the C implementation generates its own primes, locates ordinary multiples of \(q\) in residue classes 29 and 1 modulo 30, and advances by \(30q\). Both use the inclusive cutoff 3163000000, whose square exceeds the largest number tested. The candidates are automatically coprime to 30 and exceed the cutoff. Consequently surviving pairs are exactly prime pairs, subject to correct execution of the integer operations.

The two programs agree on every row of the following table. The C++ test build at a lower height is also compared with a full integer sieve.

| Block | Count | Block | Count |
|---:|---:|---:|---:|
| 0 | 3705588 | 5 | 3703749 |
| 1 | 3702234 | 6 | 3705957 |
| 2 | 3702880 | 7 | 3703354 |
| 3 | 3701758 | 8 | 3704957 |
| 4 | 3702582 | 9 | 3704091 |

For \(h_b=30(M+(b+1)N-1)+1\), the 37037150 pairs contribute at least \(\sum_b2n_b/h_b>0.0000000000074073854900661\). Thus under the assumptions of the finite-prefix calculation we have \(B_2>1.84180170533986017365\).

## Optional use of prime quintuples

The [second listed pattern of five primes](https://pzktupel.de/counting/PI_05.php) has offsets \(0,4,6,10,12\). We take the reported cumulative counts 716291796622 and 1230287891791 at \(10^{19}\) and \(2^{64}\) as an additional empirical input. Above 5 its start must be 7 modulo 30. The program checks that no such valid pattern crosses either cut by testing all possible starts within 12 of the boundary. The twin starts are 11 and 17 modulo 30. They identify the source quintuple and never overlap the new \(30m-1\) starts. No data for prime sextuples are used.

The two cumulative counts differ by 513996095169. Of the twice-as-many distinct pairs, at most 41389777370 can overlap the pairs actually credited in the extension from \(10^{19}\) to \(A\). Even if the extension counts are merely lower bounds we may choose sets of exactly the claimed sizes. Each remaining pair contributes at least \(2/2^{64}\), giving \(B_2>1.84180181230750812558\) with these extra inputs.

## Replication

Run these commands inside the scan directory on a 64-bit Linux system. Full runs may take many minutes. The released files counts.txt and recount.txt are the two recorded outputs in block order.

~~~sh
g++ -std=c++17 -O3 -fopenmp twin30.cpp -o primary
cc -std=c11 -O3 check.c -o secondary
OMP_NUM_THREADS=3 ./primary 0 10 | sort -n > primary.txt
./secondary 0 10 > secondary.txt
cmp primary.txt counts.txt
cmp secondary.txt recount.txt
cmp counts.txt recount.txt
g++ -std=c++17 -O3 -fopenmp -DTWIN30_TEST twin30.cpp -o small
./small 0 2 | sort -n > smoke.txt
python3 smoke.py smoke.txt
python3 combine.py
~~~

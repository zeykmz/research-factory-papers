# Truncating the third-coordinate grids at the actual cutoff

Put \(a=.120\). In the expansion of \(R\), every prescribed triple \(t>u>v\) at the third step has \(v<a\). Its coefficient is \(-G(t,u)\) and the accompanying cofactor is sifted to \(v\). The v7 numerical grids extended to \(v<.125\). The argument in v8 Part III allowed the entire extra range to be kept at a nonnegative net cost. We now delete that numerical range, together with every deduction there. This reduces the upper estimate by **0.000008131487019588**.

The new negative triple sum is a separate term, with all three factors at least \(a\), a coefficient depending on the three bins, and cofactor cutoff \(a\). No estimate for that sum enters the truncation. An integer may have several triples, as accounted for in the exterior charge. The signed delay correction to the baseline in v8 is unchanged.

## Terms to remove

Use the strip \(a\le v<.125\). A nonzero original third correction or positive descendant deduction requires
\[
 t+u+3v<5/8 .
\]
Indeed the reference lower ordinate vanishes at or beyond that threshold, and all available levels are at most \(5/8\). Thus \(u\ge v\ge.120\) gives \(t<.145\). This immediately excludes the short tails and higher depths with \(t\ge.2\). The three inactive gains, first remaining factor and additional fourth factor on the inactive region all require \(t\ge.170\). In the selected active cubes the greatest third lower index at denominator 800 is 83, strictly below the strip starting at index 96. Hence no selected direct credit needs adjustment. All ordinary moment cells use a mesh containing the plane \(v=.120\). No cell in the strip can meet a selected cube, even on its boundary. The old withdrawals can therefore be retained exactly.

Three types of data remain.

* Remove the part of the initial upper charge \(C\) on this strip, on the v7 grid of denominator 8000 with the original two refinements.
* Withdraw the ordinary moment deductions on the same strip at depths four through seven, at denominators 4800, 2000, 1000 and 800 respectively.
* Withdraw the unselected additional fifth terms on this strip from the v6 table of denominator 3200, grouped in cubes of side \(1/800\).

All five grids and both cube sizes are aligned with the strip boundaries. Each affected cell is consequently either deleted or unchanged. In particular, a choice between two formulas for a moment remains intact on each retained cell. The positive-pair condition \(t+4u<1\) holds throughout the contributing strip. The altered v9 single weights from .250 onward do not change any pair weight here or elsewhere in the inherited principal correction on \(t<.250\).

## Exact change of the bound

Use units of \(10^{-18}\). Write \(i=\lfloor200t\rfloor\) and \(j=\lfloor200u\rfloor\). For \(C\) and the four ordinary deductions, multiply the relevant v7 integer cells by \(7G(t,u)\) before summing. For a v6 cube multiply by \(7G(t,u)/g_0\), with \(g_0=7-1_{i\ge25}-1_{j\ge25}\) since \(24\le j\le i<29\). The 39 fifth-term rows agree after aggregation with the five pair entries of the v6 coarser table on the same strip.

| Removed sum | Pair blocks | Weighted amount before final rounding |
|:---|---:|---:|
| \(C_s\) | 9 | \(879221627235951993/100000\) |
| \(M_{4,s}\) | 7 | \(695139297355391/2500\) |
| \(M_{5,s}\) | 7 | \(643345871155869/2000\) |
| \(M_{6,s}\) | 6 | \(5085787080081491/100000\) |
| \(M_{7,s}\) | 3 | \(978137857374181/100000\) |
| Additional fifth \(A_s\) | 5 | \(216809325830741/600000\) |

Let \(U\) denote the inherited upper ledger after cell rounding but before rounding the combined entries. Let \(U^\uparrow\) denote the ledger after those final roundings. The initial charge is rounded up, ordinary deductions are rounded down, and the full net active deduction including the additional fifth terms and withdrawals is rounded down. Hence \(U^\uparrow\ge U\). The truncated cell ledger before final roundings equals \(U-X_s\), where
\[
 X_s=C_s-\sum_{r=4}^7 M_{r,s}-A_s
    =975778442350618529/120000 .
\]
It is bounded above by \(U^\uparrow-\lfloor X_s\rfloor\), so the additional deduction is \(8131487019588\) units. In particular we have not subtracted a rounded-up charge from the old bound. No rounded value of a removed deduction is used at this step.

## Reproduction

The two small ledgers check the same change with rational arithmetic and a common integer denominator. The first checks the original combined v8 roundings on all five inherited grids, then uses the aggregated v6 rows. The second uses the individual cubes and the older weight formula. From this directory run

~~~sh
python3 -B check.py
python3 -B cross.py
python3 -B verify.py --full
~~~

The last command requires a C++17 compiler named g++. It rebuilds both v7 programs in a temporary directory with only the lower summation index of the third coordinate changed to \(3N/25\). The original upper index is \(N/8-1\). The second traversal in replay.cpp sweeps from the third factor to the first and rebuilds the masks by explicit subset enumeration. It shares the v7 cell, parent and terminal formulas. The two traversals reproduce all five files including the pair indices and integer numerators. Omitting the full option runs only the original traversal and the two ledgers.

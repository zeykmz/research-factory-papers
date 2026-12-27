# Fusing the section maximum with the terminal improvement

The standalone translation unit fused.cpp embeds the regional subroutines from v8/switch/average.cpp, v13/switch/secondary.hpp and integral.hpp, and v18/mixedcheck/mixed.cpp. Its terminal tables and rate formulas come from v17/prices/reference.cpp. The final block implements a fresh traversal without the weight-run filter and a new joint price calculation. It enumerates each sorted tuple of the required sum and tests the full pairwise deficit at the leaf. The executable reads no previous price ledgers. This checks the numerical fusion conditional on the component estimates and the signed distribution input.

## Which quantities share a floor

In the notation of the v17 continuation proof put \(S=\max(C,T)\), \(A=P'+B\), and \(Q'=\max(A,C,L)\). The old separate terminal credit is
\[
 E=\max(S+G,L+G_*)-\max(S,L)
   =\max(G_*,G-(L-S)_+).
\]
Use the complete estimate
\[
 F=\max(A+G,C+G,T+G,L+G_*).
\]
Only the regional branch contains the previous terminal credit \(B\). Its first part \(P'\) concerns the shift below \(1/5\), so it is compatible with the terminal improvement starting at \(1/5\). All four alternatives use the same profile, deficit and symmetry factor. Their maximum is taken after obtaining a lower credit for the entire section. An integrated chord credit need not be a lower bound at every point.

If \(A\) or \(C\) realizes \(Q'\) then \(F\ge Q'+G\ge Q'+E\). Otherwise \(Q'=L\) and \(F\ge\max(S+G,L+G_*)\ge L+E\). When \(L\le S\) both maxima are unchanged by substituting \(G\) for \(G_*\). In all other cases only the left cost of a prospective increment uses the level raised to the peak of the selected chord. The excess penalty, active tests and set of allowed bins continue to use the original \(J\). In particular one cannot replace \(G_*\) by \(G\) for a winning chord without that dominance test.

The section multiplier taking integer prices to units of \(10^{-18}\) is
\[
 a=\frac{10^9\Delta v r^r}{10^5(r-1)!\prod_i(rk_i+j)\prod_s m_s!}.
\]
Here \(v\) is the section volume numerator and \(m_s\) are the index multiplicities. The row records the ordinary carry \(\lfloor a(Q'+E)\rfloor-\lfloor aQ'\rfloor-\lfloor aE\rfloor\), then the increased payment \(\lfloor aF\rfloor-\lfloor a(Q'+E)\rfloor\). Both are nonnegative. This decomposition avoids using a remainder from a different section. Computing an extra floor on the price difference alone would give a different lower sum.

## Checks and results

The grouped output agrees byte for byte with all eleven columns of the independent 710-row reference. The 8650910 contributing sections give the following amounts in units of \(10^{-18}\).

| Quantity | Integer |
|---|---:|
| Original regional comparison including \(B,C,L\) | 351565064050404 |
| Updated regional comparison including \(B,C,L\) | 351620658892647 |
| Separate terminal credit | 27779847309803 |
| Carry | 3315170 |
| Additional gain from the complete maximum | 269224933042 |
| Fused credit | 379669734450662 |
| Net improvement over both original credits | 324823090455 |

A strictly larger price occurs on 1537346 sections. The gain after accounting for the carry is strictly positive on 1534430. The ancillary table independently matches all v17 counts, active components and total terminal payments. The original and updated regional columns match the v18 mixedcheck rows. The check of the two subtractions uses the v17 endpoint, not a previously repriced endpoint. Together with the separately verified grid improvement 15813231160309 this returns 3156024453624991470.

The integer checks require a nonnegative price below \(3\cdot10^{12}\) before each product. The multiplier numerator is at most \(10^9\cdot4\cdot10^5\cdot11\cdot3125\), so products stay below \(4.13\cdot10^{31}\). The multiplier denominator is at most \(10^5\cdot24\cdot5000^5\cdot120\). Each individual quotient is checked before narrowing to signed 64 bits, and the summed monetary columns use signed 128 bits. Even a bound of \(10^7\) quotients each below \(2^{63}\) suffices. The number of subproducts is at most 30 and all widths are one or two. The independent checker uses unbounded integers and reconstructs the rate table by interior sums with separate endpoint terms.

### Two controls

* The example \((120,245,280,354)\), \(j=1\), in the v17 note and its small assertion script has an incorrect manual weight. The file gives 3537 at 280 and 1607 at 281. Thus the deficit here is **3537**. The first-pair chord credit 1874976702, endpoints and inherited-level counterexample are unchanged. The production ledgers read the file and agree without adjustment.
* For \((134,236,276,353)\), \(j=1\), the chord wins. Here \(L=17443989672\), \(G=70506295\), \(G_*=38444834\), and \(F=17482434506\). Adding the full \(G\) to \(L\) would exceed the supported comparison by 32061461 price units. This is a check of a case in which the distinction affects the winning price.

## Reproduction

Run `python3 -B reprice.py --part mixed` at the release root. This also assembles the fused source from its components, checks it against the saved file, rebuilds the slots and compares all three output files by bytes. The individual C++ program runs serially. A focused sanitizer run on the first seven slices uses the extra upper cutoff argument 120.

The trace includes each row at offsets divisible by 1024, its first strictly increased rounded payment if present, and the earlier exceptional control. The Python check in `verify.py --checks` reconstructs all the terminal rates on 9369 traced sections with unbounded integers. The regional prices enter this trace check as inputs.

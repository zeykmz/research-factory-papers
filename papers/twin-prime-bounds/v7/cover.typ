#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 7]
#v(15pt)
#text(size:26pt,weight:"bold",fill:rgb("183642"))[Reweighting a sieve for the\ twin-prime count]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(9pt)
#text(size:12pt)[The benefit of a larger weight on one prime factor depends on the other factors of the same integer. We bound the resulting cost on full products and recompute the principal sieve by pairs of intervals.]
#v(12pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[ASYMPTOTIC UPPER ESTIMATE]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.158590715610077181 . $
]
The change from version 6 is a decrease of $0.002863559711317024$ in units of the Hardy–Littlewood main term.
]
#v(11pt)
#label[READING GUIDE]
#v(5pt)
#table(columns:(auto,1fr),inset:5pt,stroke:none,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[*I–II*],[Upper estimate, rational coefficients and accounting],
[*III*],[Signed sums and the two parts of the sieve],
[*IV–VI*],[Delayed choices for inactive and active terms],
[*VII*],[Short last factors and further extractions],
[*VIII–IX*],[Product sections, independent mass calculation and credits],
[*A–B*],[Extensions of the placement tests])
#v(13pt)
#label[VERIFICATION]
#v(5pt)
Two polynomial algorithms give the same rational mass. An independent enumeration counts 7,999,536 positive product sections. Two implementations of the moment estimates match on all 1,541 nonzero rows of a smaller grid.
#v(12pt)
#text(size:10pt)[AI-assisted research preprint. No external peer review or claim of worldwide priority. A counting upper bound alone cannot show that infinitely many twin primes exist.]

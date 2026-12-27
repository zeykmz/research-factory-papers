#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 8]
#v(15pt)
#text(size:26pt,weight:"bold",fill:rgb("183642"))[Lowering the sifting threshold\ for twin primes]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(9pt)
#text(size:12pt)[Sifting to a lower threshold changes three terms in the linear sieve. We compute their combined correction, prove a criterion for grouping the prime factors of the modulus and use a further factor on part of the previous zero region.]
#v(12pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[ASYMPTOTIC UPPER ESTIMATE]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.157711914716242216 . $
]
The change from version 7 is a decrease of $0.000878800893834965$ in units of the Hardy–Littlewood main term.
]
#v(11pt)
#label[READING GUIDE]
#v(5pt)
#table(columns:(auto,1fr),inset:5pt,stroke:none,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[*I–II*],[Upper estimate, weight and principal sieve],
[*III*],[Delay equations and independent three-dimensional integration],
[*IV–V*],[Modulus placements and signed distribution estimate],
[*VI–VII*],[The fourth factor and refined estimates for active triples],
[*VIII*],[Short final factors and later terms],
[*IX–X*],[Deficits on complete factorizations and regional savings])
#v(13pt)
#label[VERIFICATION]
#v(5pt)
Two independent integral calculations agree within $10^(-24)$. Two enumerations give identical credits on 8,592,382 product sections. An independent program also reproduces all 501 rows for the fourth factor across five grids.
#v(12pt)
#text(size:10pt)[AI-assisted research preprint. No external peer review or claim of worldwide priority. A counting upper bound alone cannot show that infinitely many twin primes exist.]

#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 5]
#v(15pt)
#text(size:26pt,weight:"bold",fill:rgb("183642"))[Three prescribed factors\ in an upper sieve for twin primes]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(9pt)
#text(size:12pt)[A factorization has to work at every intermediate scale. We give a sharp criterion for assigning three primes when one of the two designated groups must be filled exactly. It makes the lower sieve positive on a region where the previous placements gave zero.]
#v(12pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[ASYMPTOTIC UPPER ESTIMATE]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.161560565896611199 . $
]
The decrease from version 4 is $0.000691035754138183$ in units of the Hardy–Littlewood main term.
]
#v(11pt)
#label[READING GUIDE]
#v(5pt)
#table(columns:(auto,1fr),inset:5pt,stroke:none,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[*I*],[The upper estimate and the change from version 4],
[*II*],[The placement criterion, its converse and uniform margins],
[*III*],[What must be withdrawn before the new level can be used],
[*IV – V*],[Integrating by the sum of the middle exponents at depths four to nine],
[*VI – VII*],[Elementary baseline integrals and certificates for 4,400,002 table entries],
[*VIII*],[Signed discrepancies with prescribed prime divisors],
[*IX*],[Separate estimates for boundaries in the product and in its shift])
#v(12pt)
#label[STATUS]
#v(5pt)
#text(size:10.2pt)[AI-assisted research preprint. This work has not undergone external peer review. The source archive includes the predecessor calculations. Numerical checks cannot establish the analytic transfer, priority or infinitude.]

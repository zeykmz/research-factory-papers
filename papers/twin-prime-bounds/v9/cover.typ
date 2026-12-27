#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 9]
#v(15pt)
#text(size:26pt,weight:"bold",fill:rgb("183642"))[A three-factor weight for the\ twin-prime upper bound]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(9pt)
#text(size:12pt)[For a sifted shift of a prime, a weight on triples of factors reduces the count. Several triples can belong to the same integer. We compute the additional cost of this overlap on sections of the seven- and eight-factor simplices.]
#v(12pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[ASYMPTOTIC UPPER ESTIMATE]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.157477696567040249 . $
]
The change from version 8 is a decrease of $0.000234218149201967$ in units of the Hardy–Littlewood main term.
]
#v(11pt)
#label[READING GUIDE]
#v(5pt)
#table(columns:(auto,1fr),inset:5pt,stroke:none,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[*I–II*],[Upper estimate, weights and principal sieve],
[*III*],[Triple deduction and the cost of multiple occurrences],
[*IV*],[Localization of prescribed divisors and product labels],
[*V*],[Truncating the old third-coordinate integrals],
[*VI*],[Two bounds for the upper sieve after four factors],
[*VII–VIII*],[Repricing full products across 29 regions])
#v(13pt)
#label[VERIFICATION]
#v(5pt)
Two computations agree on the 73,577,014 positive cells in the finest triple calculation. Two methods of computing section volumes give identical rational charges. All 8,650,910 positive deficit sections are repriced by two programs.
#v(12pt)
#text(size:10pt)[AI-assisted research preprint. No external peer review or claim of worldwide priority. A counting upper bound alone cannot show that infinitely many twin primes exist.]

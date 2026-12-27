#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 11]
#v(14pt)
#text(size:26pt,weight:"bold",fill:rgb("183642"))[A limit on reweighting and\ a sharper twin-prime bound]
#v(9pt)
#line(length:100%,stroke:1pt+teal)
#v(10pt)
#text(size:12pt)[How far can changing the weights take a sieve calculation? For one choice of twenty intervals, we bound all nonnegative arrays of triple coefficients. A constraint on the product of the prime factors then gives a deduction above that ceiling.]
#v(10pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[ASYMPTOTIC UPPER ESTIMATE]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.157460738656992458 . $
]
The decrease from version 10 is $0.000006568155162358$ in units of the Hardy–Littlewood main term.
]
#v(12pt)
#label[NET DEDUCTION FROM THE TRIPLE TERM]
#v(6pt)
#table(columns:(1fr,auto),stroke:none,inset:7pt,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[Earlier density rule, all triple weights],[$ lt.eq 0.000037706093423479$],
[New density rule, grid calculation],[$ gt.eq 0.000037914443968391$],
[New density rule, integration by sections],[$ gt.eq 0.000037914582991876$])
#v(8pt)
#text(size:10.5pt)[The first line assumes fixed bins, single and pair weights, integral formulas and exterior price. Its ceiling applies only to that numerical rule.]
#v(12pt)
#label[VERIFICATION]
#v(5pt)
The rational certificate checks 1,540 inequalities. The independent exterior computation tests 3,918,989 sections. Overlap between different triples of one integer is charged after adding all their coefficients.
#v(12pt)
#text(size:10pt)[AI-assisted research preprint. No external peer review or claim of worldwide priority. This upper bound does not establish that infinitely many twin primes exist.]

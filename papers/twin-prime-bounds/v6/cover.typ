#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 6]
#v(15pt)
#text(size:26pt,weight:"bold",fill:rgb("183642"))[Delaying a factorization decision\ in the twin-prime sieve]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(9pt)
#text(size:12pt)[We reserve a small amount of capacity and defer the decision until the remaining prime factors are known. A reflection argument turns a continuum of scale tests into 36 pairs of gaps between subset sums.]
#v(12pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[ASYMPTOTIC UPPER ESTIMATE]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.161454275321394205 . $
]
The change from version 5 is a decrease of $0.000106290575216994$ in units of the Hardy–Littlewood main term.
]
#v(11pt)
#label[READING GUIDE]
#v(5pt)
#table(columns:(auto,1fr),inset:5pt,stroke:none,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[*I*],[The count, normalization and arithmetic],
[*II*],[How to defer a choice while retaining uniform margins],
[*III*],[A necessary and sufficient test for the resulting rule],
[*IV*],[A further sufficient test using large tail factors],
[*V*],[Integration on three regions and the cost of displaced estimates])
#v(13pt)
#label[VERIFICATION]
#v(5pt)
The direct interval check and the gap formula agreed on 2,699,982 test inputs on the grid of denominator 400. The archive includes the earlier calculations and an integer witness for the choice of 3,490 cubes.
#v(13pt)
#text(size:10pt)[AI-assisted preprint. No external peer review or claim of worldwide priority. A counting upper bound alone cannot show that infinitely many twin primes exist.]

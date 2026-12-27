#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(10pt)
#label[RESEARCH PREPRINT    /    VERSION 17]
#v(15pt)
#text(size:24pt,weight:"bold",fill:rgb("183642"))[Twin primes with a refined product\ estimate and a four-step alternative]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(12pt)
#text(size:12pt)[We count primes $p<=X$ for which $p+2$ is also prime. The normalization below is the Hardy–Littlewood prediction. Two estimates for shifted products give different tradeoffs between the strength and the length of the proof.]
#v(14pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[EXTENDED CALCULATION]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.156040591679242234 . $
]
Continuing the subtraction through two competing product estimates reduces the previous upper coefficient by $0.000002337360880591$.
]
#v(9pt)
#block(width:100%,fill:rgb("edf2f7"),inset:14pt,radius:3pt)[
#label[FOUR-FACTOR CALCULATION]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.176764108751099120 . $
]
This argument needs at most four prescribed factors in the principal expansion. Its numerical inputs can be extracted separately.
]
#v(15pt)
#label[REPRODUCIBILITY]
#v(5pt)
Three implementations agree on 710 rows of shifted product data. Two independent traversals agree on all 755 rows of the four-factor calculation. A separate check tests the signed reduction and its hypotheses.
#v(16pt)
#text(size:10pt)[AI-assisted research preprint. The arithmetic input includes Pascadi’s Proposition 4.4. No external peer review or certification of worldwide priority. A counting upper bound alone cannot establish the infinitude of twin primes.]

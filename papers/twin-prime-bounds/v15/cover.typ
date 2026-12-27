#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(10pt)
#label[RESEARCH PREPRINT    /    VERSION 15]
#v(15pt)
#text(size:24pt,weight:"bold",fill:rgb("183642"))[An upper bound for twin primes\ with up to eleven prescribed factors]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(12pt)
#text(size:12pt)[We count primes $p<=X$ for which $p+2$ is also prime. The normalization below is the Hardy–Littlewood prediction. We improve three lower estimates that enter the upper bound with a minus sign.]
#v(14pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[EXTENDED CALCULATION]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.156082527322025954 . $
]
The decrease from version 14 is $0.000213893221400430$. A new estimate for the density uses both the mean of the remainder and a bound on how large it can be at any point.
]
#v(9pt)
#block(width:100%,fill:rgb("edf2f7"),inset:14pt,radius:3pt)[
#label[SHORTER CALCULATION]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.162087611538584931 . $
]
This argument requires only the compact calculation in version 14 and the current estimates. It omits the earlier regional substitutions.
]
#v(15pt)
#label[REPRODUCIBILITY]
#v(5pt)
Two traversals agree on 2,647 rows of the ordinary grids, 786 additional rows for small final factors and 15,466 leading pairs on a separate region. Two ledgers reconstruct the stronger result from versions 11 and 14.
#v(16pt)
#text(size:10pt)[AI-assisted research preprint. The arithmetic input includes Pascadi’s Proposition 4.4. No external peer review or certification of worldwide priority. A counting upper bound alone cannot establish the infinitude of twin primes.]

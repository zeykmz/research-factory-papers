#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(10pt)
#label[RESEARCH PREPRINT    /    VERSION 14]
#v(16pt)
#text(size:26pt,weight:"bold",fill:rgb("183642"))[A seven-factor sieve estimate\ for twin primes]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(12pt)
#text(size:12pt)[We bound the number of primes $p<=X$ for which $p+2$ is prime. Both estimates are expressed in units of $2 C_2 X \/ log^2 X$, the Hardy–Littlewood prediction. The first calculation can be reproduced without any of the earlier data.]
#v(13pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[STAND-ALONE ESTIMATE   /   PARTS II–XIV]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.162177757381564458 . $
]
We integrate the third coordinate on affine pieces. At each of four subsequent depths, a better sieve level is inherited by the next step.
]
#v(9pt)
#block(width:100%,fill:rgb("edf2f7"),inset:14pt,radius:3pt)[
#label[EXTENDED ESTIMATE   /   PART XV]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.156296420543426384 . $
]
The decrease from version 13 is $0.000048220224014306$. This estimate requires the preceding analysis of the regions where different sieve estimates were substituted.
]
#v(13pt)
#label[REPRODUCIBILITY]
#v(6pt)
Both programs for the third integral cover 105,442,620 horizontal cells. Two computations of the subsequent integrals distinguish complete estimates from the smaller changes allowed outside previously used regions. Deliberate alterations test the signs, clipping, boundaries and final rounding.
#v(14pt)
#text(size:10pt)[AI-assisted research preprint. The arithmetic input includes Pascadi’s Proposition 4.4. No external peer review or certification of worldwide priority. An upper estimate alone cannot establish the infinitude of twin primes.]

#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(10pt)
#label[RESEARCH PREPRINT    /    VERSION 16]
#v(15pt)
#text(size:24pt,weight:"bold",fill:rgb("183642"))[A further upper bound for the count\ of twin primes]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(12pt)
#text(size:12pt)[We count primes $p<=X$ for which $p+2$ is also prime. The normalization below is the Hardy–Littlewood prediction. Two estimates for shifted products give different tradeoffs between the strength and the length of the proof.]
#v(14pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[EXTENDED CALCULATION]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.156042929040122825 . $
]
An extra subtraction on the shifted products and a change at the eighth factor of the prime-side expansion reduce the previous coefficient by $0.000039598281903129$.
]
#v(9pt)
#block(width:100%,fill:rgb("edf2f7"),inset:14pt,radius:3pt)[
#label[SHORTER CALCULATION]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.159624045825177364 . $
]
A single extraction on the product side reduces the shorter estimate by $0.002463565713407567$. This proof starts with the compact argument of version 14.
]
#v(15pt)
#label[REPRODUCIBILITY]
#v(5pt)
Two implementations agree on both sets of 710 rows representing 8,650,910 product sections. Opposite traversals reproduce the eighth-step integrals. An independent calculation encloses all 468 earlier triple integrals.
#v(16pt)
#text(size:10pt)[AI-assisted research preprint. The arithmetic input includes Pascadi’s Proposition 4.4. No external peer review or certification of worldwide priority. A counting upper bound alone cannot establish the infinitude of twin primes.]

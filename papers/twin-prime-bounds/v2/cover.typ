#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 2]
#v(15pt)
#text(size:27pt,weight:"bold",fill:rgb("183642"))[A smaller upper coefficient\ for the twin-prime count]
#v(12pt)
#line(length:100%,stroke:1pt+teal)
#v(9pt)
#text(size:12pt)[Let $pi_2(X)$ count primes $p <= X$ such that $p+2$ is prime, and put
$ C_2 = product_(p>2) (1 - 1/(p-1)^2). $
We extend the weighted upper sieve of version 1 to seven prescribed factors. The two outer cut points of the weight are moved without changing any of the third through seventh integrals.]
#v(9pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[UPPER ESTIMATE   /   DIRECT ARGUMENT]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) < 3.164763 . $
]
The directed integer calculation gives $3.164762200427594469$. The decrease from the direct calculation of version 1 is $0.009575894229101846$. No external table of prices is required for the switched products.
]
#v(10pt)
#label[WHAT THE CHECKS ESTABLISH]
#v(5pt)
Two enumerations agree on the count and credits for 7,786,532 simplex cells. A separate implementation checks all four gain integrals on a coarse grid. The analytic application of the distribution results remains open to independent review. No positive lower bound or claim of worldwide priority follows from the calculation.
#v(12pt)
#label[READING GUIDE]
#v(5pt)
#table(columns:(auto,1fr),inset:6pt,stroke:none,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[*I*],[The modified weight, its range and the final directed sum],
[*II*],[Baseline and three-factor quadrature, with an original-weight control],
[*III*],[Two further Buchstab terms and the reflected lower sums],
[*IV*],[A uniform switched estimate and the subtraction for least divisors])
#v(8pt)
#text(size:9.5pt)[The #link("https://github.com/zeykmz/research-factory-papers/tree/3e328a87773d2c1d38c4d10e55e6150c102d07ae/papers/twin-prime-bounds/v1")[pinned first version] supplies the distribution supplement and initial definitions. The companion archive contains source code, logs and instructions for replay.]

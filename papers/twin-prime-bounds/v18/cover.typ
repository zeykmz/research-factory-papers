#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 18]
#v(14pt)
#text(size:25pt,weight:"bold",fill:rgb("183642"))[Adaptive sieve assignments in an\ upper bound for twin primes]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(12pt)
#text(size:12pt)[We count primes $p<=X$ for which $p+2$ is prime. The same group of labels need not serve every term of the remaining sieve. We prove that the choice can be made separately after subdivision and give a region where this extra freedom is essential.]
#v(12pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[EXTENDED ESTIMATE]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.156024453624991470 . $
]
Comparing the full product estimates on each section and integrating reflected pairs decreases the preceding coefficient by $0.000016138054250764$.
]
#v(9pt)
#block(width:100%,fill:rgb("edf2f7"),inset:14pt,radius:3pt)[
#label[SHORTER ESTIMATE]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.159348665813577339 . $
]
This route isolates only the first prime divisor on the product side and omits several later terms. Its deductions apply to a separate calculation.
]
#v(14pt)
#label[VERIFICATION]
#v(4pt)
The source archive includes two traversals of seven grids, a finite certificate for the change of quantifiers, and three ways to compute the combined product estimate. The supporting notes identify the shared analytic assumptions and correct a numerical example in version 17.
#v(13pt)
#line(length:100%,stroke:.6pt+rgb("9dbbb7"))
#v(7pt)
#text(size:10.7pt,fill:rgb("355565"))[Both results concern asymptotic upper counts. The question of infinitely many twin primes remains open. Independent external validation and priority remain unresolved.]

#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 4]
#v(15pt)
#text(size:26pt,weight:"bold",fill:rgb("183642"))[Choosing where to stop\ an upper sieve for twin primes]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(9pt)
#text(size:12pt)[An improved estimate for a triple of prime factors may displace several later estimates. We encode this tradeoff by a minimum cut, then check the resulting choice directly. Further gains come from reassigning factors at the fifth term, two more Buchstab extractions and integration over sections of prime products.]
#v(12pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[CLAIM   /   ASYMPTOTIC UPPER COEFFICIENT]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) < 3.162252 . $
]
The directed endpoint is $3.162251601650749382$. The decrease from version 3 is $0.000170321757344553$ in units of the Hardy–Littlewood main term.
]
#v(12pt)
#label[DECISION CERTIFICATE]
#v(5pt)
We use the stronger third estimate in 1,897 of 6,320 eligible cubes. The archive supplies the selected indices and the contributions withdrawn from the previous calculation. Checking their value requires only integer arithmetic.
#v(11pt)
#label[READING GUIDE]
#v(5pt)
#table(columns:(auto,1fr),inset:5pt,stroke:none,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[*I*],[The upper estimate and its analytic dependencies],
[*II*],[A minimum cut for two competing sieve estimates],
[*III*],[Recovering fifth terms with an inactive lower sieve],
[*IV*],[The tenth and eleventh terms, sliced by the middle sum],
[*V*],[Averaging the switched estimates over product sections])
#v(10pt)
#text(size:9.8pt)[This AI-assisted preprint has not been refereed. It depends on the distribution argument in #link("https://github.com/zeykmz/research-factory-papers/tree/ad07d0357900bbfe7df64da505ab91bfb9b091c1/papers/twin-prime-bounds/v3")[version 3]. A one-sided upper estimate cannot imply infinitude. No claim of worldwide priority is made.]

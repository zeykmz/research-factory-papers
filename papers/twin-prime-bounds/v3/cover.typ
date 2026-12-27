#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 3]
#v(15pt)
#text(size:26pt,weight:"bold",fill:rgb("183642"))[Changing factor placements in\ an upper sieve for twin primes]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(9pt)
#text(size:12pt)[We give a sufficient condition for reassigning prime factors when a fixed placement in a convolution modulus fails. It activates a lower estimate on a region previously contributing zero. We also integrate cell averages, extend the Buchstab expansion to nine factors, and allow the choice of estimate to vary across regions after switching.]
#v(12pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[CLAIM   /   ASYMPTOTIC UPPER COEFFICIENT]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) < 3.162422 . $
]
The directed calculation gives $3.162421923408093935$. This lowers the previous direct endpoint by $0.002340277019500534$ in units of the Hardy–Littlewood main term.
]
#v(11pt)
#label[STATUS AND SCOPE]
#v(4pt)
The result depends on a transfer of convolution estimates to sieve weights with prescribed prime factors. The numerical checks are internal. The estimate is one-sided and does not imply infinitely many twin primes. No claim of worldwide priority is made.
#v(12pt)
#label[READING GUIDE]
#v(5pt)
#table(columns:(auto,1fr),inset:5pt,stroke:none,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[*I*],[The bound, its dependencies and the final sum],
[*II*],[A placement lemma and two three-factor deductions],
[*III–IV*],[Averaging over cells and recovering small last factors],
[*V*],[Two further Buchstab extractions],
[*VI*],[Choosing the estimate separately on switched regions],
[*VII*],[Checks on the distribution argument inherited from version 2])
#v(9pt)
#text(size:9.5pt)[The companion archive includes source code, integer tables and earlier proof texts for offline review. The #link("https://github.com/zeykmz/research-factory-papers/tree/c1c629edccb59cdb436278769708dd84cd66c770/papers/twin-prime-bounds/v2")[pinned version 2] supplies the normalization and baseline.]

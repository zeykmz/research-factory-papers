#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 10]
#v(15pt)
#text(size:26pt,weight:"bold",fill:rgb("183642"))[Integrating the eligibility regions\ in a twin-prime upper bound]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(9pt)
#text(size:12pt)[An estimate may be available on just part of an integration cell. For two choices of prime factors we can measure that part exactly. When both choices contribute, the calculation uses one gain per cell.]
#v(12pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[ASYMPTOTIC UPPER ESTIMATE]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.157467306812154816 . $
]
The change from version 9 is a decrease of $0.000010389754885433$ in units of the Hardy–Littlewood main term.
]
#v(11pt)
#label[READING GUIDE]
#v(5pt)
#table(columns:(auto,1fr),inset:5pt,stroke:none,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[*I*],[Main result and separate numerical checks],
[*II–III*],[A three-term upper estimate and its independent computation],
[*IV*],[Two further terms on smaller grids],
[*V–VI*],[Exact integration of two eligibility conditions],
[*VII*],[Reconstruction of the original third cost],
[*VIII*],[Independent check of the later integrals])
#v(13pt)
#label[VERIFICATION]
#v(5pt)
The shorter calculations give upper coefficients of 3.198724 and 3.176433 after rounding upward. They provide checks that depend on fewer numerical inputs. The strongest result uses the full earlier argument and 5,927,178 local improvements.
#v(12pt)
#text(size:10pt)[AI-assisted research preprint. No external peer review or claim of worldwide priority. A counting upper bound alone cannot show that infinitely many twin primes exist.]

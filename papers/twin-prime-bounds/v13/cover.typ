#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(11pt)
#label[RESEARCH PREPRINT    /    VERSION 13]
#v(15pt)
#text(size:24pt,weight:"bold",fill:rgb("183642"))[A sharper upper bound for twin primes\ from disjoint cells and product moments]
#v(9pt)
#line(length:100%,stroke:1pt+teal)
#v(10pt)
#text(size:12pt)[We retain the earlier weights and improve three parts of the sieve calculation. The largest change comes from recovering integrals that were previously discarded in full when a small part of their region was already in use.]
#v(11pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[ASYMPTOTIC UPPER ESTIMATE]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.156344640767440690 . $
]
The decrease from version 12 is $0.000134990422913696$ in units of the Hardy–Littlewood main term.
]
#v(13pt)
#label[THREE SUCCESSIVE REPLACEMENTS]
#v(6pt)
#table(columns:(1fr,auto),stroke:none,inset:7pt,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[Version 12],[$3.156479631190354386$],
[After excluding only intersecting cells],[$3.156345533177771394$],
[After integrating the first charge],[$3.156344990986511883$],
[After tightening the mass estimate],[$3.156344640767440690$])
#v(11pt)
#label[READING GUIDE]
#v(5pt)
Part I gives the theorem and the accounting identity. Part II checks how the new integration regions fit the earlier sieve. Part III derives the two stopping estimates. Parts IV and V bound one multiple integral over all 8,650,910 positive product sections by three calculations.
#v(11pt)
The proof builds on the signed distribution and localization arguments of version 12 and on the earlier computations in the archive.
#v(12pt)
#text(size:10pt)[AI-assisted research preprint. No external peer review or claim of worldwide priority. An upper estimate alone cannot show that infinitely many twin primes exist.]

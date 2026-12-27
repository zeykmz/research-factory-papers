#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 12]
#v(14pt)
#text(size:25pt,weight:"bold",fill:rgb("183642"))[Upper bounds for twin primes by\ ordered integration and early stopping]
#v(10pt)
#line(length:100%,stroke:1pt+teal)
#v(9pt)
#text(size:12pt)[We bound the number of primes $p <= X$ for which $p+2$ is prime. One calculation uses pointwise inequalities through five prescribed factors. A second improves the earlier seven-factor integrals and the price of complete products.]
#v(10pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[ASYMPTOTIC UPPER ESTIMATE]
#text(size:15pt)[
$ limsup_(X -> infinity) (pi_2(X) log^2 X)/(2 C_2 X) <= 3.156479631190354386 . $
]
The decrease from version 11 is $0.000981107466638072$ in units of the Hardy–Littlewood main term.
]
#v(12pt)
#label[TWO WAYS TO CHECK THE CALCULATION]
#v(6pt)
#table(columns:(1fr,auto),stroke:none,inset:7pt,fill:(i,j)=>if calc.even(j){rgb("f1f5f5")},
[Pointwise proof through three factors],[$3.195417941452505594$],
[Pointwise proof through five factors],[$3.175738523821185646$],
[Earlier full estimate],[$3.157460738656992458$],
[Revised full estimate],[$3.156479631190354386$])
#v(11pt)
#label[READING GUIDE]
#v(5pt)
Parts II–IV give the distribution, sieve and placement arguments. Parts V–VI contain the shorter proof. Parts VII–IX improve the full estimate using six evaluations on each eligible box, the remaining density and an earlier stopping rule.
#v(10pt)
The archive includes two computations of the short estimate, two implementations of the later grids and independent counts on 8,650,910 positive product sections. Both proofs depend on the same signed distribution theorem.
#v(12pt)
#text(size:10pt)[AI-assisted research preprint. No external peer review or claim of worldwide priority. A counting upper bound alone cannot show that infinitely many twin primes exist.]

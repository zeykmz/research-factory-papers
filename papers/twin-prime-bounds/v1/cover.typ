#let teal = rgb("145d5b")
#let label(t)=text(size:9pt,weight:"bold",fill:teal,tracking:.7pt,t)
#v(9pt)
#label[RESEARCH PREPRINT    /    VERSION 1]
#v(15pt)
#text(size:27pt,weight:"bold",fill:rgb("183642"))[Upper bounds for twin primes\ and two related sieve problems]
#v(12pt)
#line(length:100%,stroke:1pt+teal)
#v(9pt)
#text(size:12pt)[Let $pi_2(x)$ count primes $p <= x$ such that $p+2$ is prime, and put
$ C_2 = product_(p>2) (1 - 1/(p-1)^2). $
We use a weighted majorant, two further Buchstab steps and a distribution argument with selected prime factors. For the contribution of switched products, we optimize over proper subproducts and integrate a lower bound for the saving on the simplex section.]
#v(8pt)
#block(width:100%,fill:rgb("edf5f3"),inset:14pt,radius:3pt)[
#label[MAIN ESTIMATE   /   DIRECT ARGUMENT]
#text(size:15pt)[
$ limsup_(x -> infinity) (pi_2(x) log^2 x)/(2 C_2 x) < 3.174339 . $
]
The integer enclosure is $3.174338094656696315$. The analytic step uses Pascadi’s convolution estimates with the hypotheses checked in the distribution supplement. The direct proof uses no empirical prime counts.
]
#v(7pt)
#label[DEPENDENCIES AND COMPARISONS]
#v(5pt)
Mingus reports $3.176883$ in a public computation. A replay of the ledger gives $3.176882036027$ after upward rounding. Using his additional inequalities for switched products would further reduce our bound to $3.173113$. The calculations keep these two proof paths separate.
#v(8pt)
#label[RELATED RESULTS]
#v(5pt)
A rational trial with 571 terms gives $liminf_(k -> infinity)(M_k-log k)>-0.260853545$ for the classical Maynard functional. Two independent interval quadratures verify its scalar inequality. For Brun’s constant we give a secant estimate and a separate finite-prefix refinement, stating the outside data each requires.
#v(10pt)
#block(width:100%,stroke:(top:.6pt + rgb("9dbbb7")),inset:(top:8pt))[
#text(size:10pt)[*Scope.* Unrefereed, AI-assisted mathematical research. The software checks finite calculations. No formal proof of the analytic argument or exhaustive priority claim is made. None of these upper bounds proves that infinitely many twin primes exist. The source package includes all new verifiers, fixed inputs and replay instructions.]
]

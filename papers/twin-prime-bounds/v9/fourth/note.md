# Two bounds on an unknown upper tail

We strengthen the deduction in v8 Part VI on the inactive third region. The new fourth-factor estimate may replace the v8 estimate independently on each pair of bins. All charges for earlier third choices in that part are retained. This calculation concerns the principal sum, separate from the switched calculation on full products.

## A sufficient placement with two extra entries

Use the notation and parent choice of v8 Part VI. For a triple \(t>u>v\) put \(\sigma=t+u+v\) and \(D=\sigma+2v\). We require the original third lower estimate to vanish, with \(H_0\le D\), and the available alternative third level to satisfy \(J>D\). For a prescribed fourth factor with exponent \(q<v\) put \(z=\sigma+q\). The new upper level is \(B\) with \(J<B<5/8\). Set
\[
 L=2B-1+\eta,\quad U=(2-2B)/3-\eta,\quad S=B-L,\quad w=U-L.
\]
Require \(w>0\) and \(S>1/3\). Let \(d\ge B-z\) and let \(p\) be an upper bound for \(\min(q,(B-z)/3)\).

**Claim.** For each \(0\le a\le S/2\) suppose the four prescribed factors can be partitioned among three groups with independent capacities \((a,U,S-a)\). If \(p>w\), require in addition \(d\le 5w\) and that the partition can accommodate two additional entries both of size \(p\), allowing the partition to change. Then the entire ordered upper support admits the required placement for all scales.

**Proof.** The tail of the split upper sieve satisfies the cubic condition at odd positions. If the tail is \(e_1\ge e_2\ge\cdots\), then
\[
 3e_1\le B-z,\qquad 5e_3\le e_1+e_2+3e_3\le B-z
\]
whenever those positions exist. The first two entries are at most \(p\), including by the ordering cutoff. If \(p\le w\) there are no tail entries above \(w\). In the other case the third and all later entries are at most \(w\). Thus restriction and coordinatewise decrease of the postulated partition give an independent assignment for every actual entry exceeding \(w\).

The required square inequalities hold on the four prescribed positions because \(2t<T(t)\), \(t+4u<.98\) and \(\sigma+2q\le D<J\), with \(J>D\ge H_0\ge T(t)\). The cubic support implies all subsequent square inequalities by order. Apply v8 Part IV to the actual list. Its independent assignment gives capacities \((a,b,B-a-b)\) for some \(L\le b\le U\). The artificial equal entries need not satisfy square inequalities themselves. Exchanging the first and third groups gives all \(a\) through \(S\), in particular the required range through \(1/3\).

For the distribution argument use the same compact subdivisions, slight reduction of the residual sieve cutoff, and choice of representative at each scale as in v8 Parts IV through VI. In particular the bounds \(2B-b\le1-\eta\) and \(2B+3b\le2-3\eta\) leave fixed power margins. All the tests are on a fixed grid before taking the limit in the prime counting problem.

## Integer tests and the continuum of scales

Use the boxes of v8 Part VI. The first three lower indices are \(i,j,k\) with denominator \(N\), and the fourth interval has indices \(l,h\). The earlier lower and upper parent tests and the six earlier upper-child masks are unchanged. Write \(r\) for the upper parent bound, in units of \(1/(72N)\), and \(c\) for the best of the earlier lower bounds on the upper-child level, in those same units. The first alternative tested has integer index \(b=1+\max(r,c)\). For \(b<45N\) put \(B=b/(72N)\) and take \(\eta=1/(216N)\).

Compute all the following quantities in units of \(1/(216N)\).
\[
 \begin{aligned}
 U&=144N-2b-1, & S&=216N-3b-1,\\
 w&=360N-8b-2, & d&=3b-216(i+j+k+l),\\
 p&=\min(216h,d/3).
 \end{aligned}
\]
Here \(d/3\) is exact. Assign the four upper endpoints \(216(i+1),216(j+1),216(k+1),216h\) to the three independent capacities. This handles every point of the box simultaneously.

Write \(x,y,e\) for a partition's loads before adding any entries. For speed discard partitions with \(x>43N\), \(y>60N\), or \(x+e>86N\). These restrictions are optional and used only when certifying coverage of the first half of the scale range. They can weaken the inferred bound. Reflect the successful partitions afterward without imposing the same restrictions on their reflections.

With no extra entries, a partition with \(y\le U\) gives the closed interval \([x,S-e]\). With two extra entries, assign \(j_1,j_2,j_3\) copies to the three groups, with sum two and \(y+j_2p\le U\). The resulting interval is
\[
 [x+j_1p,S-e-j_3p].
\]
Reversed intervals contribute nothing. Starting at zero, iteratively extend the right endpoint \(a_0\) of the covered component until reaching \(S/2\) or obtaining no increase. For any fixed partition with \(x\le a_0\), \(y\le U\), the largest right endpoint attainable with a left endpoint at most \(a_0\) uses
\[
 j_3=\max\left(0,2-\left\lfloor\frac{a_0-x}p\right\rfloor-
                        \left\lfloor\frac{U-y}p\right\rfloor\right).
\]
This is the procedure in probe.hpp. Endpoints are integral, and the stopping test is \(2a_0\ge S\). The second implementation orders the choices by the first subset, places the maximum possible number of new entries into that group, then maximizes the second load over disjoint subsets and any remaining new entries. It extends the covered component during each pass. Each method checks every real scale.

When \(b\) increases, \(S,U,w\) decrease and \(d,p\) weakly increase. Thus a larger index cannot regain feasibility for these sufficient conditions. Bisect from the first successful test toward \(45N\), retaining a successful index. On failure of the first test use the earlier choice. Evaluate the entire resulting deduction once by the derivative and midpoint bounds of v8 Part VI, at the same parent bound \(r\). The added integer comparisons have magnitude below \(2000N\) for the specified grids. The earlier bounds for the cell products and final sums still apply since the integration range in the derivative argument remains within \([1,4]\).

## Data and checks

The rows of matrix.txt give \(N\), fourth step, first and second indices at denominator 200, count of positive triples, and unweighted lower numerator. If \(C\) is such a numerator, take \(\lfloor C G(t,u)\rfloor\) at the two left endpoints of the block, where \(G\) is the actual normalized pair coefficient. Cuts within this region are multiples of \(1/200\). Each result below is in units of \(10^{-18}\).

| Grid | Fourth step | Blocks | Positive triples | Weighted numerator |
|---:|---:|---:|---:|---:|
| 1000 | 1 | 79 | 3104 | 106613839610311 |
| 2000 | 1 | 97 | 37936 | 227988660558231 |
| 4000 | 2 | 105 | 364225 | 312984366025512 |
| 8000 | 4 | 109 | 3174138 | **363279611566511** |

For the new method use only the final row. It exceeds the previous deduction of 264089966701677 by **99189644864834**. The parent choices are retained as analytic functions, independently of the grid used to bound their integrated improvement. Changing the fourth-factor grid therefore needs no change in the direct third sums. Where the earlier grid is used instead, no contribution from the new grid is taken.

The two C++ implementations use distinct traversals of the parent domain, interval covers and ordinate scores. Both inherit their respective v8 implementations of the earlier estimates. To rebuild the first two grids or all four respectively, with the supplied weights in the parent directory, run

~~~sh
python3 -B verify.py
OMP_NUM_THREADS=2 python3 -B verify.py --full
~~~

## Choice on 111 disjoint blocks

Each method supplies a lower bound on the increase in the same continuous integral after the common third choice. Restrict this comparison to each disjoint pair block of side \(1/200\), leaving the third and fourth variables free subject to the indicated conditions. Both grids respect those boundaries. Thus one can use the greater of the two bounds on each block, even though cells from the two grids can overlap. The analytic choice is made once on each block. One must not add both bounds.

The columns of choice.txt are the two block indices, the v8 and v9 unweighted lower numerators, the chosen version and the weighted floor. Use zero for a block absent from the new table. On 81 blocks choose the denominator 8000 calculation. On the other 30 choose the v8 calculation of denominator 16000. For these weights \(w=1\) below .120 applies also to the second factor. This gives a total of **367610993211566** units, an improvement of **103521026509889** over the v8 value. Part VIII makes a different choice on a different sum.

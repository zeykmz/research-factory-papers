"""Independent finite checks of Sections 1-3. Exponents in thousandths.
All expressions T,L are multiplied by 2 to stay integral. Ordered cell
closures are triangles or rectangles. T is concave, so its difference
from any affine threshold takes its minimum at a vertex.
"""
from itertools import combinations_with_replacement,combinations
from collections import Counter
if not __debug__:raise RuntimeError("Assertions required")
pts=(1,125,155,180,200,250,265,275,1000)
def T(t):return min(1000+t,2000-3*t)
def L(t):return min(1250,2000-3*t)
def w(i):return 7-i
def g(i,j):return max(0,w(i)+w(j)-7)
def R(J):return 7-sum(map(w,J))+sum(g(i,j) for i,j in combinations(J,2))
# The original prime weight and its corrections.
sizes=Counter()
profiles=0
for r in range(1,8):
    for J in combinations_with_replacement(range(1,8),r):
        profiles+=1
        low=sum(pts[j] for j in J)
        high=sum(pts[j+1] for j in J)
        if sum(w(j)>0 for j in J)<=2:assert R(J)>=0
        if r==1 and J==(7,):assert R(J)==7
        if R(J)<0 and low<1000<high:
            assert 4<=r<=7
            sizes[r]+=1
assert sizes=={4:44,5:54}
equal=set()
cells=0
for i in range(7):
    for t in pts[i:i+2]:
        assert T(t)>4*t and T(t)>=2*(t+12)
        if i:assert L(t)>2*(t+250)
    for j in range(i+1):
        if g(i,j)==0:continue
        cells+=1
        for t in pts[i:i+2]:
            for u in pts[j:j+2]:
                if u>t:continue
                assert T(t)>=2*(t+2*u)
                if T(t)==2*(t+2*u):equal.add((t,u))
                assert t+u<=430 and T(t)>2*(t+u+12)
                if j>0:assert L(t)>2*(t+u+125)
assert equal=={(200,200)}
# Check the Buchstab signs at each expanded prefix, including factors <1/8.
# Bin 0 is below the original cutoff, bin 7 has zero weight.
for depth in range(4):
    for J in combinations_with_replacement(range(8),depth):
        A=[i for i in J if i]
        if len(A)>2:continue
        seed=7 if not A else -w(A[0]) if len(A)==1 else g(*A)
        direct=seed*(-1)**(depth-len(A))
        desc=J[::-1]
        target=7 if not depth else -w(desc[0]) if depth==1 else (-1)**depth*g(*desc[:2])
        assert direct==target
print('Profiles examined',profiles,'nonzero slices',sorted(sizes.items()))
print('Active ordered two-prime cells',cells,'boundary equality in thousandths',equal)
print('PASS: finite bin geometry and Buchstab coefficients only')

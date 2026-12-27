"""Independent triple account. Unit slices by Eulerian recurrence, no inclusion-exclusion."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from itertools import combinations_with_replacement as bags
from math import prod, factorial
from functools import cache
p=Path(__file__).resolve().parent
def rows(f):return [tuple(map(int,s.split())) for s in (p/f).read_text().splitlines()]
@cache
def E(n,k):
    if n==0:return int(k==0)
    if k<0 or k>=n:return 0
    return (k+1)*E(n-1,k)+(n-k)*E(n-1,k-1)
def volume(widths,h):
    m=len(widths)-1
    a=[1]+[0]*h
    for w in widths:
        b=[0]*(h+1)
        s=0
        for j,x in enumerate(a):
            s+=x
            if j>=w:s-=a[j-w]
            b[j]=s
        a=b
    return sum(E(m,j-1)*a[h-j] for j in range(1,min(m,h)+1))
def choose(n,k):
    from math import comb
    return comb(n,k) if n>=k else 0

def check():
    d,*t=map(int,(p.parent/'weights.txt').read_text().split())
    L=t[::2]; W=t[1:-2:2]
    assert d==100000 and L[:5]==[120,125,130,135,140] and L[-1]==1000
    assert len(W)+1==len(L) and L==sorted(set(L))
    A=rows('coefficients.txt')
    assert len(A)==len(set(r[:3] for r in A))
    assert all(0<=k<=j<=i<4 and a>=0 for i,j,k,a in A)
    for mesh,log in zip((2000,20000,60000),(p/'cross.log').read_text().splitlines(),strict=True):
        cells=rows('t%d.txt'%mesh)
        assert [x[:3] for x in cells]==[x[:3] for x in A]
        assert all(0<t<=mesh**3 and 0<x<10**18 for i,j,k,t,x in cells)
        floor=sum(a[-1]*b[-1] for a,b in zip(A,cells))//d
        assert log==f'{mesh} matched {len(cells)} bins, {sum(x[-2] for x in cells)} positive cells, sum {sum(x[-1] for x in cells)}, weighted floor {floor}'
        print(mesh,floor)
    grouped=[(Counter(z[:3]),z[3]) for z in A if z[3]]
    def complete(v,extra,ceiling,remaining):
        if not extra:
            if remaining<=0:yield v
            return
        for i in range(ceiling,3,-1):
            # remaining is gap to upper faces. Lower faces never exceed 1000.
            if L[i+1]*extra<remaining:break
            if sum(L[j] for j in v)+L[i]+140*(extra-1)<=1000:
                yield from complete(v+(i,),extra-1,i,remaining-L[i+1])
    count=Counter(); hits=Counter(); amount=Counter()
    for m in range(3,9):
        for small in bags(range(4),m):
            if sum(L[i] for i in small)>1000:continue
            M=Counter(small)
            P=sum(z*prod(choose(M[i],k) for i,k in u.items()) for u,z in grouped)
            e=[d-W[i] for i in small]
            base=d*(m-1)*(m-2)//2-(m-2)*sum(e)
            assert all(2*x<d for x in e)
            for r in range(m,9):
                for v in complete(small,r-m,len(W)-1,1000-sum(L[i+1] for i in small)):
                    count[r]+=1
                    if P==0:continue
                    R=base
                    for j in range(m,r):
                        x=W[v[j]]
                        R+=sum(max(0,x-y) for y in e)-x
                        R+=sum(max(0,W[i]+x-d) for i in v[m:j])
                    err=P-max(0,R)
                    if err<=0:continue
                    assert (r,m)==(7,6) or r==8
                    h=1000-sum(L[i] for i in v)
                    y=volume([L[i+1]-L[i] for i in v],h)
                    if not y:continue
                    hits[r]+=1
                    c=prod(factorial(t) for t in Counter(v).values())
                    amount[r]+=F(1000*err*y,d*c*factorial(r-1)*prod(L[i] for i in v))
    print('profiles',sum(count.values()),*[count[i] for i in range(3,9)])
    assert sum(count.values())==52236
    out=(p/'profile.log').read_text().splitlines()
    for r in [7,8]:
        line=f'{r} labels, positive excess slices {hits[r]} upper mass {amount[r]}'
        print(line)
        assert line in out
    cost=-(-sum(amount.values())*F(10,3)*10**18//1)
    assert int(out[-1].split()[-1])==cost
    print('payment, repair, net',floor,cost,floor-cost)
    return floor-cost
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    check()

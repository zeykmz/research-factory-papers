"""Check scale intervals and test the packing rule by exact tail enumeration."""
from functools import lru_cache
from itertools import product

def example():
    # Units of 1/3000000. Test a closed box of half-width 1/100000 in each variable.
    unit = 3000000
    t,u,v=(x*3000 for x in (201,109,97))
    J=604*3000
    eps=300
    L=2*J-unit+eps
    U=(2*unit-2*J)//3-eps
    R=J-U
    S=J-L
    w=U-L
    def bounds(assignment,letter):
        mid=sum(x for x,g in zip((t,u,v),assignment) if g==letter)
        rad=30*assignment.count(letter)
        return mid-rad,mid+rad
    assignment_table=[
        (0,550,'BCC','A'),
        (430,978,'CBC','C'),
        (970,1520,'BCA','A'),
        (1400,1948,'CBA','C'),
        (1940,2080,'BCA','large'),
        (2010,2560,'ABC','A'),
        (2440,2988,'ABC','C'),
        (2980,None,'ABA','A')]
    covered=0
    for start,end,assignment,tag in assignment_table:
        # Intervals in the display are for the central triple. On the larger
        # box allow each interval to shrink at its two non-boundary endpoints.
        a=start*300+(100 if start else 0)
        b=end*300-100 if end else unit//3
        x,y,z=(bounds(assignment,i) for i in 'ABC')
        assert a<=covered and b>=a
        assert x[1]<=a and y[1]<=U and b+z[1]<=S and b+y[1]+z[1]<=J
        if tag=='A':assert b-x[0]<=w
        if tag=='C':assert z[0]+a>=R
        if tag=='large':assert a-x[1]>=v+30 and b-x[0]<=2*w
        covered=b
    assert covered==unit//3
    # All earlier options fail even without the inward shifts.
    a=unit//5
    for letters in product('AB',repeat=3):
        low,high=bounds(letters,'A')
        for l,h in [(L-eps,U+eps),(R-a-eps,S-a+eps),(a-w-2*eps,a)]:
            assert high<l or low>h
    print('All eight scale intervals and the obstruction for p=0 verified.')

def diagnostic():
    # A,m,n,w are the open-state coordinates. Enumerate all legal integer
    # next exponents recursively. Multiple packings may be chosen at any node.
    @lru_cache(None)
    def universal(A,m,n,w,v):
        if min(m,n)<=0 or A<=w:
            return True
        for q in range(1,min(v,(A+m+n+w)//2)+1):
            if q<=A and universal(A-q,m,n,w,q):continue
            if q<=m+w and universal(A,m-q,n,w,q):continue
            if q<=n+w and universal(A,m,n-q,w,q):continue
            return False
        return True
    counts=[0]*4
    for w in range(1,8):
        for v in range(w+1,2*w+1):
            for A in range(w+1,26):
                for m in range(1,20):
                    for n in range(1,m+1):
                        if A+m+n+w<2*v:continue
                        for p in range(1,4):
                            if any(p*v<=size<=(p+1)*w for size in (A,m+w,n+w)):
                                assert universal(A,m,n,w,v)
                                counts[p]+=1
                                break
    print('Additional lattice states admitted first at p=1,2,3',*counts[1:])

if __name__=='__main__':
    if not __debug__: raise ValueError('enable assertions')
    example()
    diagnostic()

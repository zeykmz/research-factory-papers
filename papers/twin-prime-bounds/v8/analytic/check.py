"""Small exact checks of the scale intervals in placement.md. No numerical integration."""
from functools import lru_cache

def lists(J, prev=None, mass=0, t=()):
    yield t
    for b in range(1,min((J-mass)//2,prev or J)+1):
        yield from lists(J,b,mass+b,t+(b,))

@lru_cache(maxsize=None)
def assignments(t):
    if not t: return frozenset([(0,0,0)])
    prev=assignments(t[:-1]); b=t[-1]
    return frozenset(new for x,y,z in prev for new in ((x+b,y,z),(x,y+b,z),(x,y,z+b)))

def union(intervals):
    out=[]
    for lo,hi in sorted(intervals):
        if hi<lo: continue
        if out and lo<=out[-1][1]:
            out[-1]=(out[-1][0],max(out[-1][1],hi))
        else: out.append((lo,hi))
    return out

def direct(t,J,L,U):
    # Choose B as small as allowed by the actual second load.
    return union((x,J-z-max(L,y)) for x,y,z in assignments(t) if y<=U)

def reduced(t,J,L,U):
    sub=tuple(b for b in t if b>U-L)
    return union((x,J-L-z) for x,y,z in assignments(sub) if y<=U)

def run(limit=13):
    n=f=s=0
    for J in range(1,limit+1):
        for t in lists(J):
            n+=1
            for U in range(J+1):
                for L in range(U+1):
                    a=direct(t,J,L,U)
                    b=reduced(t,J,L,U)
                    assert a==b,(J,t,L,U,a,b)
                    f+=1
            if all(sum(t[:i])+3*t[i]<=J for i in range(0,len(t),2)):
                assert direct(tuple(9*b for b in t),9*J,3*J,4*J)==[(0,6*J)]
                s+=1
    return n,f,s

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Run with assertions enabled")
    print('Square lists, scale-set equalities, upper lists')
    print(*run())

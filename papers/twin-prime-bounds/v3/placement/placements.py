"""Try all ordinary square prefixes on a small lattice, with every choice of selected positions."""
from collections import Counter
from functools import lru_cache
from itertools import product

def test(L):
    counts=Counter()
    for J in range(L//2+1,(5*L-1)//8+1):
        @lru_cache(None)
        def pack(cap1,cap2,x):
            if not x:return 1
            if x[0]<=cap1:return pack(cap1-x[0],cap2,x[1:])
            if x[0]<=cap2:return pack(cap1,cap2-x[0],x[1:])
            return 0
        def prefixes(x=()):
            yield x
            limit=min(x[-1] if x else J,(J-sum(x))//2)
            for p in range(1,limit+1):yield from prefixes(x+(p,))
        # Full ordered tuple ranges over all lengths. Each split into prescribed and
        # remaining positions is represented by requiring the mask to stop at j.
        for x in prefixes():
            if not x:continue
            count=len(x)
            for flags in product((False,True),repeat=count):
                A=sum(p for p,f in zip(x,flags) if f)
                if A<=2*J-L or 3*A>=2*(L-J):continue
                first=count-flags[::-1].index(True)
                comp=[(r,p) for r,p in enumerate(x) if not flags[r]]
                for j in range(first,count+1):
                    b=[p for r,p in comp if r<j]
                    M=max((sum(b[:k])+2*t for k,t in enumerate(b)),default=0)
                    if J+M>=L:break
                    counts["prefix"]+=1
                    if A+M>=J:counts["outside_old"]+=1
                    for a in range(1,L//3+1):
                        if a>J-A:
                            B,C=J-a,0
                            assert pack(a,B,x)
                            typ='two'
                        else:
                            B,C=A,J-A-a
                            R=S=0
                            for k,p in comp[:len(b)]:
                                if R+p<=a:R+=p
                                elif S+p<=C:S+=p
                                else:
                                    C=S+p
                                    B=J-a-C
                                    earlier=sum(x[:k])-S-R
                                    assert B>=earlier and pack(a-R,B-earlier,x[k+1:])
                                    typ='repair'
                                    break
                            else:
                                assert pack(a-R,C-S,x[j:])
                                typ='direct'
                        assert min(a,B,C)>=0 and a+B+C==J
                        assert 2*a+B+2*C<L and 2*a+5*B+2*C<2*L
                        counts[typ]+=1
    assert counts['repair']>0 and counts['outside_old']>0
    print(L,*[counts[s] for s in ('prefix','outside_old','two','direct','repair')],flush=True)
if __name__=='__main__':test(24)

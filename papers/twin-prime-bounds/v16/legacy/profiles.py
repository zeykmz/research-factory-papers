"""Independent positive-volume profile audit. Python 3.10+, one process."""
from bisect import bisect_right
from collections import Counter
from functools import cache
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
from math import factorial, prod
from pathlib import Path
import sys

# Supply either a parent of sibling v4...v15 directories or the v15 archive root.
_default=Path(__file__).resolve().parents[1]/'prior'
if not (_default/'side').is_dir(): _default=Path(__file__).resolve().parents[2]
ROOT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else _default
def path(v,p):
    base=ROOT/f'v{v}' if (ROOT/'v9').is_dir() else ROOT.joinpath(*(['prior']*(15-v)))
    return base/p
def text(v,p):return path(v,p).read_text().splitlines()
def rows(v,p,n=0):return [tuple(map(int,s.split())) for s in text(v,p)[n:]]
def ceil(x):return -((-x)//1)
D=100000
def array(v):
    tab=rows(v,'triple/coefficients.txt' if v==9 else 'coefficients.txt')
    out={(i,j,k):q for i,j,k,q in tab}
    assert all(0<=k<=j<=i<(4 if v==9 else 20) and 0<=q<=D for (i,j,k),q in out.items())
    assert len(out)==len(tab)
    return out

@cache
def section(widths,h):
    # Translate the section to the origin. Multiply (1-z^w) factors
    # and convolve the coefficient list with s^(r-1) for s>=1.
    assert 0<h<sum(widths)
    h=min(h,sum(widths)-h)
    a=[1]+[0]*(h-1)
    for w in widths:
        for t in range(h-1,w-1,-1):
            a[t]-=a[t-w]
    return sum(c*(h-i)**(len(widths)-1) for i,c in enumerate(a))

@cache
def refinements(blocks):
    # Count sorted integer offsets for each repeated class via a direct
    # recurrence over possible offsets, with maximum offset considered last.
    p=[1]
    for w,m in blocks:
        r=[[1]]+[[0]*((w-1)*j+1) for j in range(1,m+1)]
        for delta in range(w):
            for j in range(1,m+1):
                for k,a in enumerate(r[j-1]):
                    r[j][delta+k]+=a
        q=[0]*(len(p)+len(r[m])-1)
        for i,x in enumerate(p):
            for j,y in enumerate(r[m]):
                q[i+j]+=x*y
        p=q
    return p

def sweep(fine):
    (d,),*pairs=rows(9,'weights.txt')
    assert d==D and pairs[-2:]==[(282,0),(1000,0)]
    edges=[l for l,w in pairs]; weights=[w for l,w in pairs]
    if fine:
        weights=[weights[i//5] for i in range(20)]+weights[4:]
        edges=list(range(120,140))+edges[4:]
    v=11 if fine else 9
    coeff=array(v)
    small=20 if fine else 4
    assert edges[small]==140
    n=len(edges)-1
    assert edges[:small]==list(range(120,140,20//small))
    steps=[b-a for a,b in zip(edges,edges[1:])]
    gain=[[max(0,a+b-d) for b in weights] for a in weights]
    trip=[[[coeff.get((i,j,k),0) for k in range(j+1)] for j in range(i+1)] for i in range(small)]
    paid=Counter(); charged=Counter(); counts=Counter(); deficit=Counter(); periods=Counter()
    maximum=(0,())
    old_and_extra=0
    def visit(idxs,lo,hi,R,P,m,need):
        # idxs is sorted. Add a label, inserting each pair and triple of
        # positions when its last position is appended. No negative-R pruning.
        nonlocal maximum,old_and_extra
        start=idxs[-1] if idxs else 0
        if need==1:
            start=max(start,bisect_right(edges,1000-hi)-1)
        stop=n if (not fine or m>=3) else small
        for i in range(start,stop):
            if lo+need*edges[i]>=1000:break
            z=R-weights[i]
            for j in idxs:z+=gain[i][j]
            u=P
            if i<small:
                for j,x in enumerate(idxs):
                    for k in range(j): u+=trip[i][x][idxs[k]]
            b=m+(i<small)
            if need>1:
                visit(idxs+(i,),lo+edges[i],hi+edges[i+1],z,u,b,need-1)
                continue
            assert lo+edges[i]<1000<hi+edges[i+1]
            r=len(idxs)+1
            e=max(0,u-max(0,z))
            counts[r,b]+=1
            if z<0:
                deficit[r]+=1
                if -z>maximum[0]: maximum=(-z,tuple(edges[x] for x in idxs+(i,)))
                if not fine:
                    f=Counter(idxs+(i,))
                    poly=refinements(tuple(sorted((steps[k],j) for k,j in f.items())))
                    for j in range(1,r):
                        offset=1000-lo-edges[i]-j
                        if 0<=offset<len(poly):periods[r,j]+=poly[offset]
            if not e:continue
            old_and_extra+=(z<0)
            assert z+max(-z,0)-u+e>=0
            charged[r,b]+=1
            a=idxs+(i,)
            h=1000-lo-edges[i]
            pot=section(tuple(sorted(steps[k] for k in a)),h)
            assert pot>0
            bottom=prod(factorial(q) for q in Counter(a).values())*prod(edges[k] for k in a)
            if fine: # Ratio L/(L+h) applied once, where L=edges[i].
                bottom=bottom//edges[i]*(edges[i]+h)
            paid[r]+=Fr(1000*e*pot,d*factorial(r-1)*bottom)
    for r in range(3,9):
        visit((),0,0,d,0,0,r)
    print('v',v,'ordered interior sections',sum(counts.values()),'charged',sorted(charged.items()),'old plus new',old_and_extra)
    if fine:
        assert sum(counts.values())==3918989
        for line in text(11,'mass/counts.txt'):
            if line.startswith('slices '):
                r,m,a,b=map(int,line.split()[1:])
                assert (counts[r,m],charged[r,m])==(a,b)
        stored={int(s.split()[1]):Fr(s.split()[2]) for s in text(11,'mass/ratio.txt') if s.startswith('mass ')}
    else:
        print('base negative profiles',sorted(deficit.items()),'largest deficit and one support',maximum)
        assert deficit==Counter({4:29560,5:45796})
        assert [(r,*(periods[r,j] for j in range(1,r)),sum(periods[r,j] for j in range(1,r))) for r in (4,5)]==rows(9,'sections.txt')
        print('base refined counts',rows(9,'sections.txt'))
        stored={int(s.split()[0]):Fr(s.split()[-1]) for s in text(9,'triple/result.txt') if 'upper mass' in s}
    assert stored==paid
    bill=ceil(sum(paid.values())*Fr(10**19,3))
    print('v',v,'exterior payment',bill)
    return bill

def gross(v):
    small=4 if v==9 else 20
    bins=array(v)
    # Twice the active margin in thousandths at the low corner.
    def margin(t):
        a=[120+i*(20//small) for i in t]; s=sum(a)
        return max(min(1000+s-x,2000-3*(s-x))-2*s-480 for x in a)
    positive={a[::-1] for a in combinations_with_replacement(range(small),3) if margin(a)>0}
    ft=rows(11,'integral/coarse.txt' if v==9 else 'integral/fine.txt')
    assert len(positive)==len(ft) and {r[:3] for r in ft}==positive
    assert set(bins)<=positive
    assert all(0<r[4]<r[5] for r in ft)
    if v==9:
        grid=rows(9,'triple/t60000.txt')
        q={tuple(t[:3]):t[-1] for t in grid}
        assert len(q)==len(grid) and set(q)==positive
        assert all(0<q[t[:3]]*10**6<=t[4] for t in ft)
        lo=sum(q[key]*c for key,c in bins.items())//D
    else:
        lo=sum(row[4]*bins.get(row[:3],0) for row in ft)//(D*10**6)
        hi=ceil(Fr(sum(row[5]*bins.get(row[:3],0) for row in ft),D*10**6))
        assert hi==lo+1
    print('v',v,'active integral bins',len(positive),'positive coefficients',sum(x>0 for x in bins.values()),'gross',lo)
    return lo

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    for v,expected in [(9,31346427829518),(11,37914582991876)]:
        result=gross(v)-sweep(v==11)
        assert result==expected
        print('v',v,'net deduction',result,flush=True)

"""Exact upper price of the additional exterior payment for a 20-bin triple weight.
Input lines are i j k C in descending index order, with integer C in units 10^-5.
The v9 single and pair weights are kept fixed. Python 3.10+, standard library only.
"""
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement as bags
from math import comb, factorial, lcm, prod
from pathlib import Path
import argparse

D=100000
here=Path(__file__).resolve().parent

def find_v9():
    for p in (here,*here.parents):
        for v in (p/'prior/prior',p/'prior',p/'v9',p):
            f=v/'triple/coefficients.txt'
            if f.is_file() and (v/'weights.txt').is_file() and (v/'triple/result.txt').is_file():
                if all(int(r.split()[0])<4 for r in f.read_text().splitlines() if r.strip()):return v
    raise FileNotFoundError('Specify --v9 PATH or --weights FILE')

def read_coefficients(src,n=20):
    table={}
    for line in Path(src).read_text().splitlines():
        if not line.strip():continue
        i,j,k,c=map(int,line.split())
        if not (0<=k<=j<=i<n and c>=0 and (i,j,k) not in table):
            raise ValueError(f'invalid or duplicate triple: {line}')
        table[i,j,k]=c
    return table

def expanded(v9):
    original=read_coefficients(v9/'triple/coefficients.txt',4)
    return {(i,j,k):c for k,j,i in bags(range(20),3)
            if (c:=original.get((i//5,j//5,k//5),0))>0}

def weights(file):
    d,*raw=map(int,Path(file).read_text().split())
    left=raw[::2]
    values=raw[1:-2:2]
    assert d==D and left[:5]==[120,125,130,135,140] and left[-1]==1000
    assert len(left)==len(values)+1 and len(raw)==2*len(left) and raw[-1]==0
    assert all(x<y for x,y in zip(left,left[1:])) and all(0<=w<=D for w in values)
    return left,values

@cache
def volume(m,widths,h):
    """Integer section numerator by inclusion and exclusion on the simplex."""
    r=m+len(widths)
    if not 0<h<m+sum(widths):return 0
    # Combine the m small unit intervals by the binomial theorem.
    f=[(-1)**j*comb(m,j) for j in range(m+1)]
    for w in widths:
        if w>=h:continue
        f.extend([0]*min(w,max(0,h-len(f))))
        for j in range(len(f)-1,w-1,-1):f[j]-=f[j-w]
    v=sum(c*(h-i)**(r-1) for i,c in enumerate(f) if i<h)
    assert v>0
    return v

def outer_profiles(g,left,values):
    """Coarse profiles meeting the closed section. Exterior labels descend."""
    m=len(g)
    ar=tuple(values[k] for k in g)
    R=D-sum(ar)+sum(max(0,a+b-D) for a,b in combinations(ar,2))
    low=sum(left[i] for i in g)
    if low>1000:return
    def visit(tail,r,top,lo,hi,margin):
        k=r-m-len(tail)
        if k==0:
            if lo<=1000<=hi:yield r,tail,lo,hi,max(0,margin)
            return
        for t in range(top,3,-1):
            if hi+k*left[t+1]<1000:break
            if lo+left[t]+140*(k-1)>1000:continue
            a=values[t]
            cost=margin-a+sum(max(0,a+b-D) for b in ar)+sum(max(0,a+values[b]-D) for b in tail)
            yield from visit(tail+(t,),r,t,lo+left[t],hi+left[t+1],cost)
    for r in range(m,9):
        yield from visit((),r,len(values)-1,low,low+5*m,R)

def fine_payment(g,C,minsum,maxsum,threshold,J,coarse):
    """Within one coarse profile sort credits by total fine offset and payment."""
    m=len(g)
    groups=defaultdict(list)
    positions=[5*t for t in g]
    suffix=[sum(positions[i:]) for i in range(m+1)]
    count=0
    def rec(idx,s,p,den,repeat):
        nonlocal count
        at=len(idx)
        if s+suffix[at]>maxsum or s+suffix[at]+4*(m-at)<minsum:return
        if at==m:
            count+=1
            if p>threshold:
                assert J%den==0
                groups[s,120+idx[-1]].append((p,J//den))
            return
        first=positions[at]
        for i in range(max(first,idx[-1] if idx else 0),first+5):
            nxt=p
            for j,a in enumerate(idx):
                for b in idx[:j]:nxt+=C[i,a,b]
            run=repeat+1 if idx and i==idx[-1] else 1
            rec(idx+(i,),s+i,nxt,den*run*(120+(first if coarse else i)),run)
    rec((),0,0,1,0)
    out={}
    for s,pairs in groups.items():
        pairs.sort()
        x=[];a=[0];b=[0]
        for p,w in pairs:
            x.append(p);a.append(a[-1]+w);b.append(b[-1]+w*p)
        out[s]=(x,a,b)
    return out,count

def verify(C,weight_file,coarse=False,verbose=True,ratio=False):
    """Return (ceiling at 10^18, exact rational masses by r)."""
    left,values=weights(weight_file)
    assert all(0<=k<=j<=i<20 and type(c) is int and c>=0 for (i,j,k),c in C.items())
    triples=Counter(C)
    maximum=Counter()
    for (i,j,k),c in C.items():
        key=(i//5,j//5,k//5)
        maximum[key]=max(maximum[key],c)
    small_lcm=lcm(*range(120,140))
    outer_lcm=lcm(*left[4:-1])
    # Common denominators for inverse endpoint products and run factorials.
    small=[factorial(i)*small_lcm**i for i in range(9)]
    outer=[factorial(i)*outer_lcm**i for i in range(9)]
    unit=lcm(*range(1,1001)) if ratio else 1
    bins=Counter()
    totals=Counter()
    profiles=Counter()
    hits=Counter()
    assembled=Counter()
    for m in range(3,9):
        for g in bags(range(4),m):
            cap=sum(maximum[k,j,i] for i,j,k in combinations(g,3))
            blocks=defaultdict(lambda:[0,0])
            minsum,maxsum,threshold=10**9,-1,cap
            for r,tail,lo,hi,q in outer_profiles(g,left,values):
                profiles[r]+=1
                if cap<=q or lo>=1000 or hi<=1000:continue
                k=r-m
                widths=tuple(sorted(left[i+1]-left[i] for i in tail))
                e=1000-120*m-sum(left[i] for i in tail)
                mult=prod(factorial(v) for v in Counter(tail).values())
                denom=mult*prod(left[i] for i in tail)
                assert outer[k]%denom==0
                v=blocks[r,e,widths,q,max((left[t] for t in tail),default=0)]
                v[0]+=outer[k]//denom
                v[1]+=1
                minsum=min(minsum,e-m-sum(widths)+1)
                maxsum=max(maxsum,e-1)
                threshold=min(threshold,q)
            if not blocks:continue
            bins[m]+=1
            groups,num=fine_payment(g,triples,minsum,maxsum,threshold,small[m],coarse)
            assembled[m]+=num
            for (r,e,widths,q,exmax),(mult,nprof) in blocks.items():
                for (s,inmax),(x,a,b) in groups.items():
                    h=e-s
                    if not 0<h<m+sum(widths):continue
                    t=bisect_right(x,q)
                    if t==len(x):continue
                    excess=b[-1]-b[t]-q*(a[-1]-a[t])
                    assert excess>0
                    L=max(inmax,exmax)
                    factor=1
                    if ratio:
                        assert not coarse and L+h<=1000 and unit%(L+h)==0
                        factor=(unit//(L+h))*L
                    totals[r,m]+=mult*volume(m,widths,h)*excess*factor
                    hits[r,m]+=(len(x)-t)*nprof
    assert [profiles[r] for r in range(3,9)]==[0,20,1135,39592,11422,67]
    mass=Counter()
    for (r,m),num in sorted(totals.items()):
        mass[r]+=Fraction(1000*num,D*factorial(r-1)*small[m]*outer[r-m]*unit)
    charge=-(-(sum(mass.values(),Fraction())*Fraction(10,3)*10**18)//1)
    if verbose:
        print('profiles',sum(profiles.values()),*[profiles[r] for r in range(3,9)])
        for m in sorted(bins):print('small, coarse groups, fine tuples',m,bins[m],assembled[m])
        for r,m in sorted(hits):print('positive slices',r,m,hits[r,m])
        for r in sorted(mass):print('mass',r,mass[r])
        print('charge',charge)
    return charge,dict(mass)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('file',type=Path,nargs='?',help='20-bin coefficient file')
    p.add_argument('--v9',type=Path)
    p.add_argument('--weights',type=Path)
    p.add_argument('--expand',type=Path,help='write the v9 coefficients expanded to 20 bins')
    p.add_argument('--coarse',action='store_true',help='bound small reciprocals at 5-thousandth endpoints')
    p.add_argument('--ratio',action='store_true',help='apply the section density correction')
    p.add_argument('--control',action='store_true',help='reconstruct the original v9 two rational masses')
    a=p.parse_args()
    v9=a.v9 or (find_v9() if (not a.file or not a.weights or a.control or a.expand) else None)
    path=a.weights or v9/'weights.txt'
    if a.expand:
        a.expand.write_text(''.join(f'{i} {j} {k} {c}\n' for (i,j,k),c in sorted(expanded(v9).items())))
    C=read_coefficients(a.file) if a.file else expanded(v9)
    verify(C,path,a.coarse,ratio=a.ratio)
    if a.control:
        print('v9 coarse-endpoint control')
        value,mass=verify(expanded(v9),v9/'weights.txt',True)
        ref=(v9/'triple/result.txt').read_text().splitlines()
        assert set(mass)=={7,8} and value==3917366231
        assert all(any(line.startswith(f'{r} labels') and line.endswith(' '+str(mass[r])) for line in ref) for r in (7,8))
        print('Matched v9 exact masses and price.')

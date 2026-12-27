"""Check the fifth-level inputs, every positive 200-cell payment and the output ledgers."""
from collections import Counter,defaultdict
from functools import cache
from hashlib import sha256
from itertools import combinations,product
from math import factorial,prod
from pathlib import Path
import argparse

N=200
Q=10**12
M=100000
EXPECTED={200:(363,1806044350172384),1000:(567,16314402763594651),1400:(571,18683784612649955)}
WEIGHT_HASH='5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c'

def T(a,n=N):
    return min(4*(n+a),8*n-12*a)

def H(k,n=N,unconditional=False):
    a,b,c=k[:3]
    candidates=[T(a,n),T(a+b,n),T(a+b+c,n),min(5*n-3*c,8*n-16*b)]
    if not unconditional:
        for u,v in [(a,b),(b,a)]:
            if 8*(u+c+2*v)<T(u+c,n):
                candidates.append(T(u+c,n))
    return max(candidates)

@cache
def selections(length):
    return [(indices,tuple(j for j in range(indices[-1]) if j not in indices))
            for size in range(1,length+1) for indices in combinations(range(length),size)]

def selection(k,n=N,side=1):
    best=0
    winner=None
    for chosen,others in selections(len(k)):
        low=sum(k[i] for i in chosen)
        high=low+side*len(chosen)
        comp=[k[i]+side for i in others]
        bound=0
        for i,r in enumerate(comp):
            bound=max(bound,sum(comp[:i])+2*r)
        score=min(T(low,n),T(high,n),8*(n-bound))
        if score>best:
            best,winner=score,chosen
    return best,winner

@cache
def parent(k):
    t,u,v=k
    high=(t+1,u+1,v+1)
    assert H(high)>8*(sum(high)+2*high[-1])
    options=[min(5*N-3*v,8*N-16*u)]
    for x,n,m in [(t,1,0),(t+u,2,0),(t+u+v,3,0),(t+v,2,2*u),(u+v,2,2*t)]:
        if not m or T(x)>8*(x+m):
            options.append(max(T(i) for i in range(x,x+n+1)))
    cap=max(options)
    for corner in product(*[(t,t+1) for t in k]):
        assert H(corner)<=cap
        assert H(corner)>8*(sum(corner)+2*corner[-1])
    return cap

def prices():
    lower=[0]
    upper=[0]
    a=b=0
    for i in range(1,2*M+1):
        a+=Q//(M+i)
        b+=Q//(M+i-1)+1
        lower.append(2*M*a//(2*M+i))
        upper.append(2*M*b//(2*M+i)+1)
    return lower,upper

def check_cells(data,output,weights):
    lower,upper=prices()
    seen=set()
    bins=defaultdict(int)
    counts=Counter()
    examples={}
    for r in data:
        t,u,v,l,z,base,revised,start,stop,g,payment=r
        cell=t,u,v,l,z
        assert cell not in seen and 4<=z<=l<=v<=u<=t<50 and v<24
        seen.add(cell)
        assert weights[t]+weights[u]-M==g>0
        assert t+1+4*(u+1)<=N
        assert base==parent(cell[:3])
        child,mask=selection(cell)
        assert child==revised>base and child<5*N
        s=sum(cell[:4])
        high=tuple(i+1 for i in cell)
        for i,r in enumerate(high):
            assert child>8*(sum(high[:i])+2*r)
        threshold=8*(sum(high)+2*high[-1])
        assert child>threshold
        gap=child-max(base,threshold)
        assert start==max(0,-(-(base-8*s-24*z)*M//(8*z)))<2*M
        assert stop==min(2*M,start+gap*M//(8*z+8)) and stop>start
        gain=lower[stop]-upper[start]
        assert gain>0
        rep=prod(factorial(m) for m in Counter(cell).values())
        den=rep*prod(i+1 for i in cell)*(z+1)
        assert payment==10*N*g*gain//den>0
        bins[t,u]+=payment
        counts['paid']+=1
        counts['all_distinct']+=rep==1
        counts['terminal_tied']+=z==l
        counts['fixed_winner']+=4 not in mask
        counts['clipped_start']+=start==0
        counts['clipped_end']+=stop==2*M
        if z==l and 'tie' not in examples:
            examples['tie']=(cell,rep,payment)
        if rep==1 and ('shared' not in examples or 'conditional' not in examples):
            mid=tuple(2*x+1 for x in cell)
            h=H(mid,2*N)
            if h>H(mid,2*N,True) and 'conditional' not in examples:
                examples['conditional']=(cell,h,H(mid,2*N,True))
            c4,_=selection(mid[:4],2*N,0)
            c5,_=selection(mid,2*N,0)
            if c4==c5>h and 'shared' not in examples:
                examples['shared']=(cell,h,c4,c5,payment)
    assert len(seen)==16642
    assert [(i,j,bins[i,j]) for i,j in sorted(bins)]==output
    print('Coarse cells',dict(counts))
    assert examples['shared'][:4]==((29,23,22,19,7),1968,1992,1992)
    assert examples['conditional']==((29,23,22,19,7),1968,1928)
    point=tuple(8*(2*k+1) for k in examples['shared'][0])
    assert 1968>sum(point)+2*point[-1]
    assert sum(point[:4])+point[3]<1968<1992<sum(point[:4])+3*point[3]
    assert examples['tie'][1]==12
    for name,v in examples.items():
        print('Control',name,v)

def read(path):
    return [tuple(map(int,r.split())) for r in path.read_bytes().splitlines()]

def main():
    if not __debug__:raise SystemExit('Enable Python assertions')
    here=Path(__file__).resolve().parent
    p=argparse.ArgumentParser(description=__doc__)
    default=here.parent/'base'/'weights.txt'
    p.add_argument('--weights',type=Path,default=default)
    p.add_argument('--cells',type=Path,default=here/'cells.txt')
    args=p.parse_args()
    assert sha256(args.weights.read_bytes()).hexdigest()==WEIGHT_HASH
    (den,),*rows=read(args.weights)
    w=[M]*1000
    for k,y in rows:w[k:]=[y]*(1000-k)
    assert den==M and [k for k,v in rows[:26]]==list(range(120,250,5))
    heights=w[:250:5]
    assert all(w[5*i:5*i+5]==[heights[i]]*5 for i in range(50))
    assert all(heights[i]+heights[j]<=M or i+1+4*(j+1)<=200
               for i in range(50) for j in range(i+1))
    print('Weight hash',WEIGHT_HASH)
    for n,(size,target) in EXPECTED.items():
        records=read(here/f'r{n}.txt')
        assert [r[:2] for r in records]==sorted(set(r[:2] for r in records))
        assert all(4<=j<=i<50 and c>0 and heights[i]+heights[j]>M for i,j,c in records)
        assert sum(r[-1] for r in records)==target
        if size:assert len(records)==size
        print('N, rows and units',n,len(records),target)
        if n==200:check_cells(read(args.cells),records,heights)
    print('PASS')

if __name__=='__main__':main()

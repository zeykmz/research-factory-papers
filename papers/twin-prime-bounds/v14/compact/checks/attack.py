"""Audit the cell inequalities. Python 3.11 and GCC with OpenMP.
Usage: python3 -B checks/attack.py grids/ordered.cpp
"""
from array import array
from collections import Counter
from fractions import Fraction as Fr
from functools import cache
from itertools import combinations, product
from pathlib import Path
import subprocess, sys, tempfile

N = 200
M, Q = 200000, 10**13
H = 5*N

def trace(source):
    # Record data inside the cell kernel. No selected-cube data enter the test.
    s = source.read_text().split('int main(')[0]
    def change(a,b):
        nonlocal s
        assert s.count(a) == 1, a
        s = s.replace(a,b)
    change('struct Levels {','int audit_key[7];\nstruct Levels {')
    change('int total=t+u+v;', 'audit_key[0]=t; audit_key[1]=u; audit_key[2]=v; int total=t+u+v;')
    change('Levels now=old;', 'audit_key[R]=z; Levels now=old;')
    change('I average=0, aligned=0;', 'I average=0,aligned=0,par=0,smid=0,sl=0,sh=0;')
    change('mid=max(low,mid);','mid=max(low,mid); par=parent;smid=mid;sl=low;sh=high;')
    key='I best=max(z*pair,2*(z+1)*average);'
    change(key,key+'''
        if(best>0||aligned>0) {
            audit_key[K]=z;
            for(int i=0;i<D;i++)fprintf(stderr,"%d ",audit_key[i]);
            fprintf(stderr,"%d %d %d %d %d %d %d %d %lld %lld %lld %lld %lld %lld %lld %lld\\n",
                    a,p,u,v,q.n,q.distance,left,right,(long long)first,(long long)pair,(long long)average,(long long)aligned,
                    (long long)par,(long long)sl,(long long)smid,(long long)sh);
        }
    ''')
    s+='int main(){prepare();omp_set_num_threads(1);'
    s+=''.join('Grid<%d>(200,4,24).run();'%r for r in range(4,8))
    s+='}\n'
    with tempfile.TemporaryDirectory() as td:
        src=Path(td)/'trace.cpp'
        exe=src.with_suffix('')
        src.write_text(s)
        subprocess.run(['g++','-std=c++17','-O3','-fopenmp',src,'-o',exe],check=True)
        result=subprocess.run([exe],check=True,capture_output=True)
    yield from result.stderr.splitlines()

def tables():
    upper=array('q',[0])*(12*M+1)
    lower=array('q',[0])*(12*M+1)
    a,b=4*Q*M,0
    for i in range(M,12*M+1):
        p=i-M
        if i>3*M:a+=lower[p-1]+lower[p]
        if i>2*M:b+=upper[p-1]+upper[p]
        upper[i]=a//(2*i)
        lower[i]=b//(2*i)
    for i in range(M,12*M+1):upper[i]*=-1
    return upper,lower

def T(x,n=N):
    return min(4*(n+x),8*n-12*x)

@cache
def masks(d):
    out=[]
    for length in range(1,d):
        for pos in combinations(range(d-1),length):
            chosen=pos+(d-1,)
            if d==4 and chosen in ((2,3),(0,1,2,3)):continue
            out.append((chosen,tuple(i for i in range(d-1) if i not in pos)))
    return out

def admissible(x,k,others,n=N):
    threshold=T(x,n)-8*x
    if threshold<=0:return False
    used=0
    for p in others:
        if 8*(used+2*k[p])>=threshold:return False
        used+=k[p]
    return True

def root(k,n=N):
    t,u,v=k[:3]
    a=[T(t,n),T(t+u,n),T(t+u+v,n),min(5*n-3*v,8*n-16*u)]
    if T(t+v,n)>8*(t+v+2*u):a.append(T(t+v,n))
    if T(u+v,n)>8*(u+v+2*t):a.append(T(u+v,n))
    return max(a)

def new_levels(k,n=N):
    best=0
    for selected,others in masks(len(k)):
        x=sum(k[t] for t in selected)
        if admissible(x,k,others,n):best=max(best,T(x,n))
    return best

def full(k,n=N):
    return max([root(k,n)]+[new_levels(k[:r],n) for r in range(4,len(k)+1)])

@cache
def envelopes(k):
    t,u,v=k[:3]
    opts=[(t,1),(t+u,2),(t+u+v,3)]
    if T(t+v)>8*(t+v+2*u):opts.append((t+v,2))
    if T(u+v)>8*(u+v+2*t):opts.append((u+v,2))
    high=tuple(x+1 for x in k)
    assert root(high)>8*(sum(high[:3])+2*high[2])
    if len(k)>=5:assert full(high[:5])>8*(sum(high[:5])+2*high[4])
    for d in range(4,len(k)+1):
        for pos,others in masks(d):
            x=sum(k[i] for i in pos)
            if admissible(x,k,others):opts.append((x,len(pos)))
    # For each level maximize its untested formula on the interval and
    # evaluate twice its midpoint. Distinct-subset sums allow equal maxima.
    upper=[min(H,4*(N+x+l),8*N-12*x) for x,l in opts]
    upper.append(min(H-3*v,8*N-16*u))
    mid=[T(2*x+l,2*N) for x,l in opts]
    mid.append(min(2*H-3*(2*v+1),16*N-16*(2*u+1)))
    return max(upper),max(max(mid),sum(sorted(upper)[-2:]))

def choices(k,p):
    large=tuple(x+1 for x in k)
    options=[]
    for positions,others in masks(len(k)):
        x=sum(k[i] for i in positions)
        n=len(positions)
        if not admissible(x+n,large,others):continue
        mid=T(2*x+n,2*N)
        if mid<=p:continue
        b,e=T(x),T(x+n)
        options.append((min(b,e),b+e,b+e+mid,n,x))
    a=max(y[0] for y in options)
    r=max(y[1] for y in options)
    _,_,_,n,x=max(options,key=lambda y:(y[2],-y[3],-y[4]))
    return a,r,n,x

def ceil(x,y):
    return -(-x//y)

def reconstruct(k):
    d=len(k)
    z=k[-1]
    h,p=envelopes(k[:-1])
    if len(set(k[:-1]))!=d-1:p=2*h
    a,r,n,x=choices(k,p)
    b=d%2+1
    ph=tables0[b-1]
    s=sum(k[:-1])
    K=d-1
    ref=p
    baseline=h
    if b==2:
        lowBarrier=8*(s+3*z)
        highBarrier=8*(s+K+3*(z+1))
        baseline=max(h,highBarrier)
        ref=max(p,h+highBarrier,lowBarrier+highBarrier)
    left=max(0,a-baseline)
    distinct=len(set(k))==d
    right=max(left,r-ref-left) if distinct else left
    start=max(b*M,ceil((h-8*s)*M,8*z)-M)
    def increment(l):
        assert start<12*M
        stop=min(12*M,start+l*M//(8*(z+1)))
        return max(0,ph[stop]-ph[start]-4000)
    first=increment(left)
    pair=first+increment(right)
    chord=aligned=parent=small=mid=large=0
    if distinct:
        def endpoint(w):
            raw=p-8*(2*s+K)
            return raw if b==1 else max(raw,h-8*s+24*w,48*w)
        den=32*z*(z+1)
        parent=ceil((endpoint(z)*(z+1)+endpoint(z+1)*z)*M,den)-M
        small=max(b*M,(a-8*(s+K))*M//(8*(z+1))-M)
        large=max(b*M,ceil((min(H,a+12*d)-8*s)*M,8*z)-M)
        mid=max(small,((r-8*(2*s+K))*(2*z+1)-4)*M//den-M)
        if parent<mid and large<=12*M:
            if small==large:mean=ph[small]
            else:mean=(ph[large]*(mid-small)+ph[small]*(large-mid))//(large-small)
            chord=max(0,mean-ph[parent]-4001)
        if parent<=12*M:
            total=0
            for y in (0,1,1,2):
                for w in (z,z+1):
                    raw=T(2*(x+w-z)+y*(n-1),2*N)-8*(2*s+K*y)
                    q=raw*M//(16*w)-M
                    total+=ph[max(b*M,min(12*M,q))]+min(0,q-b*M)*(2*Q//M)
            aligned=max(0,total//8-ph[parent]-4001)
    return (H-h,2*H-p,H-a,2*H-r,n,N//4-x,left,right,first,pair,chord,aligned,parent,small,mid,large)

def ordinate(b,num,den):
    # Interpolate the independently built grid for a numerical stress test.
    i,e=divmod(num*M,den)
    assert i>=b*M
    f=tables0[b-1]
    if i>=12*M:return f[12*M]
    return (f[i]*(den-e)+f[i+1]*e)//den

def point(t,den):
    h=full(t[:-1],N*den)
    c=max(h,new_levels(t,N*den))
    b=1+len(t)%2
    p=max(h,8*sum(t)+8*b*t[-1])
    q=max(c,8*sum(t)+8*b*t[-1])
    if b==1:assert h>=8*sum(t)+8*t[-1]
    v=ordinate(b,q-8*sum(t),8*t[-1])-ordinate(b,p-8*sum(t),8*t[-1])
    return h,p,q,v

def attack(k,record,counters):
    d=len(k)
    z=k[-1]
    s=sum(k[:-1])
    b=1+d%2
    a,p,u,v,n,dist,left,right,first,pair,chord,aligned,parent,small,mid,large=record
    if len(set(k))!=d:
        assert first>0 and 2*first==pair and not (chord or aligned)
        for offsets in (tuple(7-i for i in range(d)), tuple(d-i for i in range(d))):
            t=tuple(8*x+y for x,y in zip(k,offsets))
            h,pr,ch,inc=point(t,8)
            assert h<=8*(H-a) and ch-pr>=8*left and inc>=first
            counters['tie probes']+=1
        return
    hmax=H-a
    pmax=2*H-p
    clipped=max(hmax,8*(s+d-1+3*(z+1))) if b==2 else hmax
    refl=max(pmax,hmax+8*(s+d-1+3*(z+1)),8*(2*s+d-1+6*z+3)) if b==2 else pmax
    # Uniform and reciprocal midpoint grids. Each earlier coordinate has
    # offsets 1/4 and 3/4. Every point has its full reflection in the grid.
    midlevel=full(tuple(2*i+1 for i in k[:-1]),2*N)
    pairs=[]
    ptotal=Fr(0)
    ctotal=0
    for delta in product((1,3),repeat=d):
        t=tuple(4*x+y for x,y in zip(k,delta))
        h,pr,ch,gain=point(t,4)
        assert h<=4*hmax and pr<=4*clipped and ch-pr>=4*left and gain>=first
        pairs.append((h,pr,ch,gain))
        # q=(4z+m)/(4z(z+1)) and w=1/q, without approximate coordinates.
        e=4*z+delta[-1]
        q=tuple(x*e for x in t[:-1])+(16*z*(z+1),)
        h,pr,ch,gain=point(q,4*e)
        assert h<=4*e*hmax and pr<=4*e*clipped and ch-pr>=4*e*left and gain>=first
        ptotal+=Fr(pr-8*sum(q),8*q[-1])
        ctotal+=gain
        counters['midpoint probes']+=2
    assert ptotal*M<=parent*len(pairs)
    assert ctotal>=max(chord,aligned)*len(pairs)
    wrong=max(Fr(b),Fr((pmax-8*(2*s+d-1))*(2*z+1),32*z*(z+1))-1)
    if b==2 and ptotal>wrong*len(pairs):counters['late clipping failures']+=1
    for i in range(len(pairs)//2):
        h,pr,ch,gain=pairs[i]
        H1,P1,C1,gain1=pairs[-1-i]
        assert h+H1<=4*pmax and pr+P1<=4*refl
        assert ch-pr+C1-P1>=4*(left+right)
        assert gain+gain1>=pair
        if h+H1>4*midlevel:counters['midpoint-only parent failures']+=1
        counters['opposite pairs']+=1
    # If the selected chord is on the increasing arm, the harmonic
    # shift is attained exactly before clipping. Omitting it is unsafe.
    t=tuple(x+1 for x in k)
    for pos,other in masks(d):
        x=sum(k[i] for i in pos)
        n=len(pos)
        if x+n>N//4 or not admissible(x+n,t,other):continue
        if T(x)+T(x+n)!=2*H-v or T(2*x+n,2*N)<=pmax:continue
        wrong=Fr((2*H-v-8*(2*s+d-1))*(2*z+1),32*z*(z+1))-1
        actual=sum(Fr(T(2*x+n-1+2*j,2*N)-8*(2*s+d-1),16*(z+j))-1
                   for j in (0,1))/2
        assert wrong-actual==Fr(1,8*z*(z+1))
        counters['missing harmonic shift']+=1
        break

def run(stream):
    stats=Counter()
    groups={}
    for line in stream:
        record=tuple(map(int,line.split()))
        d=len(record)-16
        assert 4<=d<=7
        k=record[:d]
        data=record[d:]
        assert reconstruct(k)==data,(k,data,reconstruct(k))
        stats[d]+=1
        z=k[-1]
        first,pair,chord,aligned=data[8:12]
        cat='tie' if len(set(k))<d else 'opposite'
        if z==k[-2]:cat='terminal tie'
        if chord or aligned:cat='chord' if chord>aligned else 'diagonal'
        if chord>0 and aligned==0:cat='chord only'
        if chord==0 and aligned>0:cat='diagonal only'
        sign=bool(first)
        rank=0
        for x in k:rank=(rank*101+x)*2654435761%4294967296
        groups.setdefault((d,cat,sign),[]).append((rank,k,data))
    assert tuple(stats[d] for d in range(4,8))==(10840,32277,20375,7956)
    for d in range(4,8):
        print('Depth, positive cell records',d,stats[d])
    counts=Counter()
    n=0
    for tag,group in sorted(groups.items()):
        for _,k,data in sorted(group)[:16]:
            attack(k,data,counts)
            n+=1
    print('Stratified cells',n)
    for tag,value in sorted(counts.items()):print(tag,value)
    for tag in ('midpoint-only parent failures','late clipping failures','missing harmonic shift'):
        assert counts[tag]>0,tag
    # These intentionally false claims are tested on increasing concave hinges.
    g=lambda t:min(t,2)
    assert g(0)+g(4)<2*g(2)
    zero=lambda t:max(0,min(t-2,2))
    assert 2*zero(2)<zero(1)+zero(3)
    print('Two further negative controls rejected')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    tables0=tables()
    src=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'grids/ordered.cpp'
    run(trace(src))

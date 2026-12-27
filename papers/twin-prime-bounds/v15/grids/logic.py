"""Rebuild high-corner masks and use the exact box version of the simplex estimate."""
from pathlib import Path
from functools import lru_cache
from math import factorial,prod
import os, subprocess as sp,sys,tempfile

N=200
Q=10**13
def T(x):return min(4*(N+x),8*N-12*x)
def admissible(a,b):
    y=T(a)
    for t in b:
        if y<=8*(a+2*t):return 0
        a+=t
    return y if b or y>8*a else 0
@lru_cache(maxsize=None)
def high(k):
    if len(k)==3:
        i,j,t=k
        return max(T(i),T(i+j),T(i+j+t),min(5*N-3*t,8*N-16*j),
                   admissible(i+t,[j]),admissible(j+t,[i]))
    q=high(k[:-1])
    for u in range(1,2**(len(k)-1)):
        if len(k)==4 and u in (4,7):continue
        b=[x for j,x in enumerate(k[:-1]) if not ((u>>j)&1)]
        q=max(q,admissible(sum(k)-sum(b),b))
    return q

def inspect(code,selected,short=False):
    if not __debug__:raise SystemExit('Enable assertions')
    with tempfile.TemporaryDirectory() as p:
        tmp=Path(p)
        src=tmp/'show.cpp'
        assert code.count('cerr<<K<<" "<<s')==1
        code=code.replace("int H=parent.h, H2=", "const Mask* list=A; int H=parent.h, H2=")
        code=code.replace('cerr<<K<<" "<<s', 'for(int i=0;i<K;++i)cerr<<list[1<<i].sum<<" ";cerr<<parent.corner<<" "<<basic<<" "<<J<<" "<<K<<" "<<s')
        src.write_text(code)
        exe=tmp/'show'
        sp.run([os.environ.get('CXX','g++'),'-std=c++17','-fopenmp','-DTRACE_ADVANCED',*(['-DSHORT_FINAL'] if short else []),'-O2',src,'-o',exe],check=True)
        for d in range(4,8):
            with open(selected) as f:
                a=sp.run([exe,str(d),str(N)],stdin=f,env={**os.environ,'OMP_NUM_THREADS':'1'},check=True,text=True,capture_output=True)
            _,*cases=a.stderr.splitlines()
            strict=0
            K=d-1
            L=64**K*factorial(K+1)
            costs=[j*(j*K)**K for j in range(97)]
            for line in cases:
                *keys,H,I,J,k,s,r,B,m,y,rho,e=map(int,line.split())
                assert k==K and len(keys)==k and keys==sorted(set(keys),reverse=True) and r<keys[-1]
                ks=tuple(x+1 for x in keys)
                assert H==high(ks) and prod(ks)==B and sum(keys)==s
                assert high(ks[:3])>8*(sum(ks[:3])+2*ks[2])
                if k>=5:assert high(ks[:5])>8*(sum(ks[:5])+2*ks[4])
                assert y==2*(r+1)*(J-I) and m<=y
                assert J<=2*Q and J<=-(-Q*(5*N-H+4*K)//((4 if K%2 else 8)*r))
                v=-(-y*rho//2**32)
                j=max(range(97),key=lambda j:m*L*j-costs[j]*v)
                p=j*K*K
                q=64*(s+K)
                # Exact inclusion-exclusion on the finite box, at the same threshold.
                a=p*B
                T0=q*B
                z=[(a,1)]
                for t in ks:
                    step=T0//t
                    z.extend([(b-step,-u) for b,u in z if b>step])
                summ=sum(u*b**(K+1) for b,u in z)
                assert 0<=summ<=a**(K+1)
                strict+=summ<a**(K+1)
                assert (p*m-e*q)*factorial(K+1)*T0**K>=y*summ
            print(d,len(cases),strict,flush=True)
if __name__=='__main__':
    for short in [False,True]:inspect(Path(__file__).with_name('layer.cpp').read_text(),sys.argv[1],short)

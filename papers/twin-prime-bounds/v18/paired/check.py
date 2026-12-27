"""Check the new bounds with unbounded integers, using direct rational powers."""
from pathlib import Path
from math import factorial,isqrt,prod
import argparse, subprocess as sp, os, tempfile
from collections import Counter
from functools import cache
def gain(k,m,v,s,k0,j):
    if not j:return 0
    a=j*k*k
    d=64*(s+k)
    L=64**k*factorial(k+1)
    z=2*k0+1
    # t=a/d, exp(t) minus 1 divided by t, through the fourth term.
    lo=24*d**3+12*a*d*d+4*a*a*d+a**3
    h=24*d**3
    b=a*3*z*(z*z-1)
    t=d*(6*z*z-4)
    denom=(k+2)*d-a
    tail=denom*b**(k+1)
    penalty=(k+2)*d*b**(k+1)-denom*max(0,b-t)**(k+1)
    assert penalty>=0
    return a*(m*lo*L*tail-v*(j*k)**k*penalty*h)//(d*h*L*tail)
@cache
def scores(k):
    return [a*(a*k)**k for a in range(97)]
def price(k,h,y,s,rho,k0,j,e,x,g):
    assert 0<h<=y and 0<rho<=2**32
    v=-(-y*rho//2**32)
    L=64**k*factorial(k+1)
    # Recompute the unadjusted maximizer without binary search.
    assert j==max((a*h*L-v*b,a) for a,b in enumerate(scores(k)))[1]
    a=j*k*k
    d=64*(s+k)
    r=max(1,a*(k0+1))
    assert 0<=e<=a*(h*L*r**(k+1)-v*(j*k)**k*(r**(k+1)-max(0,r-d)**(k+1)))//(d*L*r**(k+1))
    assert 10*e<=k*h
    b=(h*k-e)**k
    target=h*((h*k)**k-b)//b
    assert e+(k+1)*e*e//(2*k*h)<=x<=target
    assert x<=g<=max([target]+[gain(k,h,v,s,k0,i) for i in range(j,min(j+3,97))])
    assert g<h
    return Counter(total=1,quadratic_extra=int(x>e),log_extra=int(g>x),fixed_loss=int(x<target))
def pair(k,val,*indices):
    assert len(indices)==k and list(indices)==sorted(set(indices),reverse=True)
    d=[2*t+1 for t in indices]
    scale=10**8
    ceil_sqrt=lambda z:isqrt(z-1)+1
    t1=ceil_sqrt(sum(-(-scale**2//(3*a*a)) for a in d))
    t2=ceil_sqrt(sum(-(-scale**2//(4*a*a)) for a in d))-sum(scale//(6*a*(a+1)) for a in d)
    old=scale-t1
    refined=scale-t2+t2**2*(3*scale-t2)//(6*scale**2)
    assert 0<=t2<t1 and old<refined
    n=prod(a+1 for a in d)
    den=prod(d)
    assert scale<=val<=max(scale,n*refined//den)
    return Counter(pair_table=1,enhanced_pairs=int(val>n*old//den))
def check(d,log):
    first,*lines=log.splitlines()
    assert first=='200 63 3490 146'
    counts=Counter()
    for s in lines:
        t=s.split()
        assert t[0] in ('M','T') and int(t[1])==d-1
        counts.update((price if t[0]=='M' else pair)(*map(int,t[1:])))
    return counts

def main():
    if not __debug__:raise SystemExit('Enable assertions')
    here=Path(__file__).resolve().parent
    default=here.parent.parent/'v6'/'third'/'selected.txt'
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--selected',type=Path,default=default)
    p.add_argument('--ordinary-only',action='store_true')
    arg=p.parse_args()
    with tempfile.TemporaryDirectory(dir=here) as tmp:
        exe=Path(tmp)/'lift'
        env={**os.environ,'OMP_NUM_THREADS':'1','OMP_THREAD_LIMIT':'1','TMPDIR':tmp}
        for tag,flags in [('test',[]),('small',['-DSHORT_FINAL'])]:
            if tag=='small' and arg.ordinary_only:continue
            sp.run([os.environ.get('CXX','g++'),'-std=c++17','-O2','-DREPORT_TEST','-fsanitize=undefined','-fno-sanitize-recover=all','-fopenmp',*flags,here/'lift.cpp','-o',exe],check=True,env=env)
            total=Counter()
            for d in range(4,8):
                with arg.selected.open() as f:
                    proc=sp.run([exe,str(d),'200'],stdin=f,env=env,check=True,capture_output=True,text=True)
                assert proc.stdout==(here/f'{tag}{d}.txt').read_text()
                q=check(d,proc.stderr)
                print(tag,d,dict(q),flush=True)
                total.update(q)
            print(tag,'total',dict(total))
            if tag=='test':
                assert total==Counter(total=76018,quadratic_extra=76018,log_extra=75796,fixed_loss=0,pair_table=21526,enhanced_pairs=21526)
    print('PASS')
if __name__=='__main__':main()

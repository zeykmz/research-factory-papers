"""Heuristic discovery only. The two enclosure programs check the fixed result."""
from flint import arb,acb,ctx,arb_mat
from math import factorial, comb
from functools import lru_cache
import sys
@lru_cache(None)
def choices(R):
    return [(sum(a for j,a in enumerate(R) if u>>j&1),tuple(a for j,a in enumerate(R) if not(u>>j&1))) for u in range(1<<len(R))]

ctx.prec=320
q=8
def moments(b,D=36,a=4,h=16,n=3200):
    ts=[arb(0) for _ in range(D*q+1)]
    c=b+arb.const_euler()
    for j in range(n+1):
        z=acb(a,arb(j)/h)
        r=1/z.root(q)
        w=(z*(z.log()+c)).exp()/z
        if j==0:w/=2
        for i in range(D*q+1):ts[i]+=w.real; w*=r
    return [u/(arb.pi()*h) for u in ts]
@lru_cache(None)
def f(i):return (arb(i)/q+1).gamma()
@lru_cache(None)
def marked(R):
    if not R:return {0:1}
    d={}
    for a,S in choices(R[1:]):
        r=a+R[0]
        for l,c in marked(S).items(): d[l+r-q]=d.get(l+r-q,0)+c*f(r-2*q)
    return d
H=[(arb(j)/q+1).digamma()+arb.const_euler() for j in range(60*q)]
def entry(X,Y,E,b):
    i,R=X;j,S=Y
    m=i+j
    den=num=arb(0)
    for l,c in marked(tuple(sorted(R+S))).items():
        p=m+l; w=c*f(m)
        den+=w*E[p]
        num+=w*((2*H[m]-H[i]-H[j]+b+2)*E[p]-arb(2*(p+q))/q*E[p+q])
    for ii,P,Q in [(i,R,S),(j,S,R)]:
        for a,T in choices(P)[1:]:
            w=f(m+a)*f(a-q)*f(ii)/f(ii+a)
            for l,c in marked(tuple(sorted(T+Q))).items():
                num+=c*w*E[m+a+l]
    return den,num
def mats(B,E,b):
    d=len(B)
    M=[[None]*d for _ in B]
    N=[[None]*d for _ in B]
    for i,X in enumerate(B):
        for j in range(i+1):
            m,n=entry(X,B[j],E,b)
            M[i][j]=M[j][i]=m
            N[i][j]=N[j][i]=n
    return M,N
def opt(B,E,b,t='0.261',n=2):
    M,N=map(arb_mat,mats(B,E,b))
    w=arb_mat([[int(i==0)] for i in range(len(B))])
    P=N+arb(t)*M
    for i in range(n):
        w=P.solve(M*w)
        w/=w[0,0]
        r=(w.transpose()*N*w)[0,0]/(w.transpose()*M*w)[0,0]
    return r,w
def bas(d,e,s,slack=(0,1,3,6),pwr=None):
    if pwr is None:pwr=range(2*q,e*q+1,q)
    def gen(lo,rem,m):
        yield ()
        if m:
            for x in pwr:
                if lo<=x<=rem:
                    for rest in gen(x,rem-x,m-1):yield (x,)+rest
    return [(i,R) for R in gen(0,e*q,s) for i in list(slack)+list(range(q,d*q+1-sum(R),q)) if i+sum(R)<=d*q]

if __name__=='__main__':
    import json
    from pathlib import Path
    ctx.prec=360
    B=bas(9,8,3,(0,1,3,6),(10,13,16,20,24,32,40,48,56,64))
    b=arb('-0.259')
    E=moments(b,D=21,n=4060,h=16,a=4)
    r,w=opt(B,E,b,'0.26086',2)
    print('trial',len(B),r.str(25),flush=True)
    if not r.is_finite():raise ValueError('precision exhausted')
    coef=[[i,list(R),int((w[j,0]*10**32).mid().floor().unique_fmpz())] for j,(i,R) in enumerate(B)]
    published=Path(__file__).with_name('weights.json').read_text()
    if json.loads(published)!=coef:raise ValueError('discovery result differs')
    print('PASS rebuilt all integer coefficients')

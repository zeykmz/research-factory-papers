"""Verify a fixed variational witness. Python 3, python-flint 0.9.0.
Indices are in eighths. Coefficients in the input are in units of 10^-32.
The analytic estimates for the trapezoidal error are in the accompanying note.
"""
import json
from pathlib import Path
from functools import cache
from flint import arb as R, acb as C, ctx
ctx.prec=384
q=8
b=-R(259)/1000

def read():
    data=json.loads(Path(__file__).with_name("weights.json").read_text())
    if len(data)!=571: raise ValueError("unexpected witness size")
    out=[]
    for i,r,c in data:
        if any(type(u)!=int for u in [i,c,*r]) or i<0 or len(r)>3 or any(t<=8 for t in r) or i+sum(r)>72:
            raise ValueError("invalid trial term")
        out.append((i,tuple(r),R(c)/10**32))
    return out

def integrals():
    # Contour Re s=4, reflection of nodes with negative ordinate.
    E=[R(0) for _ in range(153)]
    for j in range(4097):
        z=C(4,R(j)/16)
        r=1/z.root(8)
        y=(z*(z.log()+b+R.const_euler())).exp()/z
        if j==0: y/=2
        for i in range(len(E)):
            E[i]+=y.real
            y*=r
    return [x/(16*R.pi())+R(0,"1e-105") for x in E]

@cache
def gamma(t):
    return (R(t)/q).gamma()
@cache
def psi(t):
    return (R(t)/q+1).digamma()
@cache
def splits(r):
    # Each index is labelled, including repeated powers.
    return [(sum(v for j,v in enumerate(r) if mask>>j&1),
             tuple(v for j,v in enumerate(r) if not(mask>>j&1)))
            for mask in range(1<<len(r))]
@cache
def partitions(r):
    # Remove the unique block containing the first index.
    if not r: return {0:R(1)}
    d={}
    for a,t in splits(r[1:]):
        h=r[0]+a-q
        for l,c in partitions(t).items():
            d[h+l]=d.get(h+l,0)+c*gamma(h)
    return d

def evaluate(B,E):
    den=num=R(0)
    for k,(i,r,ci) in enumerate(B):
        for j,s,cj in B[:k+1]:
            scale=ci*cj*(1 if (i,r)==(j,s) else 2)
            m=i+j
            h=2*psi(m)-psi(i)-psi(j)+b+2
            for l,c in partitions(tuple(sorted(r+s))).items():
                d=m+l
                w=scale*c*gamma(m+q)
                den+=w*E[d]
                num+=w*(h*E[d]-R(2*(d+q))/q*E[d+q])
            for u,p,v in ((i,r,s),(j,s,r)):
                for a,t in splits(p)[1:]:
                    w=scale*gamma(a)*gamma(u+q)*gamma(m+a+q)/gamma(u+a+q)
                    for l,c in partitions(tuple(sorted(t+v))).items():
                        num+=w*c*E[m+a+l]
    return den,num

def check(D,N):
    if not (D>0 and N+R(260853545)/1000000000*D>0):
        raise ValueError("certificate failed")
def main():
    B=read()
    if len({(i,r) for i,r,_ in B})!=len(B):raise ValueError("duplicate basis entry")
    E=integrals()
    D,N=evaluate(B,E)
    print('terms',len(B),'D',D.str(25),'N',N.str(25))
    print('N/D', (N/D).str(25),'margin', (N+D*R(260853545)/1000000000).str(20))
    check(D,N)
    # A constant trial function in the same representation must fail.
    bad=[(0,(),R(1))]
    for pair in [(R(0),R(0)), evaluate(bad,E), (D,-D*R(261)/1000)]:
        try:check(*pair)
        except ValueError:continue
        raise ValueError("negative control failed")
    print('PASS   liminf (M_k - log k) > -0.260853545   |   3 adverse controls rejected')
if __name__=='__main__':main()

"""Recalculate the 1/1000 partition by rational intervals and an independent table."""
from fractions import Fraction as Fr
from math import ceil,floor
from pathlib import Path
from collections import defaultdict
from itertools import product
root=Path(__file__).resolve().parent
def read(name):
    out={}
    for row in (root/name).read_text().splitlines():
        i,j,k,a=map(int,row.split())
        assert (i,j,k) not in out and a>=0
        out[i,j,k]=a
    return out
def verify():
    m=200000
    scale=10**13
    F=[0]*(12*m+1)
    f=[0]*(12*m+1)
    up=4*scale*m
    lo=0
    for h in range(m,12*m+1):
        if h>2*m:lo+=F[h-m-1]+F[h-m]
        if h>3*m:up+=f[h-m-1]+f[h-m]
        f[h]=lo//(2*h)
        F[h]=up//(2*h)
    N=1000
    def T(v):return min(4000+4*v,8000-12*v)
    def H(x,y,z):
        q=[T(x),T(x+y),T(x+y+z),min(5000-3*z,8000-16*y)]
        if T(x+z)>8*(x+z+2*y):q.append(T(x+z))
        if T(y+z)>8*(y+z+2*x):q.append(T(y+z))
        return max(q)
    def V(x,y,z):return min(T(x+z),8000-16*y)
    def upper(x,y,z):
        h=max(4*(1001+x),min(5000-3*z,8000-16*y))
        for start,n,unselected in [(x+y,2,0),(x+y+z,3,0),(x+z,2,2*y),(y+z,2,2*x)]:
            if unselected and T(start)<=8*(start+unselected):continue
            h=max(h,min(4*(1000+start+n),8000-12*start,5000))
        return h
    def w(x):return 4+(x<180)+(x<155)+(x<125)
    data=defaultdict(int)
    for k in range(35,110):
        for j in range(100,200):
            if j<=k:continue
            for i in range(max(160,j),min(200,976-4*j)):
                if H(i+1,j+1,k+1)<=8*(i+j+3*k+5):continue
                if max(V(i,j,k),V(j,i,k))<=H(i,j,k):continue
                P=upper(i,j,k)
                boxes=list(product(*[(a,a+1) for a in (i,j,k)]))
                C=max(min(V(x,y,z) for x,y,z in boxes),min(V(y,x,z) for x,y,z in boxes))
                if C<=P:continue
                a=ceil(Fr(P-8*(i+j+k),8*k)*m)
                b=min(12*m,a+floor(Fr(C-P,8*k+8)*m))
                if a>=b:continue
                d=max(0,f[b]-f[a]-4000)
                numerator=Fr(d,scale)*(w(i)+w(j)-7)*N*10**18
                amount=numerator/(7*(i+1)*(j+1)*k*(k+1)*(1+(i==j)))
                if int(amount)>0:data[i//5,j//5,k//5]+=int(amount)
    assert data==read('in1000.txt')
    print('matched grouped active grid',N,len(data),sum(data.values()))
if __name__=='__main__':verify()

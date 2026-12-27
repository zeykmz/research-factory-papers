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
    def bridge(x,y,z):return min(T(y+z),8000-8*(x+y),5000-3*(x-y))
    def upper(x,y,z):
        h=max(4*(1001+x),min(5000-3*z,8000-16*y))
        for start,n,unselected in [(x+y,2,0),(x+y+z,3,0),(x+z,2,2*y),(y+z,2,2*x)]:
            if unselected and T(start)<=8*(start+unselected):continue
            h=max(h,min(4*(1000+start+n),8000-12*start,5000))
        return h
    def w(x):return 3+(x<200)+(x<180)+(x<155)+(x<125)
    def first(i,j,k):
        lo=min(T(j+k),T(j+k+2))
        a=min(lo,8000-16*(j+1),5000-3*(i+1-j))
        b=min(lo,8000-8*(i+j+2),floor(Fr(8*(7000+6*j),13)))
        return max(a,b)
    def second(i,j,k):
        # Independent gap bounds from all 8 corners, without loop pruning.
        def sums(t,u,v):
            return (0,v,u,min(t,u+v),max(t,u+v),t+v,t+u,t+u+v,1000)
        corners=[sums(*a) for a in product((i,i+1),(j,j+1),(k,k+1))]
        A,B=corners[0],corners[-1]
        D=[max(x[l+1]-x[l] for x in corners) for l in range(8)]
        return min(5000,8000-16*(j+1),min(max(5000-3*D[l],5000-3*D[r],
                   (56000+24*(A[l]+A[r]))//13,8000-8*(B[l+1]+B[r+1]))
                   for l in range(8) for r in range(8)))
    def delayed(i,j,k,J):
        L=6*J-23999
        U=15999-2*J
        R,S=3*J-U,3*J-L
        intervals=[]
        for roles in product(range(3),repeat=3):
            bot=[0]*3
            top=[0]*3
            for t,r in zip((i,j,k),roles):
                bot[r]+=24*t
                top[r]+=24*(t+1)
            x,y,z=bot
            X,Y,Z=top
            limit=min(S-Z,3*J-Y-Z)
            if Y>U or X>limit:continue
            for p in range(4):
                w=p*(U-L)
                v=p*24*(k+1)
                if y>=L-w and Y<=U-v:intervals.append((X,limit))
                intervals.append((max(X,R-z-w),min(limit,S-Z-v)))
                intervals.append((X+v,min(limit,x+w+U-L)))
        end=0
        for l,r in sorted(intervals):
            if l>end:return False
            end=max(end,r)
            if end>=8000:return True
        return False
    def wedge(i,j,k,R):
        if R>=4999 or not delayed(i,j,k,R+1):return R
        l,r=R+1,5000
        while r-l>1:
            m0=(l+r)//2
            if delayed(i,j,k,m0):l=m0
            else:r=m0
        return l
    data=defaultdict(int)
    for k in range(35,110):
        for j in range(100,200):
            if j<=k:continue
            for i in range(max(160,j),min(200,976-4*j)):
                if H(i+1,j+1,k+1)<=8*(i+j+3*k+5):continue

                P=upper(i,j,k)
                boxes=list(product(*[(a,a+1) for a in (i,j,k)]))
                C=max(min(bridge(x,y,z) for x,y,z in boxes),min(V(x,y,z) for x,y,z in boxes),min(V(y,x,z) for x,y,z in boxes))
                C=max(C,first(i,j,k),second(i,j,k))
                if C<=P:continue
                a=ceil(Fr(P-8*(i+j+k),8*k)*m)
                b=min(12*m,a+floor(Fr(C-P,8*k+8)*m))
                if a>=b:continue
                d=max(0,f[b]-f[a]-4000)
                numerator=Fr(d,scale)*(w(i)+w(j)-7)*N*10**18
                amount=numerator/(7*(i+1)*(j+1)*k*(k+1)*(1+(i==j)))
                if int(amount)>0:data[i//5,j//5,k//5]+=int(amount)
    assert data==read('active1000.txt')
    print('matched grouped active grid',N,len(data),sum(data.values()))
    def previous(x,y,z):
        return min(4000+4*(x+z+2),8000-12*(x+z),8000-16*y)
    recorded=(root/'inactive.txt').read_text().splitlines()
    for side,(left,right) in enumerate(((185,200),(200,220))):
        total=count=0
        for i in range(left,right):
            for j in range(150,i+1):
                g=w(i)+w(j)-7
                if i+4*j+5>980 or g<=0:continue
                for k in range(50,100):
                    if H(i,j,k)>8*(i+j+3*k):continue
                    low=first(i,j,k)
                    P=max(previous(i,j,k),previous(j,i,k))
                    R=max(P,8*(i+j+3*k+5))
                    if low<=R:continue
                    a=ceil(max(Fr(P-8*(i+j+k),8*k),2)*m)
                    b=min(12*m,a+floor(Fr(low-R,8*(k+1))*m))
                    if a>=b:continue
                    d=f[b]-f[a]-4000
                    if d<=0:continue
                    count+=1
                    total+=int(Fr(d,scale)*g*N*10**18/(7*(i+1)*(j+1)*k*(k+1)*(1+(i==j))))
        assert recorded[side]==f'{N} {side} {count} {total}'
        print('matched inactive grid',N,side,count,total)
    recorded=(root/'wedge.txt').read_text().splitlines()
    for side,(left,right) in enumerate(((180,200),(200,230))):
        total=count=0
        for i in range(left,right):
            for j in range(95,150):
                g=w(i)+w(j)-7
                if i+4*j+5>980 or g<=0:continue
                for k in range(60,min(j,110)):
                    if H(i,j,k)>8*(i+j+3*k):continue

                    P=max(previous(i,j,k),previous(j,i,k))
                    R=max(P,8*(i+j+3*k+5))
                    low=wedge(i,j,k,R)
                    if low<=R:continue
                    a=ceil(max(Fr(P-8*(i+j+k),8*k),2)*m)
                    b=min(12*m,a+floor(Fr(low-R,8*(k+1))*m))
                    if a>=b:continue
                    d=f[b]-f[a]-4000
                    if d<=0:continue
                    count+=1
                    total+=int(Fr(d,scale)*g*N*10**18/(7*(i+1)*(j+1)*k*(k+1)*(1+(i==j))))
        assert recorded[side]==f'{N} {side} {count} {total}'
        print('matched wedge grid',N,side,count,total)
if __name__=='__main__':verify()

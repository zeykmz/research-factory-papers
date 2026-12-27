import sys
"""Exploratory LP. No floating-point output enters a bound.
Run with NumPy and SciPy. The input comes from the v7 grid tables.
"""
from pathlib import Path
from fractions import Fraction
import math, itertools
import numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from functools import cache
from scipy.integrate import cumulative_trapezoid
from numpy.polynomial.legendre import leggauss
M=100000
S=np.arange(0,9*M+1)/M
F=np.zeros(len(S));f=F.copy()
F[M:]=2/S[M:]
for j in range(2,9):
    sl=slice(M*j,(j+1)*M+1)
    prev=slice(M*(j-1),j*M+1)
    for a,b in [(f,F),(F,f)]:
        a[sl]=(j*a[j*M]+cumulative_trapezoid(b[prev],dx=1/M,initial=0))/S[sl]
def hi(z):return np.interp(z,S,F)
def lo(z):return np.interp(z,S,f)
xg,wg=leggauss(32)
def interval(l,h):
    return l+(1+xg)*(h-l)/2,wg*(h-l)/2
def model(R):
    n=len(R)-1
    a=R[0]*.001
    empty=hi(.625/a)/a
    costs=[];labels=[];bounds=[]
    for i in range(n-1):
        t,w=interval(.001*R[i],.001*R[i+1])
        d=np.minimum(.625-t,1-2.5*t)
        costs.append(-np.sum(w/t*lo(d/a))/a/7)
        labels.append((i,));bounds.append((0,7))
        for j in range(i+1):
            if R[i+1]+2*R[j+1]>min(.5*(1000+R[i+1]),1000-1.5*R[i+1]):continue
            if min(625,1000-1.5*R[i+1])-R[i+1]-R[j+1]<R[0]:continue
            u,v=interval(.001*R[j],np.minimum(.001*R[j+1],t[:,None]))
            costs.append(np.sum((w/t)[:,None]*v/u*hi((d[:,None]-u)/a))/a/7)
            labels.append((i,j));bounds.append((0,7))
    # Fix heights and pair variables below 250 exactly.
    root=Path(__file__).resolve().parents[1]
    v8=root/'prior' if (root/'prior').is_dir() else root.parent/'v8'
    base=np.loadtxt(v8/'weights.txt',skiprows=1,dtype=int)
    def val(i):return base[base[:,0]<=R[i],1][-1]*7/100000
    for j,lab in enumerate(labels):
        if R[lab[0]]<250:
            v=val(lab[0]) if len(lab)==1 else max(0,val(lab[0])+val(lab[1])-7)
            bounds[j]=(v,v)
        elif len(lab)==2 and R[lab[1]]>=250:bounds[j]=(0,0)
        elif len(lab)==1:bounds[j]=(0,7*36977/100000)
    id={label:i for i,label in enumerate(labels)}
    N=1000
    bins=[1/(np.arange(a,b)+.5) for a,b in zip(R,R[1:])]
    @cache
    def pol(v):
        if len(v)==1:return bins[v[0]]
        return np.convolve(pol(v[:-1]),bins[v[-1]])
    @cache
    def euler(n,k):
        if n==0:return int(k==0)
        if k<0 or k>=n:return 0
        return (k+1)*euler(n-1,k)+(n-k)*euler(n-1,k-1)
    A=[]
    def comb(remaining,idx,lo,total=0):
        if remaining==0:
            yield idx
            return
        for j in range(lo,n):
            if total+remaining*R[j]>=1000:break
            yield from comb(remaining-1,idx+(j,),j,total+R[j])
    for r in range(4,6):
        for v in comb(r,(),0):
            m=N-sum(R[i] for i in v)
            if m<=0 or sum(R[i+1] for i in v)<=N:continue
            if len([i for i in v if i<n-1])<2:continue
            row={}
            for l in v:
                if l<n-1:row[id[l,]]=1+row.get(id[l,],0)
            for i,j in itertools.combinations(v,2):
                if (j,i) in id:row[id[j,i]]=row.get(id[j,i],0)-1
            if sum(a*bounds[j][int(a>0)] for j,a in row.items())<=7.000000001:continue
            if sum(a*bounds[j][int(a>0)] for j,a in row.items())<=7:continue
            q=pol(v); vol=N*sum(euler(r-1,d-1)*q[m-d] for d in range(1,r) if 0<=m-d<len(q))/math.factorial(r-1)
            vol/=math.prod(math.factorial(v.count(x)) for x in set(v))
            row[len(costs)]=-1
            A.append(row)
            costs.append(vol*3.219/7);bounds.append((0,None))
    from byprice import extra
    beq=[7]*len(A)
    for i,label in enumerate(labels):costs[i]+=extra(label,R)
    for i in range(1,n-1):
        A.append({id[i,]:1,id[i-1,]:-1});beq.append(0)
    for i,label in enumerate(labels):
        if len(label)==1:continue
        a,b=label
        row={i:-1,id[a,]:1}
        row[id[b,]]=row.get(id[b,],0)+1
        A.append(row);beq.append(7)
    for a in range(n-1):
        for b in range(a+1):
            if (a,b) in id:continue
            row={id[a,]:1}
            row[id[b,]]=row.get(id[b,],0)+1
            A.append(row);beq.append(7)
    I,J,V=zip(*((i,j,a) for i,row in enumerate(A) for j,a in row.items()))
    A=csr_matrix((V,(I,J)),shape=(len(A),len(costs)))
    print('starting',A.shape,flush=True)
    res=linprog(costs,A,beq,bounds=bounds,method="highs-ds")
    assert res.success
    heights=[res.x[id[i,]] for i in range(n-1)]
    defect=max(
                  abs(res.x[i]-max(0,sum(heights[j] for j in row)-7))
                  for i,row in enumerate(labels) if len(row)==2)
    print('largest difference from positive-part rule',defect)
    print('answer',res.fun+empty,'main',np.dot(res.x[:len(labels)],costs[:len(labels)])+empty,'switch',np.dot(res.x[len(labels):],costs[len(labels):]))
    print('W',[(p,round(x,6)) for p,x in zip(R,heights)])
    if int(sys.argv[1])==1:
        assert all(round(x*100000/7)==0 for a,x in zip(R,heights) if a>=282)
        with open('recovered.txt','w') as f:
            print(100000,file=f)
            for a,x in zip(R,heights):
                if a<=282:print(a,round(100000*x/7),file=f)
            print(1000,0,file=f)
model(list(range(120,250,5))+list(range(250,287,int(sys.argv[1])))+[1000])

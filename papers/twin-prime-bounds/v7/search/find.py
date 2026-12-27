"""Exploratory LP. No floating-point output enters a bound.
Run with NumPy and SciPy. The coarse penalty table comes from penalty.cpp 2000 1.
"""
from pathlib import Path
from fractions import Fraction
import math, itertools
import numpy as np
from scipy.integrate import quad
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from functools import cache
def model(R):
    n=len(R)-1
    costs=[];labels=[];bounds=[]
    for i in range(n-1):
        lo,hi=R[i]/1000,R[i+1]/1000
        D=lambda t:min(.625-t,1-2.5*t)
        costs.append(-quad(lambda t: 2*math.log(8*D(t)-1)/t/D(t)/7,lo,hi)[0])
        labels.append((i,))
        bounds.append((0,7))
        for j in range(i+1):
            l,h=R[j]/1000,R[j+1]/1000
            if hi+2*h>min((1+hi)*.5,1-1.5*hi)+1e-10 or D(hi)-h<.125-1e-10:
                continue
            def f(t):
                u=min(t,h);d=D(t)
                return 2*math.log(u*(d-l)/l/(d-u))/7/t/d
            costs.append(quad(f,lo,hi)[0])
            labels.append((i,j))
            bounds.append((0,7))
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
    for r in range(4,6):
        for v in itertools.combinations_with_replacement(range(n),r):
            m=N-sum(R[i] for i in v)
            if m<=0 or sum(R[i+1] for i in v)<=N:continue
            if len([i for i in v if i<n-1])<2:continue
            row={}
            for l in v:
                if l<n-1:row[id[l,]]=1+row.get(id[l,],0)
            for i,j in itertools.combinations(v,2):
                if (j,i) in id:row[id[j,i]]=row.get(id[j,i],0)-1
            if not any(bounds[j][0]!=bounds[j][1] for j in row):continue
            if sum(a*bounds[j][int(a>0)] for j,a in row.items())<=7:continue
            q=pol(v); vol=N*sum(euler(r-1,d-1)*q[m-d] for d in range(1,r) if 0<=m-d<len(q))/math.factorial(r-1)
            vol/=math.prod(math.factorial(v.count(x)) for x in set(v))
            row[len(costs)]=-1
            A.append(row)
            costs.append(vol*3.232508270266/7);bounds.append((0,None))
    # Heuristic charge for the cost remaining after further extractions.
    probe=np.zeros((50,50))
    for line in Path(__file__).with_name('probe.txt').read_text().splitlines()[1:-1]:
        i,j,c=map(int,line.split())
        probe[i,j]=c/1e18
    beq=[7]*len(A)
    for i,label in enumerate(labels):
        t=R[label[0]]//5
        if t>=50:continue
        costs[i]+=.4*(probe[t,:25].sum() if len(label)==1 else probe[t,R[label[1]]//5])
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
    res=linprog(costs,A,beq,bounds=bounds,method="highs-ipm")
    assert res.success
    heights=[res.x[id[i,]] for i in range(n-1)]
    defect=max(
                  abs(res.x[i]-max(0,sum(heights[j] for j in row)-7))
                  for i,row in enumerate(labels) if len(row)==2)
    print('largest difference from positive-part rule',defect)
    ratios=[Fraction(x/7).limit_denominator(100000) for x in heights]
    d=math.lcm(*(x.denominator for x in ratios))
    print(d)
    for l,x in zip(R,ratios):
        print(l,int(x*d))
        if not x:break
    print(1000,0)
if __name__=='__main__':model(list(range(125,286,5))+[1000])

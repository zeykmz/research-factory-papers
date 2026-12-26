from math import factorial as fac, comb, prod
from itertools import combinations_with_replacement as cwr, combinations
from fractions import Fraction as Rat
from functools import lru_cache
import sys,time
N=int(sys.argv[1]) if sys.argv[1:] else 6000
assert N%200==0
T=[x*N//200 for x in (25,31,36,40,50,53,55,200)]
Q=2**22
limb=24
assert (4*Q)**7<2**(8*limb)
K=7
E=[max(0,min(T[i+1],N-3*T[0])-T[i]) for i in range(K)]
base=(1<<(8*limb))-1
@lru_cache(None)
def P(j):
    if len(j)==1:
        i=j[0]
        return int.from_bytes(b"".join(((Q+k-1)//k).to_bytes(limb,"little") for k in range(T[i],T[i]+E[i])),"little")
    return P(j[:-1])*P(j[-1:])
@lru_cache(None)
def vol(r,d):
    return sum((-1)**i*comb(r,i)*(d-i)**(r-1) for i in range(d+1))
def cost():
    s=Rat(0)
    for r in range(4,8):
        before=s; cnt=0
        for j in cwr(range(K),r):
            n=N-sum(T[i] for i in j)
            if n<=0 or n>=sum(E[i] for i in j): continue
            w=sum(6-i for i in j)-7-sum(max(0,5-i-k) for i,k in combinations(j,2))
            if w<=0:continue
            cnt+=1
            mult=prod(fac(j.count(i)) for i in set(j))
            a=P(j[:-1]);b=P(j[-1:])
            block=a*b
            U=sum(((block>>((n-d)*(8*limb)))&base)*vol(r,d) for d in range(1,min(n,r-1)+1))
            s+=Rat(10*N*w*U,21*Q**r*mult*fac(r-1))
        print(r,cnt,float(s-before),time.time()-start,flush=True)
    print(s,float(s),flush=True)
    return s
if __name__=="__main__":
    start=time.time()
    result=cost()
    assert result < Rat(97166258,10**9)

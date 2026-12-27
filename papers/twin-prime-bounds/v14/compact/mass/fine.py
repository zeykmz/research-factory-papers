"""Reconstruct rational reciprocal masses directly from unit-section monomial sums."""
from collections import Counter
from functools import cache
from fractions import Fraction as F
from math import factorial as fac, comb, prod
from pathlib import Path
import subprocess, sys, tempfile

here = Path(__file__).resolve().parent
q = 1 << 48
factor = 3231367129212 * 10**6
profile = {3: 0, 4: 29560, 5: 45796, 6: 0, 7: 0, 8: 0}
counts = {(r,j):z for r, row in [(4, [522735,522648,522446]),
         (5,[1855471,1799294,1742545,1685771])] for j,z in enumerate(row,1)}

def parts(m, length, cap=5):
    if not length:
        if m == 0: yield ()
        return
    for k in range(min(cap,m),-1,-1):
        for t in parts(m-k,length-1,k): yield (k,)+t

def key(e):
    return int(''.join(str(d) for d in e if d) or '0')

@cache
def volume(e,j):
    # Convolve x^k 1_[0,1] as a difference of truncated powers at 0 and 1.
    tab = Counter({(0,0):1})
    for k in e:
        new = Counter()
        for (a,b),w in tab.items():
            new[a,b+k] += w*fac(k)
            for h in range(k+1):new[a+1,b+h] -= w*comb(k,h)*fac(h)
        tab = new
    return sum(F(w*(j-a)**(len(e)+b-1),fac(len(e)+b-1))
               for (a,b),w in tab.items() if a<j)

def section_check():
    for r,j in counts:
        v = volume((0,)*r,j)
        assert v == F(([1,4,1] if r==4 else [1,11,11,1])[j-1],fac(r-1))
        for m in range(6):
            value = F(0)
            for e in parts(m,r):
                distinct = fac(r)//prod(fac(z) for z in Counter(e).values())
                multinomial = fac(m)//prod(map(fac,e))
                value += distinct*multinomial*volume(e,j)
            assert value == j**m*v
        mean=F(j,r)
        second=volume((2,)+(0,)*(r-1),j)/v
        variance=second-mean**2
        centered3=volume((3,)+(0,)*(r-1),j)/v - 3*mean*second+2*mean**3
        print('Slice, volume, mean, variance, third central moment',r,j,v,mean,variance,centered3)

def aggregate(filename,order):
    lines=iter((here/filename).read_text().splitlines())
    totals=[F(0)]*(order+1)
    print('File',filename)
    for r, num in profile.items():
        assert next(lines)==f'rank {r} {num}'
        if not num:continue
        partial=[F(0)]*(order+1)
        for j in range(1,r):
            assert next(lines)==f'slice {r} {j} {counts[r,j]}'
            for m in range(order+1):
                denom=fac(r)*100000*q**(r+m)
                for exponents in parts(m,r):
                    idx,amount=map(int,next(lines).split())
                    assert idx==key(exponents) and amount>0
                    partial[m]+=F(1000*amount,denom)*volume(exponents,j)
        for m,value in enumerate(partial):
            print(r,m,value)
            totals[m]+=value
    assert next(lines,None) is None
    for m,x in enumerate(totals):
        print('Degree',m,x)
        if m:assert 0<x<totals[m-1]/25
    ans=sum((-1)**m*x for m,x in enumerate(totals))
    print('Rational mass',ans)
    return ans

def rerun(weights):
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'fine'
        subprocess.run(['g++','-O3','-std=c++17',here/'fine.cpp','-lgmpxx','-lgmp','-o',exe],check=True)
        for arg,name in [('1','upper.txt'),('0','lower.txt')]:
            result=subprocess.check_output([exe,weights,arg])
            assert result==(here/name).read_bytes(),name
        subprocess.run(['g++','-O3','-std=c++17',here/'center.cpp','-o',exe],check=True)
        assert subprocess.check_output([exe,weights])==(here/'center.log').read_bytes()

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    if len(sys.argv)==2:rerun(Path(sys.argv[1]).resolve())
    section_check()
    hi=aggregate('upper.txt',4)
    lo=aggregate('lower.txt',5)
    assert 0<lo<hi
    central=(here/'center.log').read_text().splitlines()
    a=b=0
    for (r,j),line in zip(counts,central[:-1],strict=True):
        s,k,z,l,h=map(int,line.split())
        assert (s,k,z)==(r,j,counts[r,j]) and 0<l<h
        a+=l
        b+=h
    assert central[-1]==f'Mass x 10^26 {a} {b}'
    assert F(a,10**26)<lo<hi<F(b,10**26)
    print('Centroid enclosure',a,b)
    print('Lower mass at 10^18',lo*10**18//1)
    print('Upper mass at 10^18',-(-hi*10**18//1))
    print('Lower gross',lo*factor//1)
    gross=-(-hi*factor//1)
    print('Upper gross',gross)
    print('Gross decrease',90898270180548518-gross)

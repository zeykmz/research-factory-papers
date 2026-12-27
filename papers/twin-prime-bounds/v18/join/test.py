"""Adversarial cases for whole-bin coverage and the two competing maxima."""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations,product
from math import prod
from pathlib import Path
from tempfile import TemporaryDirectory
import os
import subprocess

def guard(v):
    # The t+s guard must cover both halves when the individual guards fail.
    k=(137,192,248,422)
    v9=v.joinpath(*(['prior']*9)) if (v/'prior').exists() else v.parent/'v9'
    s=list(map(int,(v9/'weights.txt').read_text().split()))
    w=[]
    for value,bound in zip(s[::2],s[1::2]):w.extend([value]*(bound-len(w)))
    deficit=lambda k:sum(w[x] for x in k)-100000-sum(max(0,w[x]+w[y]-100000) for x,y in combinations(k,2))
    assert sum(k)==999 and deficit(k)==14952
    assert deficit((120,135,259,485))==322
    labels=[(sum(a),sum(a)+1) for n in (1,2,3) for a in combinations(k,n) if sum(a)<400]
    expected=[]
    for j in (604,609,614,619):
        S=1000-j
        L=2*j-1000
        U=2*S//3
        width=U-L
        spans=[(0,width),(L,U)]
        for l,h in labels:
            if h<=S: spans.extend(((h-width,l-1),(S-l-width,S-h)))
        def hit(x):
            return any(a<=x<=b for a,b in spans)
        bits={q for q in range(400) if hit(q+.5)}
        if j==614:
            t=68
            assert all(q in bits or q+t in bits for q in range(t+1))
            assert t not in bits and 2*t+1 not in bits
            # Both ordered and strict upper-cubic admissible, all three guards miss.
            a,b=Fraction(688,10),Fraction(686,10)
            assert b<a and 3*b<j-a and not any(map(hit,(a,b,a+b)))
        for t in range(40,200):
            ok=t in bits or all(q in bits or
                 (q+t in bits and q+t+1 in bits) for q in range(t+1))
            if j==614 and t==68:assert not ok
            expected.append(60*j if ok else 0)
    with TemporaryDirectory() as tmp:
        code=Path(tmp)/'test.cpp'
        exe=Path(tmp)/'test'
        code.write_text('''#include <algorithm>
#include <cassert>
#include <iostream>
using namespace std;
#include "add.inc"
int main(){
  int l[32],h[32],n=0;
  while(cin>>l[n]>>h[n]) ++n;
  for(int J:{604,609,614,619}){
    int levels[209]={};
    if(J==604)widen<604>(levels,l,h,n);
    if(J==609)widen<609>(levels,l,h,n);
    if(J==614)widen<614>(levels,l,h,n);
    if(J==619)widen<619>(levels,l,h,n);
    for(int t=40;t<200;t++)cout<<levels[t]<<" ";
  }
}
''')
        subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-I',v/'window',code,'-o',exe],check=True)
        data=''.join(f'{x} {y}\n' for x,y in labels)
        assert list(map(int,subprocess.check_output([exe],input=data.encode()).split()))==expected
    print('Guard matched',len(expected),'levels. The one-slot test fails at J=614, i=q=68.')

def maxima():
    def compare(X,Y,C,L,T,G,H):
        R=max(C,T)
        base=max(X,C,L)
        new=max(Y,C,L)
        E=max(H,G-max(0,L-R))
        M=max(Y+G,R+G,L+H)
        assert E==max(R+G,L+H)-max(R,L)
        assert M>=new+E>=base+E
        return base,new,E,M
    assert compare(1,3,0,10,0,8,1)==(10,10,1,11)
    assert 10+1+(3-1)>11
    checks=0
    for X,Y,C,L,T,G,H in product(range(6),repeat=7):
        if Y<X or H>G:continue
        base,new,E,M=compare(X,Y,C,L,T,G,H)
        assert new-base<=Y-X
        for a,b in [(2,3),(3,2),(5,7)]:
            assert 0<=a*new//b-a*base//b
            assert a*new//b+a*E//b<=a*(new+E)//b<=a*M//b
        checks+=1
    k=(120,135,259,485)
    a=Fraction(322*256*10**9,10**5*6*prod(4*x+1 for x in k))
    q,n,e,m=compare(12901879535,12901879535,5560677599,8093550206,7555440165,235059919,147364003)
    assert tuple(int(a*x) for x in [q,n,e,n+e,m])==(3384160,3384160,38653,3422813,3445816)
    print('Checked',checks,'ordered cases and the actual gain of 23003 for',k)

def ledger():
    rows=[tuple(map(int,l.split())) for l in Path(__file__).with_name('join.txt').read_text().splitlines()]
    assert len(rows)==len({x[:3] for x in rows})==710
    assert all(x[7]==x[5]+x[6]+x[8]+x[9] and 0<=x[8]<=x[3] and x[4]<=x[5] and x[9]>=0 for x in rows)
    totals=tuple(map(sum,zip(*(x[3:] for x in rows))))
    assert totals==(8650910,351565064050404,351620658892647,27779847309803,379669734450662,3315170,269224933042,0)
    print('Old mixed and terminal credit',totals[1]+totals[3], 'joined',totals[4],'decrease',totals[4]-totals[1]-totals[3])

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    p=ArgumentParser(description=__doc__)
    p.add_argument('--v18',type=Path,default=Path(__file__).resolve().parents[1])
    guard(p.parse_args().v18.resolve())
    maxima()
    ledger()

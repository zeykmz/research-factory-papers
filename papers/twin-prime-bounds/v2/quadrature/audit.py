"""Independent diagnostic using f(s)=2 log(s-1)/s on [2,4].
Compiles the released integer cell kernel and compares selected bounds with
50-digit decimal formulas. This sample test is not part of the analytic proof.
"""
import subprocess, random, tempfile
from pathlib import Path
from decimal import Decimal as D, getcontext
from itertools import product
getcontext().prec=50
src=Path(__file__).resolve().parent
def wt(i):
    return sum(i<cut for cut in (125,155,180,200,250,265,275))
def lev(n):
    return min((1000+n)/D(2),1000-D('1.5')*n)
def f(s):
    if s<=2:return s-2
    assert s<=4
    return 2*(s-1).ln()/s
def evaluate(i,j,k):
    a=lev(i+k+2)>i+2*j+k+4
    b=lev(j+k+2)>2*i+j+k+4
    def lower(x,y,z):
        levels=[lev(x),lev(x+y),lev(x+y+z),min((5000-3*z)/D(8),1000-2*y)]
        if a:levels.append(lev(x+z))
        if b:levels.append(lev(y+z))
        return [f((h-x-y-z)/D(z)) for h in levels]
    f0=lambda x,y,z:max(0,f((625-x-y-z)/D(z)))
    M=lambda x:(1/D(x)+1/D(x+1))/2
    u=f0(i,j,k)
    m=1
    if i==j or j==k:
        l=max(0,*lower(i+1,j+1,k+1))
        m=6 if i==k else 2
    else:
        if i+j+3*k+5<=625:u=f0(1/M(i),1/M(j),1/M(k))
        corners=product((i,i+1),(j,j+1),(k,k+1))
        sums=[sum(row)/8 for row in zip(*(lower(*c) for c in corners))]
        l=max(0,*sums)
    v=k*k if j==k else k*(k+1)
    return D(10**21)*(wt(i)+wt(j)-7)*M(i)*M(j)*(u-l)/(7*m*v)
def run():
    cells=[]
    rand=random.Random(173)
    while len(cells)<2000:
        i=rand.randrange(65,250)
        j=rand.randint(65,i) if rand.random()>.2 else i
        k=rand.randint(40,min(j,124)) if rand.random()>.25 else j
        if k>=125 or wt(i)+wt(j)<=7 or not i+j+3*k<625<=i+j+5*k:continue
        cells.append((i,j,k))
    code='''#define main archived_main
#include "precision.cpp"
#undef main
int main(){ tables();int i,j,k;while(cin>>i>>j>>k)cout<<cell(i,j,k,1000,0)<<endl; }
'''
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/'check'
        subprocess.run(['g++','-std=c++17','-O2','-fsanitize=undefined','-fno-sanitize-recover=all','-I',str(src),'-x','c++','-','-o',str(exe)],input=code,text=True,check=True)
        args=''.join('%d %d %d\n'%t for t in cells)
        rows=subprocess.run([str(exe)],input=args,text=True,capture_output=True,check=True).stdout.splitlines()[1:]
        assert len(rows)==len(cells)
        for t,v in zip(cells,rows):
            ideal=evaluate(*t)
            assert int(v)>=ideal-D('1e-20'),(t,v,ideal)
    print(len(cells),'decimal comparisons passed')
    print(sum(i==j for i,j,k in cells),'first ties,',sum(j==k for i,j,k in cells),'last ties,',sum(i==j==k for i,j,k in cells),'triple ties')
if __name__=='__main__':run()

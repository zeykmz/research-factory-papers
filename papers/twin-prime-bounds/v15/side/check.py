"""Verify the leading pairs, archived integer sums and arithmetic ranges. No network."""
from pathlib import Path
from argparse import ArgumentParser
from math import comb
import subprocess,tempfile
base=Path(__file__).resolve().parent
p=ArgumentParser()
p.add_argument('--full', action='store_true')
p.add_argument('--compare', type=Path)
p.add_argument('--weights',type=Path,default=base.parent/'side'/'weights.txt')
p.add_argument('--leading',type=Path)
p.add_argument('--later800',action='store_true')
opts=p.parse_args()
if not __debug__:raise SystemExit('Enable assertions')
data=list(map(int,opts.weights.read_bytes().split()))
h=data[0];w=[]
for nxt,val in zip(data[1::2],data[2::2]):
    assert len(w)<nxt<=1000 and h>=val>=0
    w.extend([h]*(nxt-len(w)))
    h=val
assert data[0]==100000 and len(w)==1000 and not h
assert all(w[k]==w[k-k%5] for k in range(180,250))
assert (1<<68)*16720*201*10**10*10*60 < 72*(1<<126)
assert (1<<68)*16720*201*10**10*10*2*1000 < 36*200*7*(1<<126)
def pairs(n):
    for i in range(n//5,n//4):
        for j in range(9*n//50,i+1):
            g=w[1000*i//n]+w[1000*j//n]-100000
            if g<=0:continue
            assert j<i and j<39*n//200 and g<=16720 and i+1+4*(j+1)<=n
            yield i,j
def corner(N,x,y,z):
    def T(t):return min(4*(N+t),8*N-12*t)
    vals=[T(x),T(x+y),T(x+y+z),min(5*N-3*z,8*N-16*y)]
    if T(x+z)>8*(x+z+2*y):vals.append(T(x+z))
    if T(y+z)>8*(y+z+2*x):vals.append(T(y+z))
    return max(vals)
assert corner(400,80,72,26)==1922 and corner(400,81,73,27)==1924
assert 4*(400+80+5)==1940 and 4*(400+81+6)==1948
controls=[(d,n) for n in [400,600] for d in range(4,10)]
later=800 if opts.later800 else 600
prod=list(enumerate([4000,2200,1600,1200,1000,1000,later,later],4))
sumall=0;lead=[]; cnt=0
with tempfile.TemporaryDirectory() as name:
    exe=Path(name)/'corr'
    if opts.full:
        subprocess.run(['g++','-std=c++17','-O3',str(base/'corr.cpp'),'-o',str(exe)],check=True)
    for d,n in controls+prod:
        f=base/f't{d}-{n}.txt'
        src=f.read_bytes()
        rows=[tuple(map(int,row.split())) for row in src.splitlines()]
        assert all(len(v)==3 and 0<=v[-1]<2**63 for v in rows)
        assert [(i,j) for i,j,_ in rows]==list(pairs(n))
        assert n//20*(3*n//200)*(n//50 if d<=7 else 3*n//25)*comb(3*n//25+d-4,d-3)<2**63
        if opts.compare:
            assert src==(opts.compare/f.name).read_bytes(), f
        expected=sum(z for i,j,z in rows)
        assert expected<2**63
        if opts.full:
            res=subprocess.run([str(exe),str(d),str(n)],input=opts.weights.read_bytes(),
                               capture_output=True,check=True)
            assert res.stdout==src,f
            u,v,pre,pos=map(int,res.stderr.split())
            assert (u,v)==(d,n) and pre>=pos>=0
        if (d,n) in prod:
            sums={}
            for i,j,z in rows:sums[i]=sums.get(i,0)+z
            assert sum(sums.values())==expected
            lead.extend(f'{d} {n} {i} {z}\n' for i,z in sums.items())
            cnt+=len(rows);sumall+=expected
        print(d,n,len(rows),sum(z>0 for i,j,z in rows),expected,flush=True)
        if d==9 and n==1000:print('depths 4 to 9',cnt,sumall)
if opts.leading:opts.leading.write_text(''.join(lead))
print('depths 4 to 11',cnt,sumall)

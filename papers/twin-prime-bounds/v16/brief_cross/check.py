"""Check all section counts independently and optionally replay the integer prices."""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations
from pathlib import Path
from functools import cache
from tempfile import TemporaryDirectory
import os,subprocess

here=Path(__file__).resolve().parent

@cache
def offsets(blocks):
    # Count ordered integer offsets for all classes of tied rough labels.
    poly=[1]
    for width,m in blocks:
        dp=[[1]]+[[0]*(j*(width-1)+1) for j in range(1,m+1)]
        for u in range(width):
            for j in range(1,m+1):
                for i,x in enumerate(dp[j-1]):dp[j][i+u]+=x
        q=[0]*(len(poly)+len(dp[m])-1)
        for i,x in enumerate(poly):
            for j,y in enumerate(dp[m]):q[i+j]+=x*y
        poly=q
    return poly

def count(w):
    d,*vals=map(int,w.split())
    cuts=vals[::2];weights=vals[1::2]
    assert d==100000 and cuts[0]==120 and cuts[-1]==1000
    assert len(cuts)==len(weights) and cuts==sorted(set(cuts))
    tally=Counter()
    def group(k,low,high,left):
        if left:
            for a in range(k[-1] if k else 0,len(cuts)-1):
                if low+cuts[a]*left>=1000:break
                group(k+(a,),low+cuts[a],high+cuts[a+1],left-1)
            return
        if high<=1000:return
        u=[weights[i] for i in k]
        z=sum(u)-d-sum(max(0,a+b-d) for a,b in combinations(u,2))
        if z<=0:return
        r=len(k)
        mult=Counter(k)
        first=k[0]
        for i in range(cuts[first],cuts[first+1]):
            blocks=tuple(sorted((cuts[a+1]-(i if a==first else cuts[a]),m-(a==first))
                            for a,m in mult.items() if m>(a==first)))
            p=offsets(blocks)
            gap=1000-low-mult[first]*(i-cuts[first])
            for j in range(1,r):
                if 0<=gap-j<len(p):tally[r,j,i]+=p[gap-j]
    for r in (4,5):group((),0,0,r)
    return +tally

def check(file,weights):
    data=[tuple(map(int,s.split())) for s in file.read_text().splitlines()]
    keys=[r[:3] for r in data]
    assert len(keys)==710 and keys==sorted(set(keys))
    hist=count(weights.read_bytes())
    assert hist==Counter({r[:3]:r[3] for r in data})
    assert all(0<=p<=n and f>=0 and d>=0 and max(f,d)<=b<=f+d
               for r,j,k,n,p,f,d,b in data)
    for r in [4,5]:
        rows=[q for q in data if q[0]==r]
        totals=[sum(q[j] for q in rows) for j in range(3,8)]
        print('length',r,'groups',len(rows),'totals',*totals)
        assert totals=={4:[1567829,1512724,2328551153869427,1682718093383814,2328782944757564],
                        5:[7083081,7083081,134762303898532,125568465008375,134782768650003]}[r]
    print('combined section credit',sum(q[-1] for q in data))

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    ap=ArgumentParser()
    ap.add_argument('--weights',type=Path,default=here.parent.parent/'v14/compact/base/weights.txt')
    ap.add_argument('--rows',type=Path,default=here/'rows.txt')
    ap.add_argument('--full',action='store_true')
    p=ap.parse_args()
    check(p.rows,p.weights)
    if p.full:
        with TemporaryDirectory(dir=here) as tmp:
            exe=Path(tmp)/'sanitized'
            env=dict(os.environ,TMPDIR=tmp)
            subprocess.run([os.environ.get('CXX','g++'),'-O2','-std=c++17','-Wall','-Wextra',
                            '-fsanitize=undefined','-fno-sanitize-recover=all',
                            here/'merged.cpp','-o',exe],check=True,env=env)
            run=subprocess.run([exe],input=p.weights.read_bytes(),capture_output=True,check=True)
            assert run.stdout==p.rows.read_bytes()
            print(run.stderr.decode(),end='')
    print('PASS')

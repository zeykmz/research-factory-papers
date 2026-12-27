"""A rational certificate for the integrated triple terms on either bin width."""
from pathlib import Path
from collections import Counter
import argparse
if __package__:
    from .continuous import evaluate,weights
else:
    from continuous import evaluate,weights
here=Path(__file__).resolve().parent
SCALE=10**24

def table(m):
    path=here/('fine.txt' if m==5 else 'coarse.txt')
    rows=[tuple(map(int,r.split())) for r in path.read_text().splitlines()]
    assert rows==sorted(rows)
    data={(i,j,k):(lo,hi,n) for i,j,k,n,lo,hi in rows}
    assert len(rows)==len(data)
    for (i,j,k),(lo,hi,n) in data.items():
        assert 0<=k<=j<=i<4*m and 0<lo<=hi and n>0
        assert hi-lo<100
    return data

def ledger(source,m=5):
    if not __debug__:raise RuntimeError('Assertions required')
    c=weights(source,m)
    data=table(m)
    a,b=(sum(val*data.get(item,(0,0,0))[h] for item,val in c.items())
         for h in (0,1))
    return a//10**11,-(-b//10**11)

def match(m,d):
    expected=table(m)
    result=evaluate(d,{},report=False,m=m)
    records={item:(lo*SCALE//1,-(-hi*SCALE//1),n) for item,(lo,hi,n) in result.items() if hi>0}
    assert records==expected
    print('rebuilt',len(result),'blocks at degree',d,flush=True)

def verify(full=False,source=None,witness=None):
    coarse,fine=table(1),table(5)
    for idx in [0,1]:
        total=Counter()
        for ijk,row in fine.items():
            total[tuple(q//5 for q in ijk)]+=row[idx]
        assert set(total)==set(coarse)
        assert all((total[p]-v[1-idx])*(1-2*idx)<=0 for p,v in coarse.items())
    if witness:
        cells=[list(map(int,s.split())) for s in Path(witness).read_text().splitlines()]
        assert all(fine[(i,j,k)][0]>=10**6*val for i,j,k,n,val in cells)
        print('all',len(cells),'grid lower sums below continuous lower sums')
    print('coarse and fine integral enclosures intersect on all 20 blocks')
    for data in (coarse,fine):
        print('positive blocks',len(data),'triangles',sum(r[2] for r in data.values()),
              'maximum width at 10^24',max(r[1]-r[0] for r in data.values()))
    if source:print('weighted enclosure at 10^18',*ledger(source))
    match(1,20)
    if full:match(5,19)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--full',action='store_true')
    p.add_argument('--coefficients',type=Path)
    p.add_argument('--witness',type=Path)
    args=p.parse_args()
    verify(args.full,args.coefficients,args.witness)

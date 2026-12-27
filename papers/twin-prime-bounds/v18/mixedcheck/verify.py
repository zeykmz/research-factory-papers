"""Check the aligned mixed-price rows against v13, v17 and an optional second table."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
here=Path(__file__).resolve().parent
def records(path):
    return [tuple(map(int,s.split())) for s in path.read_text().splitlines()]
def main():
    if not __debug__:raise SystemExit('Enable assertions')
    p=ArgumentParser(description=__doc__)
    p.add_argument('--v13',type=Path,default=here.parent.joinpath(*(['prior']*5)) if (here.parent/'prior').exists() else here.parents[1]/'v13')
    p.add_argument('--v17',type=Path,default=here.parent/'prior' if (here.parent/'prior').exists() else here.parents[1]/'v17')
    p.add_argument('--compare',type=Path,help='Optional independently generated grouped table')
    args=p.parse_args()
    path=here/'full.txt'
    raw=path.read_bytes()
    if args.compare:
        assert args.compare.read_bytes()==raw
        print('Exact match against a second table')
    print('sha256',sha256(raw).hexdigest())
    rows=records(path)
    keys=[r[:3] for r in rows]
    assert len(rows)==710 and keys==sorted(set(keys))
    for r,j,f,c,a,b in rows:
        assert r in (4,5) and 1<=j<r and 120<=f and r*f<=1000-j
        assert c>0 and 0<=a<=b<2**63
    old=(args.v13/'switch'/'result.txt').read_text().splitlines()
    totals=(here/'totals.log').read_text().splitlines()
    assert totals[::2][0]==old[0] and [totals[1],totals[3]]==old[1:]
    grand=0
    for depth in (4,5):
        data=[r for r in rows if r[0]==depth]
        _,n,*_,price=map(int,old[depth-3].split())
        c,a,b=tuple(sum(r[q] for r in data) for q in (3,4,5))
        assert c==n and a==price and b>a
        line=totals[2*(depth-3)].split()
        assert line[:5]==['Updated',str(depth),str(n),str(b),str(b-a)]
        assert line[5]=='changed' and line[7]=='sampled' and 0<int(line[6])<=n
        assert int(line[8])==sum((t[3]+1023)//1024 for t in data)
        print('Length, rows, profiles, old, new, difference',depth,len(data),c,a,b,b-a)
        grand+=b-a
    v17=records(args.v17/'prices'/'main.txt')
    assert [r[:4] for r in rows]==[r[:4] for r in v17]
    previous=int((args.v17/'endpoint.txt').read_text())
    assert previous==3156040591679242234
    print('Rows with a strict increase',sum(v>u for _,_,_,_,u,v in rows))
    print('v17 with only the mixed price replaced, decrement and endpoint',grand,previous-grand)
    print('PASS')
if __name__=='__main__':main()

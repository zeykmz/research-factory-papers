"""Compare all grouped integers to the forward implementation and reprice."""
from pathlib import Path
from argparse import ArgumentParser
import hashlib

here=Path(__file__).resolve().parent
def read(p):
    data=[tuple(map(int,s.split())) for s in p.read_text().splitlines()]
    assert [a[:2] for a in data]==sorted(set(a[:2] for a in data))
    assert all(1<=j<=i<50 and min(x,y)>=0 and max(x,y)>0 for i,j,x,y in data)
    return data
def main():
    if not __debug__:raise SystemExit('Enable assertions')
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--direct',type=Path,default=here.parent/'four')
    direct=parser.parse_args().direct
    threshold=13448317724726453
    for n in [400,800,4800]:
        p=here/f'rows{n}.txt'
        ref=direct/f'floor{n}.txt'
        data=read(p)
        assert read(ref)==data and p.read_bytes()==ref.read_bytes()
        a=sum(x for i,j,x,y in data)
        b=sum(y for i,j,x,y in data)
        assert a+b<2**63
        print('Matched N, rows, fourth, third, combined',n,len(data),a,b,a+b)
        print('sha256',hashlib.sha256(p.read_bytes()).hexdigest())
        if n==4800:
            print('Comparison threshold',threshold)
            print('Fourth minus threshold',a-threshold)
            print('Combined minus threshold',a+b-threshold)
            assert a<threshold<a+b
    print('PASS')
if __name__=='__main__':main()

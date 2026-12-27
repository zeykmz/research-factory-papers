"""Check the prior selection and reassemble each cube independently."""
from pathlib import Path
import sys
here=Path(__file__).resolve().parent

def read(path,n):
    data=[tuple(map(int,x.split())) for x in path.read_text().splitlines()]
    assert all(len(row)==n for row in data)
    assert len(data)==3490 and [row[:3] for row in data]==sorted(set(row[:3] for row in data))
    return data

def verify(write=False,source=None):
    old=read(here/'prior.txt',4)
    if source is not None:
        assert old==read(source/'active'/'revised.txt',4)
        for name in ('previous.hpp','delay.hpp'):
            assert (here/name).read_bytes()==(source/'active'/name).read_bytes()
        print('v7 prior data and the two inherited headers matched')
    g=read(here/'gains.txt',8)
    result=[]
    for prior,r in zip(old,g):
        i,j,k,a,q,p,z,h=r
        assert 128<=i<160 and 80<=j<=i and 28<=k<=j and k<88
        assert prior[:3]==r[:3] and prior[3]>0
        assert min(a,q,p,z,h)>=0 and p+z==a+q
        assert a+q>0 and (k>=68 or q+h==0)
        assert not q or h
        result.append((*prior[:3],prior[3]+a+q))
    assert sum(x[-1] for x in old)==601799878617553
    assert sum(x[4]>0 for x in g)==56
    assert tuple(map(sum,zip(*(x[3:] for x in g))))==(
        9752956502181,423208764352,3190704401195,6985460865338,578616)
    assert sum(x[-1] for x in result)==611976043884086
    if write:
        (here/'revised.txt').write_text(''.join('%d %d %d %d\n'%x for x in result))
    assert result==read(here/'revised.txt',4)
    print('checked 3490 cubes, original and revised',sum(x[-1] for x in old),sum(x[-1] for x in result))
    print('prior-weight gain',sum(x[3]+x[4] for x in g))

if __name__=='__main__':
    if not __debug__: raise SystemExit('Enable Python assertions')
    args=[x for x in sys.argv[1:] if x!='--write']
    verify('--write' in sys.argv,Path(args[0]) if args else None)

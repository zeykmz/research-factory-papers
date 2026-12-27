"""Read the v15 ledger from raw tables and isolate the signed contribution of the side rows."""
from pathlib import Path
import argparse

def read(path):
    return [tuple(map(int,r.split())) for r in path.read_bytes().splitlines()]

def check(root):
    den,*weights = read(root/'side'/'weights.txt')
    assert den==(100000,)
    W = dict(weights)
    def height(i):
        return 100000 if i<24 else W[5*i]

    side = 0
    used = set()
    for d,n in enumerate((4000,2200,1600,1200,1000,1000,800,800),4):
        src = root/'side'/f't{d}-{n}.txt'
        used.add(src)
        rows = read(src)
        k = n//200
        wanted = [(i,j) for i in range(40*k,50*k) for j in range(36*k,i)
                  if height(i//k)+height(j//k)>100000]
        assert wanted==[(i,j) for i,j,v in rows]
        assert all(v>=0 for _,_,v in rows)
        side += sum(v for _,_,v in rows)
    probes = set((root/'side').glob('t*-*.txt'))-used
    ignored = sum(v for p in probes for _,_,v in read(p))
    print('Side production files and amount',len(used),side)
    print('Other matching side files and amount excluded',len(probes),ignored)
    assert side==26315050899287

    def prices(path):
        *rows,footer = read(path)
        assert footer[3:]==tuple(sum(t[j] for t in rows) for j in (2,3,4))
        for i,j,a,b,c in rows:
            assert 0<=a<=b and 0<=c<=b-a
            yield (b,c,7*max(0,height(i)+height(j)-100000))

    ordinary = delta = short = 0
    for d in range(4,8):
        for b,c,g in prices(root/'grids'/f'grid{d}.txt'):
            ordinary += b*g
            delta += c*g
        if d>=5:
            short += sum(b*g for b,_,g in prices(root/'grids'/f'short{d}.txt'))
    assert (ordinary,delta,short)==(3067931415507531614083,6357763382935255214,12400053667179043943)
    initial = 114480333502947837859
    joint = (initial+delta+short)//100000
    earlier = root/'prior' if (root/'prior').is_dir() else root.parent/'v14'
    result = int((earlier/'endpoint.txt').read_text())+initial//100000-joint-side
    assert result==int((root/'endpoint.txt').read_text())==3156082527322025954
    print('Prior joint floor and result',joint,result)
    print('PASS')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    here = Path(__file__).resolve().parent.parent
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--v15',type=Path,default=here/'prior/prior/prior' if (here/'prior/prior/prior').is_dir() else here.parent/'v15')
    check(p.parse_args().v15.resolve())

"""Verify new rows and recalculate the joint floor using the production v15 inputs."""
from argparse import ArgumentParser
from fractions import Fraction
from math import floor
from pathlib import Path

UNIT = 100000
ORDINARY = (4800,2000,1000,800)
SHORT = (1600,800,600)
SIDE = (4000,2200,1600,1200,1000,1000,800,800)

def raw(path):
    return [tuple(map(int,line.split())) for line in path.read_bytes().splitlines()]

def prior(root,v):
    if (root/'prior').is_dir():
        return root.joinpath(*(['prior']*(15-v)))
    return root.parent/f'v{v}'

def load(path,depth,n,short,tainted):
    *rows, footer = raw(path)
    assert [r[:2] for r in rows]==sorted(set(r[:2] for r in rows))
    for i,j,x,y,z in rows:
        assert 4<=j<=i<(40 if short else 50)
        assert 0<=x<=y and y>0 and 0<=z<=y-x
        if short or (i,j) not in tainted:
            assert x+z==y
    totals = tuple(sum(t[k] for t in rows) for k in range(2,5))
    assert max(totals)<2**63
    assert footer==(depth,n,n//50,*totals)
    return rows

def check(folder,root,compare,coarse):
    cubes = raw(prior(root,6)/'third'/'selected.txt')
    touched = {(x//4,y//4) for x,y,z in cubes}
    assert len(cubes)==len(set(cubes))==3490 and len(touched)==63
    weights = root/'side'/'weights.txt'
    assert weights.read_bytes()==(prior(root,9)/'weights.txt').read_bytes()
    den,*values = raw(weights)
    assert den==(UNIT,) and len(values)==len(dict(values))
    heights = [UNIT if i<24 else dict(values)[5*i] for i in range(50)]
    def price(rows,column):
        return sum(r[column]*7*max(0,heights[r[0]]+heights[r[1]]-UNIT) for r in rows)
    previous = 0
    full = current = 0
    changes = []
    print('Name, rows, v15 weighted, new weighted, excluded increase, retained increase')
    for short in (False,True):
        if coarse:
            label = 'small' if short else 'test'
            cases = enumerate([200]*4,4)
        elif short:
            label = 'short'
            cases = enumerate(SHORT,5)
        else:
            label = 'grid'
            cases = enumerate(ORDINARY,4)
        subtotal = 0
        for d,n in cases:
            name = f'{label}{d}.txt'
            path = folder/name
            old = load(root/'grids'/name,d,n,short,touched)
            new = load(path,d,n,short,touched)
            if compare:
                assert path.read_bytes()==(compare/name).read_bytes(), name
            assert [(i,j,b) for i,j,a,b,c in old]==[(i,j,a) for i,j,a,b,c in new if a]
            a,b,c = (price(new,x) for x in (2,3,4))
            assert a==price(old,3)
            print(name,len(new),a,b,b-a-c,c)
            previous += a if short else price(old,4)
            subtotal += c
            if not short:
                full += a
                current += b
            else:
                assert c==b-a
        changes.append(subtotal)
    print('Ordinary and short eligible increases over denominator',UNIT,*changes)
    if coarse:
        assert changes==[7927093573939735482,174545295742104]
        print('PASS for the test grid only')
        return

    # Reconstruct the old joint price from the original fractional term
    # and the v15 ordinary and short terms, retaining all denominators.
    base = prior(root,14)
    accounts = (base/'account.txt').read_text().splitlines()
    earlier, = [Fraction(line.split()[-2]) for line in accounts if line.startswith('New density change ')]
    joint = earlier+Fraction(previous,UNIT)
    updated = joint+Fraction(sum(changes),UNIT)
    side = sum(v for d,n in enumerate(SIDE,4)
               for i,j,v in raw(root/'side'/f't{d}-{n}.txt'))
    assert side==26315050899287
    original = int((base/'endpoint.txt').read_text())+floor(earlier)-side
    old_endpoint = int((root/'endpoint.txt').read_text())
    assert original-floor(joint)==old_endpoint==3156082527322025954
    extended = original-floor(updated)
    print('Joint numerators',joint*UNIT,updated*UNIT)
    print('Joint floors',floor(joint),floor(updated))
    print('Previous, decrease, new result',old_endpoint,old_endpoint-extended,extended)
    old_reduced = int((root/'reduced.txt').read_text().split()[-1])
    assert old_reduced+full//UNIT+side==3192793240744559534
    reduced = old_reduced+full//UNIT-current//UNIT
    assert extended<reduced<old_reduced
    print('Reduced result using full ordinary columns',reduced)
    print('PASS')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable Python assertions')
    here = Path(__file__).resolve().parent
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--v15',type=Path,default=here.parent/'prior/prior/prior' if (here.parent/'prior/prior/prior').is_dir()
                        else here.parent.parent/'v15')
    parser.add_argument('--folder',type=Path,default=here)
    parser.add_argument('--coarse',action='store_true')
    parser.add_argument('--compare',type=Path)
    args = parser.parse_args()
    check(args.folder,args.v15.resolve(),args.compare,args.coarse)

"""Independent check against every retained v7 moment row and the discarded v9 strip."""
from pathlib import Path
import argparse
import tempfile
import os
import subprocess
from fractions import Fraction as R

here = Path(__file__).resolve().parent
cases = {4:4800, 5:2000, 6:1000, 7:800}


def records(s):
    return [tuple(map(int,line.split())) for line in s.splitlines()]


def read_table(s, depth, n):
    *body, last = records(s)
    assert all(0 <= j <= i < 50 and x > 0 for i,j,x in body)
    assert last == (depth,n,n//50,sum(x for i,j,x in body))
    assert [(i,j) for i,j,v in body] == sorted(set((i,j) for i,j,v in body))
    return {(i,j):x for i,j,x in body}


def check(v7, v9, run, chosen, coarse, strips):
    rows = records((v9/'weights.txt').read_text())
    unit, = rows[0]
    heights = [unit]*1000
    for k,w in rows[1:]:
        heights[k:] = [w]*(1000-k)
    assert all(heights[i] == heights[5*(i//5)] for i in range(250))
    def charge(table):
        return R(sum(y*7*max(0,heights[5*i]+heights[5*j]-unit) for (i,j),y in table.items()),unit)
    if coarse:
        seen = []
        for depth in cases:
            data = read_table(run(depth,200,4,25),depth,200)
            seen.extend((depth,*x,t) for x,t in data.items())
        assert seen == records((v7/'grid/coarse.txt').read_text())
        print('coarse rows',len(seen),flush=True)
    for d in chosen:
        n = cases[d]
        name = f'g{d}.txt'
        old = read_table((v7/'grid'/name).read_text(),d,n)
        strip = read_table((v9/'slab'/name).read_text(),d,n)
        assert all(0<x<=old[k] for k,x in strip.items())
        target = {k:y-strip.get(k,0) for k,y in old.items() if y>strip.get(k,0)}
        if strips:
            assert read_table(run(d,n,3*n//25,n//8),d,n) == strip
            print('discarded strip independently regenerated', d, len(strip),sum(strip.values()),flush=True)
        source = here/f'grid{d}.txt'
        result = run(d,n) if run else source.read_text()
        check = read_table(result,d,n)
        for k in sorted(set(check)|set(target)):
            assert check.get(k) == target.get(k), (d,k,check.get(k),target.get(k))
        if source.exists():
            assert result == source.read_text()
        assert charge(old)-charge(strip) == charge(check)
        print('retained',d,n,len(check),sum(check.values()),charge(check),flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--v7',type=Path)
    p.add_argument('--v9',type=Path)
    p.add_argument('--depth',type=int,nargs='+',choices=cases)
    p.add_argument('--coarse',action='store_true')
    p.add_argument('--strips',action='store_true')
    p.add_argument('--full',action='store_true')
    args = p.parse_args()
    v9 = args.v9 or (here.parent/'prior' if (here.parent/'prior').is_dir() else here.parent.parent/'v9')
    v7 = args.v7 or (v9/'prior/prior' if (v9/'prior').is_dir() else v9.parent/'v7')
    chosen = args.depth or [d for d in cases if (here/f'grid{d}.txt').is_file() and (here/f'grid{d}.txt').stat().st_size]
    assert chosen or args.coarse, 'Use --depth D --full to generate an unarchived depth.'
    if not (args.coarse or args.strips or args.full):
        return check(v7,v9,None,chosen,False,False)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'check'
        subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17','-fopenmp',here/'reflect.cpp','-o',exe],check=True)
        def run(d,n,*limits):
            if n>200 and not limits and not args.full:
                return (here/f'grid{d}.txt').read_text()
            return subprocess.check_output([exe,*map(str,(d,n,*limits))],text=True)
        check(v7,v9,run,chosen,args.coarse or args.full,args.strips or args.full)

if __name__ == '__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    main()

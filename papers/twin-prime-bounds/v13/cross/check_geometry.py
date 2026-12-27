"""Recompute cube coverage using a common refinement. Run with selected.txt and the output directory."""
from pathlib import Path
from itertools import product
from math import lcm
import sys

def check(path,directory):
    if not __debug__:raise SystemExit('Enable assertions')
    sel=[tuple(map(int,s.split())) for s in path.read_text().splitlines()]
    assert len(sel)==len(set(sel))==3490
    for d,n in enumerate((4800,2000,1000,800),4):
        L=lcm(800,n)
        def project(i):
            return sorted({k//(L//n) for k in range(i*(L//800),(i+1)*(L//800))})
        seen=set()
        pairs=set()
        count=0
        for a,b,c in sel:
            assert a>=b>=c
            for i,j,k in product(*map(project,(a,b,c))):
                if i>=j>=k:
                    assert i*200//n==a//4 and j*200//n==b//4
                    seen.add((i*n+j)*n+k)
                    pairs.add(i*n+j)
                    count+=1
        result=(n,len(pairs),count,len(seen))
        assert result==tuple(map(int,(directory/f'hits{d}.log').read_text().split()))
        assert (count>len(seen))==(d in (5,6))
        print(d,'common denominator',L,'rows',len(pairs),'hits',count,'unique',len(seen),'duplicates',count-len(seen))
if __name__=='__main__':check(*map(Path,sys.argv[1:]))

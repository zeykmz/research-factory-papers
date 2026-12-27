"""Independent small-grid checks and reproduction of first.txt."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, floor
from pathlib import Path
import os, subprocess, sys, tempfile

here = Path(__file__).resolve().parent
F = 10**9
grids = (1000, 4000, 16000, 32000, 64000, 128000)

def levels(t, u, v):
    D = t + u + 3*v
    if D < max((1+t)/2, 1-2*t, (5-3*v)/8, 1-3*(t+v)/2):
        return None
    Y = max(D, (17+6*v)/29, (7+6*u)/13, 1-2*(u+v))
    J = min(1-t-2*v, (7+3*(t+u))/13, (5-3*(u-v))/8,
            (11-6*t+6*u)/17, (8+3*t)/14, Q(5,8))
    return D, Y, J

def small():
    result = [[1000, s, 0, 0] for s in (0, 1)]
    den = 1000
    vals = [Q(i, den) for i in range(231)]
    for k, j, i in product(range(75,110),range(95,150),range(180,230)):
        # Necessary even using only D >= 3/5 and J <= 5/8.
        if k >= j or not 600 <= i+j+3*k < 620:
            continue
        corners = [levels(t, u, v) for t,u,v in
                   product(vals[i:i+2], vals[j:j+2], vals[k:k+2])]
        if None in corners:
            continue
        d0, y, J = (op(a) for op, a in zip((min,max,min), zip(*corners)))
        if J <= y:
            continue
        a = Q(ceil(F*(y-d0)/vals[k]), F)
        d = Q(floor(F*(J-y)/vals[k+1]), F)
        mass = Q(4-(i>=200)-(j>=125), 7)
        mass *= Q(1,den**2)/(vals[i+1]*vals[j+1])
        mass *= 1/vals[k]-1/vals[k+1]
        score = floor(10**18 * mass * ((a+d)-(a+d)**2-a+a**2))
        if score:
            row = result[int(i>=200)]
            row[2] += 1
            row[3] += score
    return list(map(tuple, result))

def assignments(factors):
    for places in product(range(3),repeat=len(factors)):
        loads = [0,0,0]
        for where, value in zip(places, factors):
            loads[where] += value
        yield loads

def example():
    # Units 1/30000 give exact endpoints including S/2 at this J.
    n = 30000
    t,u,v,J = 6030,3480,2850,18240
    D,Y,H = levels(Q(t,n),Q(u,n),Q(v,n))
    assert D <= Y < Q(J,n) < H
    L,U = 2*J-n, 2*(n-J)//3
    R,S,w = J-U, J-L, U-L
    a = S//2
    for x,y,z in assignments((t,u,v)):
        if x<=a and y<=U and z<=S-a and a+y+z<=J:
            for r in (a-x,U-y,S-a-z):
                assert all(not p*v<=r<=(p+1)*w for p in range(1+r//v))
    L,U = L+3,U-3
    R,S,w = J-U, J-L, U-L
    for q in range(v+1):
        ranges = []
        for x,y,z in assignments((t,u,v) if q<=w else (t,u,v,q)):
            if y>U:
                continue
            end = min(S-z,J-y-z)
            if y>=L or q<=w:
                ranges.append((x,end))
            else:
                ranges += [(x,min(end,x+w)), (max(x,R-z),end)]
        covered = 0
        for lo,hi in sorted(ranges):
            if lo <= covered:
                covered = max(covered,hi)
        assert covered>=n//3, q
    print('Example passed for every real scale at 2851 first-exponent values.')

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled.')
    if sys.argv[1:] not in ([],['--full']):
        raise SystemExit('Usage: python3 verify.py [--full]')
    data = (here/'first.txt').read_text()
    rows = [tuple(map(int,line.split())) for line in data.splitlines()]
    assert [(n,s) for n,s,c,b in rows] == list(product(grids,(0,1)))
    assert small() == rows[:2]
    print('Rational eight-corner sum agrees at N = 1000.')
    example()
    with tempfile.TemporaryDirectory() as d:
        exe = str(Path(d)/'first')
        subprocess.run([os.getenv('CXX','g++'),'-O3','-std=c++17','-fopenmp',
                        str(here/'first.cpp'),'-o',exe],check=True)
        for m,n in enumerate(grids if '--full' in sys.argv else grids[:2]):
            output = subprocess.check_output([exe,str(n)],text=True)
            assert output.splitlines()==data.splitlines()[2*m:2*m+2]
            print('Reproduced N =',n)

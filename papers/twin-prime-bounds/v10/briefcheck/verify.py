"""Check the short proof independently by a sorted enumeration of fine sections."""
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp

here=Path(__file__).resolve().parent
release=here.parent
v9=release/'prior' if (release/'prior').is_dir() else release.parent/'v9'
brief=release/'brief' if (release/'brief').is_dir() else release

def verify():
    if not __debug__:raise RuntimeError('Enable assertions')
    with TemporaryDirectory() as folder:
        prog=Path(folder)/'control'
        sp.run(['g++','-O3','-std=c++17','-Wall','-Wextra',here/'control.cpp',
                '-lgmpxx','-lgmp','-o',prog],check=True)
        data=sp.run([prog],input=(v9/'weights.txt').read_bytes(),capture_output=True,check=True)
    assert data.stdout==(brief/'brief5000.log').read_bytes()+(brief/'coarse.log').read_bytes()
    assert data.stdout==(here/'check.log').read_bytes() and data.stderr==(here/'count.log').read_bytes()
    b,c,*_,m,q=data.stdout.decode().splitlines()
    x,y,z,upper=map(int,b.split())
    assert x-y+z==upper
    assert int(c.split()[0])==5000
    charge=-(-Fraction(m.split()[-1])*Fraction(10,3)*10**18//1)
    assert charge==int(q.split()[1])
    value=upper+int(c.split()[-1])+charge+1
    assert value<3202540000000000000
    observed=[tuple(map(int,line.split()[3:])) for line in data.stderr.decode().splitlines()[1:]]
    sections=[tuple(map(int,row.split())) for row in (v9/'sections.txt').read_text().splitlines()]
    assert observed==[r[:-1] for r in sections]
    assert all(sum(row[1:-1])==row[-1] for row in sections)
    print('positive sections',sum(r[-1] for r in sections))
    print('short bound at 10^18',value)
    return value

if __name__=='__main__':verify()

"""Check the independent short bound from the contents of this directory."""
from pathlib import Path
from fractions import Fraction
import argparse, os, tempfile, subprocess, sys
here=Path(__file__).resolve().parent

def ledger():
    def lines(p):return (here/p).read_text().splitlines()
    def row(s):return tuple(map(int,s.split()))
    first=lines('brief10000.log')
    second=lines('mass.log')
    assert first+second==lines('check.log')
    assert lines('count.log')==['third correction cells 1794816891',
        'ordered positive sections 4 522735 522648 522446',
        'ordered positive sections 5 1855471 1799294 1742545 1685771']
    assert [row(s.split(' ',1)[1]) for s in second[:6]]==list(enumerate([0,29560,45796,0,0,0],3))
    x,y,z,b=row(first[0])
    n,c=row(first[1])
    assert x-y+z==b and n==10000
    mass=Fraction(second[6].split()[1])
    charge=-(-(10**18*mass*10/3)//1)
    assert second[7]=='charge '+str(charge) and len(second)==8
    direct=b+c+charge+1
    print('B C exterior cutoff three',b,c,charge,1,direct)
    p,q=map(row,lines('plain.log'))
    assert p[:3]==(4,2000,203282998) and q[:3]==(5,1200,608703014)
    total=direct-p[-1]-q[-1]
    print('pointwise deductions',p[-1],q[-1])
    print('short through five',total)
    assert total==3175738523821185646<3176883000000000000
    return total

def replay():
    weights=(here/'weights.txt').read_bytes()
    def test(name,*args):
        return subprocess.run([name,*map(str,args)],input=weights,check=True,capture_output=True,
                              env={'OMP_NUM_THREADS':'2',**os.environ})
    with tempfile.TemporaryDirectory() as work:
        def build(name,*other):
            path=Path(work)/name
            subprocess.run([os.getenv('CXX','g++'),'-std=c++17','-O3',here/(name+'.cpp'),*other,'-o',path],check=True)
            return path
        assert test(build('brief','-fopenmp'),10000).stdout==(here/'brief10000.log').read_bytes()
        assert subprocess.check_output([sys.executable,'-B',here/'mass.py',here/'weights.txt'])==(here/'mass.log').read_bytes()
        print('first calculation of B, C and exterior mass matched',flush=True)
        x=test(build('control','-lgmpxx','-lgmp'))
        assert x.stdout==(here/'check.log').read_bytes() and x.stderr==(here/'count.log').read_bytes()
        print('alternate calculation of B, C and exterior mass matched',flush=True)
        for name in ['point','plain']:
            exe=build(name)
            results=test(exe,4,2000).stdout+test(exe,5,1200).stdout
            assert results==(here/'plain.log').read_bytes()
            print(name,'both grids matched',flush=True)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--full',action='store_true')
    args=p.parse_args()
    ledger()
    if args.full:replay()

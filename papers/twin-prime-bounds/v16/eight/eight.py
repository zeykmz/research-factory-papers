"""Eighth-step correction in 10^-18 units. Use --checks or --full to compile."""
from pathlib import Path
from hashlib import sha256
import argparse,os,subprocess as sp,tempfile
here=Path(__file__).resolve().parent
def prior(v):
    s=here.parent.joinpath(*(['prior']*(16-v)))
    return s if s.is_dir() else here.parent.parent/('v'+str(v))
selected=prior(6)/'third/selected.txt'
weights=prior(9)/'weights.txt'
cases=[(200,4,40,4,40,None,0,0,0),(400,8,80,8,80,'control400.txt',1548,1667366,682060387149),
       (600,111,120,45,75,'control600.txt',270,73690885,4192404040539),
       (600,12,120,12,120,'grid600.txt',4362,187710194,7715441766973),
       (800,148,160,60,100,'grid800.txt',480,1276489803,10632757747483)]
def inputs():
    for path,dig in [(selected,'fba70a642659e1a1ef06ae2877703dd7908faf4fc85a9679c6dd5c7ab3650eb5'),
                     (weights,'5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c')]:
        assert sha256(path.read_bytes()).hexdigest()==dig
    assert len(set(selected.read_text().splitlines()))==3490
def region(n,i,j):
    return 185*n<=1000*i<200*n and 75*n<=1000*j<125*n
def price():
    inputs()
    records=[]
    for n,a,b,c,d,name,count,hits,target in cases[1:]:
        raw=[tuple(map(int,line.split())) for line in (here/name).read_text().splitlines()]
        keys=[(i,j) for i,j,z in raw]
        assert keys==sorted(set(keys)) and len(keys)==count
        assert all(a<=i<b and c<=j<d and i>=j and z>=0 for i,j,z in raw)
        assert sum(z for i,j,z in raw)==target
        records.append(raw)
        print(name,count,target)
    coarse,control,full,fine=records
    assert [(i,j,z) for i,j,z in full if region(600,i,j)]==control
    for n,rows in [(600,control),(800,fine)]:
        assert all(region(n,i,j) for i,j,z in rows)
        assert len(rows)==(15*n//1000)*(50*n//1000)
    # Repeat the split with the boundaries lifted to a common mesh.
    assert all(2400%n==0 and n*15%1000==0 and n*75%1000==0 for n in (600,800))
    def outside(i,j):
        assert not (i*4<444<4*i+4 or j*4<180<4*j+4 or j*4<300<4*j+4)
        return 4*i+4<=444 or 4*j+4<=180 or 4*j>=300
    base=sum(z for i,j,z in full if outside(i,j))
    assert base==sum(z for i,j,z in full)-sum(z for i,j,z in control)
    cost=base+sum(z for i,j,z in fine)
    assert cost==14155795473917
    print('Outside, inside, combined',base,cost-base,cost)
    return cost
def compile_check(full):
    os.environ.setdefault('OMP_NUM_THREADS','2')
    with tempfile.TemporaryDirectory() as wd:
        for forward in [True,False]:
            src='forward' if forward else 'reverse'
            out=Path(wd)/src
            flags=['-O3'] if full else ['-O2','-fsanitize=undefined','-fno-sanitize-recover=all']
            sp.run([os.environ.get('CXX','g++'),'-std=c++17','-fopenmp',*flags,here/(src+'.cpp'),'-o',out],check=True)
            for n,a,b,c,d,name,count,hits,target in cases:
                if not full and n>400:continue
                args=[str(y) for y in (a,b,c,d)]
                opt=[str(n//50),*args,weights] if forward else [weights,selected,*args]
                p=sp.run([out,str(n),*opt],capture_output=True,check=True,input=selected.read_bytes() if forward else b'')
                assert p.stdout==((here/name).read_bytes() if name else b'')
                report=p.stderr.decode().splitlines()[-1].split()
                assert int(report[3] if forward else report[2])==hits and int(report[-1])==target
                print(src,n,a,hits,target,flush=True)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checks',action='store_true')
    parser.add_argument('--full',action='store_true')
    args=parser.parse_args()
    price()
    if args.checks or args.full:compile_check(args.full)
    print('PASS')

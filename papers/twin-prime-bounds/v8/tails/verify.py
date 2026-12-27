"""Direct vs grouped check. Pass --full to repeat the six production grids."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse, os, subprocess

here=Path(__file__).resolve().parent
fine=[(4,2400,5,3),(5,1600,4,2),(6,1600,4,2),(7,1800,4,2),(8,1200,7,3),(9,800,12,3)]
coarse=[(d,200,b,k) for b,k in [(2,1),(3,1),(4,2)] for d in range(4,8)]
coarse.extend((d,200,b,k) for b,k in [(2,3),(4,3),(6,4)] for d in (8,9))

def run(name,*args):
    env=dict(os.environ,OMP_NUM_THREADS=os.getenv('OMP_NUM_THREADS','3'))
    lines=subprocess.check_output([str(name),*map(str,args)],text=True,env=env)
    return [tuple(map(int,line.split())) for line in lines.splitlines()]

def data(name,cases):
    rows=[tuple(map(int,line.split())) for line in (here/name).read_text().splitlines()]
    assert [a[:4] for a in rows]==cases
    assert all(len(a)==5 and 0<a[-1]<10**18 for a in rows)
    return rows

def weights(file):
    d,*v=map(int,file.read_text().split())
    assert d>0 and len(v)%2==0 and v[0] in (120,125) and v[-2:]==[1000,0]
    cuts=v[::2]
    vals=v[1::2]
    assert cuts==sorted(set(cuts)) and all(0<=a<=d for a in vals)
    assert all(x%5==0 or x>=250 for x in cuts)
    def w(x):
        return next((a for c,a in reversed(list(zip(cuts,vals))) if c<=x),d)
    base=min(map(w,range(200,250)))
    for i in range(200,250):
        for j in range(180):
            diff=w(j)+base-d
            assert diff>=0
            assert diff+w(i)-base==max(0,w(i)+w(j)-d)
    print('All first and second bins covered for',file.name,flush=True)

def main():
    if not __debug__:
        raise SystemExit('Keep assertions enabled.')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--weights',type=Path,default=here.parent/'weights.txt')
    p.add_argument('--full',action='store_true')
    a=p.parse_args()
    with TemporaryDirectory() as tmp:
        def build(source):
            exe=Path(tmp)/source
            subprocess.run([os.getenv('CXX','g++'),'-O3','-fopenmp','-std=c++17',
                            str(here/(source+'.cpp')),'-o',str(exe)],check=True)
            return exe
        other,grouped=build('direct'),build('sum')
        cfg=Path(tmp)/'cases'
        cfg.write_text(''.join(f'{d} {b} {k}\n' for d,n,b,k in coarse))
        for wt,src in [(here/'v5.txt','reference.txt'),(a.weights,'coarse.txt')]:
            weights(wt)
            rows=data(src,coarse)
            assert run(other,wt,cfg)==rows
            for row in rows:
                assert run(grouped,*row[:4],wt)==[row],row
            print('Both enumerations match all 18 rows of',src,flush=True)
        production=data('fine.txt',fine)
        if a.full:
            for row in production:
                assert run(grouped,*row[:4],a.weights)==[row],row
                print('Reproduced depth',row[0],flush=True)
        parts=[sum(a[-1] for a in rows) for rows in (production[:4],production[4:],production)]
        assert parts==list(map(int,(here/'sum.txt').read_text().split()))
        print('Numerators for depths 4 to 7, 8 to 9, 4 to 9',*parts)
if __name__=='__main__':
    main()

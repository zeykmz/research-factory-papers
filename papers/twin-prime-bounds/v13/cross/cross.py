"""Compute the added v13 grid by subtracting the union of bad cells from v12.

From the common parent: python3 -B v13/cross/cross.py --v12 v12 --v6 v6 --v9 v9 --output OUT
From a nested release archive: python3 -B cross/cross.py --v12 prior --output OUT
"""
from pathlib import Path
from fractions import Fraction as F
import argparse, os, subprocess as sp, tempfile

here=Path(__file__).resolve().parent
cases={4:4800,5:2000,6:1000,7:800}
def read(s):
    return [tuple(map(int,x.split())) for x in s.splitlines()]
def table(s,d,n):
    *pairs,last=read(s)
    expected=(d,n,n//50,sum(a for i,j,a in pairs))
    assert last==expected
    assert all(4<=j<=i<50 and 0<a<2**63 for i,j,a in pairs)
    assert [r[:2] for r in pairs]==sorted({r[:2] for r in pairs})
    return {(i,j):a for i,j,a in pairs}
def compose(d,n,selected,prices,all_rows,removed_rows):
    hit={(i//4,j//4) for i,j,k in selected}
    assert len(selected)==len(set(selected))==3490 and len(hit)==63
    assert all(128<=i<160 and 80<=j<=i and 28<=k<=min(83,j) for i,j,k in selected)
    old=table(all_rows,d,n)
    bad=table(removed_rows,d,n)
    assert set(bad)<=hit and set(bad)<=set(old)
    def cost(p):
        i,j=p
        return 7*max(0,prices.get(i*5,100000)+prices.get(j*5,100000)-100000)
    valid={}
    for k in sorted(hit):
        a=old.get(k,0)-bad.get(k,0)
        assert a>=0
        if a:valid[k]=a
    total=sum(valid.values())
    output=''.join(f'{i} {j} {x}\n' for (i,j),x in valid.items())+f'{d} {n} {n//50} {total}\n'
    banned=sum(cost(k)*v for k,v in bad.items())
    gross=sum(cost(k)*old.get(k,0) for k in hit)
    gain=sum(cost(k)*v for k,v in valid.items())
    assert gross-banned==gain
    print(d,n,len(bad),len(valid),sum(bad.values()),total,F(gross,100000),F(banned,100000),F(gain,100000),flush=True)
    return output,gain
def main():
    if not __debug__:raise SystemExit('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--v12',type=Path,required=True)
    p.add_argument('--v6',type=Path)
    p.add_argument('--v9',type=Path)
    p.add_argument('--output',type=Path)
    p.add_argument('--check',type=Path,help='Compare extra grid4.txt through grid7.txt with another implementation')
    p.add_argument('--depth',nargs='+',type=int,choices=cases)
    opts=p.parse_args()
    v12=opts.v12
    v6=opts.v6 or v12.joinpath(*(['prior']*6))
    v9=opts.v9 or v12.joinpath(*(['prior']*3))
    s=(v6/'third/selected.txt').read_text()
    (den,),*p=read((v9/'weights.txt').read_text())
    assert den==100000 and [i for i,w in p if i<250]==list(range(120,250,5))
    if opts.output:opts.output.mkdir(parents=True,exist_ok=True)
    gain=0
    print('depth N dropped_rows credited_rows dropped_raw credited_raw weighted_gross weighted_dropped weighted_credited')
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'cross'
        sp.run([os.environ.get('CXX','g++'),'-std=c++17','-O3','-fopenmp',here/'cross.cpp','-o',exe],check=True)
        depths=opts.depth or list(cases)
        assert len(depths)==len(set(depths))
        for d in depths:
            n=cases[d]
            r=sp.run([exe,str(d),str(n)],input=s,capture_output=True,check=True,text=True,env={'OMP_NUM_THREADS':'1',**os.environ})
            key=f'grid{d}.txt'
            grid,unit=compose(d,n,read(s),dict(p),(v12/'density'/key).read_text(),r.stdout)
            gain+=unit
            if opts.check:assert (opts.check/key).read_text()==grid
            if opts.output:
                for name,t in ((key,grid),(f'removed{d}.txt',r.stdout),(f'hits{d}.log',r.stderr)):
                    dest=opts.output/name
                    if dest.exists():assert dest.read_text()==t
                    else:dest.write_text(t)
    print('additional deduction',gain//100000,'exact',F(gain,100000))
if __name__=='__main__':main()

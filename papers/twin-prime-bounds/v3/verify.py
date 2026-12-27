"""Rebuild the bound from the stored integers, with optional program replays."""
import sys,os,hashlib,math,tempfile,subprocess,argparse
from pathlib import Path
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parent
SCALE=10**18
OLD=3164762200427594469
GRIDS={4:4800,5:2000,6:1000,7:800}
def need(x,why):
    if not x:raise ArithmeticError(why)
def get(path):return (ROOT/path).read_text().strip()
def line(path):return list(map(int,get(path).split()))
def dec(x):return f'{x//SCALE}.{x%SCALE:018d}'
def check_source():
    records=get('SHA256SUMS').splitlines()
    for row in records:
        h,p=row.split('  ',1)
        need(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h,p)
    print('verified SHA-256 for',len(records),'files')
def calc():
    from importlib.util import spec_from_file_location,module_from_spec
    info=spec_from_file_location('sw',ROOT/'switch/verify_switch.py')
    sw=module_from_spec(info);info.loader.exec_module(sw)
    B=int(get('core/baseline.txt').split()[-1])
    C=int(get('core/final.txt').split()[-1])
    need((B,C)==(3050622048093882176,47153536343122023),'retained controls')
    need(25000*2*SCALE<math.factorial(70),'main cutoff')
    m=F(get('core/mass.txt').splitlines()[-2].split()[-1])
    need(str(m)==get('core/cross_mass.txt').split()[-1],'mass disagreement')
    mass=math.ceil(m*10**12)
    k,credit,S=sw.total()
    need(mass==29020843042 and S==(mass*k+999999)//10**6-credit,'switched arithmetic')
    small,main,deep={},{},{}
    a=list(map(int,get('placement/zero.txt').splitlines()[-1].split()))
    b=list(map(int,get('placement/join.txt').splitlines()[-1].split()))
    need(a[:2]==[16000,13402904] and b[:2]==[10000,170376],'third level grids')
    for j,n in GRIDS.items():
        d,m0,h,g=line(f'moments/m{j}-{n}.txt')
        need((d,m0,h)==(j,n,n//50) and g>0,'moment grid')
        main[j]=g
        d,m0,t,u,g=line(f'small/low{j}.txt')
        need((d,m0,t,u)==(j,1600,3,3) and g>0,'small grid')
        small[j]=g*4850*1340**(j-2)//(4798*(1340-j+2)**(j-2))
    for j,ng,bg,cg in [(8,1400,4,7),(9,800,6,4)]:
        d,n,t,u,g=line(f'deep/g{j}.txt')
        need((d,n,t,u)==(j,ng,bg,cg) and g>0,'deep grid')
        M=2*(17*n//40-(10-j)*(u+2))
        correction=F(n*t+15,n*t-2)*F(M,M-j+2)**(j-2)
        deep[j]=int(g*correction)
    need(sum(deep.values())==int(get('deep/sum.txt')),'deep subtotal')
    J=a[2]+b[2]
    gain=J+sum(main.values())+sum(small.values())+sum(deep.values())
    need(0<gain<C and 0<S<93693214831420125,'signs')
    v=B+C+1+S-gain
    need(3*SCALE<v<OLD,'comparison')
    return dict(B=B,C=C,placement=J,main=main,small=small,deep=deep,main_saving=gain,
                price=k,credit=credit,switched=S,endpoint=v,decrease=OLD-v)
def run(args,folder=ROOT,threads=None):
    env=dict(os.environ,OMP_NUM_THREADS=threads or os.getenv('OMP_NUM_THREADS','3'))
    return subprocess.run(list(map(str,args)),check=True,env=env,text=True,cwd=folder,stdout=subprocess.PIPE).stdout.strip()
def py(path,*args,threads=None):
    f=ROOT/path
    return run([sys.executable,'-B',f.name,*args],f.parent,threads=threads)
def compare(path,data):
    need(get(path)==data,path)
    print('matched',path,flush=True)
def replay(full):
    with tempfile.TemporaryDirectory() as tmp:
        def compile_one(src):
            out=Path(tmp)/src.replace('/','_').replace('.cpp','')
            run(['g++','-O3','-std=c++17','-fopenmp',ROOT/src,'-o',out])
            return out
        compare('placement/placements.txt',py('placement/placements.py'))
        print(py('placement/check_zero.py'),flush=True)
        print(py('placement/check_join.py'),flush=True)
        compare('placement/join.txt',py('placement/join.py'))
        compare('core/audit.txt',py('core/audit.py'))
        weigh=compile_one('small/wedge.cpp')
        compare('small/coarse.txt',run([compile_one('small/check.cpp')]))
        compare('small/coarse.txt','\n'.join(run([weigh,d,200,2,1]) for d in GRIDS))
        direct=compile_one('moments/moments.cpp')
        compare('moments/coarse.txt',run([compile_one('moments/coarse.cpp')]))
        for d,row in zip(GRIDS,get('moments/coarse.txt').splitlines(),strict=True):
            aa,bb,h,gg=run([direct,d,200]).split()
            need(h=='4' and ' '.join([aa,bb,gg])==row,'coarse moment')
        print(py('deep/replay.py',*(['--fine'] if full else [])),flush=True)
        print(py('switch/verify_switch.py','--full' if full else '--checks',threads='2'),flush=True)
        if not full:return
        zero=compile_one('placement/zero.cpp')
        compare('placement/zero.txt','\n'.join(run([zero,n]) for n in (1000,4000,10000,16000)))
        compare('core/baseline.txt',run([compile_one('core/baseline.cpp'),60000]))
        compare('core/final.txt',run([compile_one('core/precision.cpp'),8000,2,100000]))
        compare('core/cross_mass.txt',py('core/cross_mass.py'))
        m=py('core/mass.py',6000)
        need(m.splitlines()[-2:]==get('core/mass.txt').splitlines()[-2:],'exact mass')
        for j,n in GRIDS.items():
            compare(f'moments/m{j}-{n}.txt',run([direct,j,n]))
            compare(f'small/low{j}.txt',run([weigh,j,1600,3,3]))
if __name__=='__main__':
    need(__debug__,'keep assertions enabled')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--checks',action='store_true',help='compile independent checks and run the smaller grids')
    p.add_argument('--full',action='store_true',help='also regenerate production bounds, requires python-flint')
    opt=p.parse_args()
    check_source()
    v=calc()
    for key,x in v.items():print(key,x)
    print('normalized upper endpoint',dec(v['endpoint']),flush=True)
    need(v['endpoint']==int(get('endpoint.txt')),'endpoint')
    if opt.full or opt.checks:replay(opt.full)
    print('OK')

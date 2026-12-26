"""Check the release. Optional switches actually recompute the expensive parts."""
import argparse, os, subprocess, sys, tempfile, hashlib
from pathlib import Path
base=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
for f in ['integrals','grid','upper','scan','direct']:
    p.add_argument('--'+f,action='store_true')
a=p.parse_args()
if not __debug__:raise RuntimeError("Run without -O")
env=dict(os.environ,OMP_NUM_THREADS=os.environ.get("OMP_NUM_THREADS","3"))
env.pop("PYTHONOPTIMIZE",None)
def need(x,n):
    if not x:raise RuntimeError(n)
def run(directory,args,expected=None,sorted_rows=False):
    wd=base/directory
    print('Checking',directory,*map(str,args),flush=True)
    out=subprocess.run(args,cwd=wd,env=env,text=True,check=True,stdout=subprocess.PIPE).stdout
    if sorted_rows:out=''.join(sorted(out.splitlines(True),key=lambda s:int(s.split()[0])))
    if expected:
        exp=''.join((wd/name).read_text() for name in expected.split('+'))
        need(exp.strip()==out.strip(),[args,exp,out])
    print(out.strip()[-380:],flush=True)
def py(d,c,expected=None):run(d,[sys.executable,'-B',*c.split()],expected)
if (base/'SHA256SUMS').is_file():
    for line in (base/'SHA256SUMS').read_text().splitlines():
        h,k=line.split('  ',1)
        need(h==hashlib.sha256((base/k).read_bytes()).hexdigest(),k)
    print('Source checksums match')
py('count','geometry.py','geometry.log')
py('count','combine.py','combine.out')
py('sieve','combine.py','verified.txt')
py('brun/prefix','check_prefix.py','run.txt')
py('brun/scan','combine.py','result.txt')
py('brun/scan','smoke.py small.txt')
need((base/'brun/scan/counts.txt').read_bytes()==(base/'brun/scan/recount.txt').read_bytes(),'recount mismatch')
py('brun/upper','pole.py'+(' --regenerate' if a.upper else ''))
if a.integrals:
    for f in ('verify.py','crosscheck.py','direct_integral.py'):
        py('maynard',f)
    py('brun/upper','integral.py')
    py('count','switch_linear.py 6000','switch_linear.out')
if a.direct:
    py('sieve','check_direct.py 400','check400.log')
    py('sieve','check_direct.py 1000')
with tempfile.TemporaryDirectory() as tmp:
    def build(d,s,extra=[]):
        target=str(Path(tmp)/s.split('.')[0])
        cc=['cc','-std=c11'] if s.endswith('.c') else ['g++','-std=c++17']
        run(d,cc+['-O3',*extra,s,'-o',target])
        return target
    if a.grid:
        for name,tests in [('unified', [(['400'],'box400.txt'),(['1000'],'box1000.txt')]),
                           ('clip',[(['100','200'],'coarse.txt'),(['50','100'],'fine.txt')])]:
            exe=build('sieve',name+'.cpp',['-ftrapv'])
            for args,out in tests:run('sieve',[exe,*args],out)
        exe=build('count','switch_gain.cpp',['-ftrapv'])
        run('count',[exe,'400'],'switch_gain.out')
        exe=build('count','certify.cpp',['-fopenmp'])
        run('count',[exe,'0','400000'],'baseline400000.log')
        run('count',[exe,'8000','120000'],'replay8000.log')
        exe=build('count','refine.cpp',['-fopenmp'])
        run('count',[exe,'2400','1200'],'gain4.out+gain5.out')
        run('count',[exe,'3200','1600'],'gain4b.out+gain5b.out')
    if a.scan:
        d='brun/scan'
        exe=build(d,'twin30.cpp',['-fopenmp','-DTWIN30_TEST'])
        run(d,[exe,'0','2'],'small.txt',True)
        exe=build(d,'twin30.cpp',['-fopenmp'])
        run(d,[exe,'0','10'],'counts.txt',True)
        exe=build(d,'check.c')
        run(d,[exe,'0','10'],'recount.txt')
print('PASS for the selected checks. See the paper for all analytic and empirical assumptions.')

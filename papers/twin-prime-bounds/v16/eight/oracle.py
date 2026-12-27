"""Inject read-only checks into a temporary local copy of the calculation."""
from pathlib import Path
import tempfile,subprocess,os,sys
base=Path(__file__).resolve().parent
from eight import inputs, selected as pick, weights
inputs()
os.environ['OMP_NUM_THREADS']='1'

src=(base/'forward.cpp').read_text()
assert src.count('void last(')==1 and src.count('++hit;')==1
src=src.replace('void last(', '#include "oracle.hpp"\nvoid last(')
src=src.replace('++hit;', '++hit;examine(z,P,child,inherited,p,a,b);')
src=src.replace('assert(all>=0',r'fprintf(stderr,"oracle %d %d %d %lld\n",sampled,omissions,strict_fail,exclusion_tests);assert(all>=0')
assert src.count('examine(')==1
cases=[(200,4,40,4,40), (400,77,78,36,37), (400,75,78,30,50), (400,40,47,36,45), (600,115,116,57,58)]
selected=pick.read_bytes()

with tempfile.TemporaryDirectory() as td:
    path=Path(td)
    (path/'patched.cpp').write_text(src)
    for name,fn in [('checked',path/'patched.cpp'),('reverse',base/'reverse.cpp')]:
        subprocess.run(['g++','-I',str(base),'-std=c++17','-O3','-fsanitize=undefined','-fno-sanitize-recover=all',str(fn),'-o',str(path/name)],check=True)
    for n,*args in cases:
        a=subprocess.run([path/'checked',str(n),str(n//50),*map(str,args),weights],input=selected,cwd=base,capture_output=True,check=True)
        b=subprocess.run([path/'reverse',str(n),weights,pick,*map(str,args)],cwd=base,capture_output=True,check=True)
        assert a.stdout==b.stdout
        print(n,args,b.stderr.decode().strip())
        for line in a.stderr.decode().splitlines():
            if line.startswith(('Earlier','oracle','terminal')):
                print(line)
        sys.stdout.flush()

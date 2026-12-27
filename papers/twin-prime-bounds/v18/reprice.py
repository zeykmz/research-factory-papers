"""Rebuild both versions of the switched estimates on all labelled sections."""
import argparse,os,hashlib,sys,subprocess as sp
from pathlib import Path
from tempfile import TemporaryDirectory
here=Path(__file__).resolve().parent
def version(i):
    return here.joinpath(*(['prior']*(18-i))) if (here/'prior').is_dir() else here.parent/f'v{i}'
def main():
    if not __debug__:sys.exit('Enable assertions')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--sanitize',action='store_true')
    p.add_argument('--part',choices=['all','window','mixed'],default='all')
    opt=p.parse_args()
    os.environ.setdefault('OMP_NUM_THREADS','2')
    flags=['-std=c++17','-fopenmp','-O3']
    if opt.sanitize:flags+=['-fsanitize=undefined','-fno-sanitize-recover=all']
    assert sys.byteorder=='little'
    v4,v8,v9,v13=(version(i) for i in (4,8,9,13))
    base=v13/'switch'
    w=v9/'weights.txt'
    assert hashlib.sha256(w.read_bytes()).hexdigest()=='5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c'
    with TemporaryDirectory() as wd:
        tmp=Path(wd)
        exe=tmp/'compute'
        def run(src,*args,out,err=None,data=b''):
            sp.run([os.getenv('CXX','g++'),*flags,'-I',base,'-I',v8/'switch',src,'-o',exe],check=True)
            r=sp.run([exe,*args],input=data,cwd=base,capture_output=True)
            if r.returncode or (err and r.stderr!=err.read_bytes()):
                print(r.stderr.decode()[:1000],file=sys.stderr)
                raise RuntimeError(src)
            assert r.stdout==out.read_bytes(),src
            print('Matched',src.name,out.name,flush=True)
        if opt.part!='mixed':
            run(here/'window/window.cpp',w,out=here/'window/full.txt')
            run(here/'windowcheck/interval.cpp',data=w.read_bytes(),out=here/'windowcheck/independent.txt')
        if opt.part!='window':
            for d in range(3,8):
                name=f'sector{d}.log'
                (tmp/name).write_bytes(((v9/'bonus' if d==3 else v4/'switch')/name).read_bytes())
            table=tmp/'slots'
            run(v4/'switch/slots.cpp','4000',table,out=v4/'switch/slots4.log')
            assert table.stat().st_size==66560000
            assert hashlib.sha256(table.read_bytes()).hexdigest()=='f7d507c9717a16f7d2a3a040e33a98f229768ae183cab6d42c872fceb194c0ad'
            run(here/'mixed/price.cpp',table,tmp,w,out=here/'mixed/output.txt',err=here/'mixed/result.log')
            run(here/'mixedcheck/mixed.cpp',table,tmp,w,out=here/'mixedcheck/full.txt',err=here/'mixedcheck/totals.log')
            run(here/'join/complete.cpp',table,tmp,w,out=here/'join/join.txt',err=here/'mixed/result.log')
            sp.run([sys.executable,'-B',here/'join/cross.py',tmp,'--v18',here],check=True)
            f=here/'fused'
            merged=tmp/'fused.cpp'
            sp.run([sys.executable,'-B',f/'collect.py','--v8',v8/'switch','--v13',base,'--v17',version(17)/'prices','--v18',here/'mixedcheck','--output',merged],check=True)
            assert merged.read_bytes()==(f/'fused.cpp').read_bytes()
            run(merged,table,tmp,w,tmp/'detail.txt',tmp/'trace.txt',out=f/'output/full.txt')
            for txt in ('detail.txt','trace.txt'):
                assert (tmp/txt).read_bytes()==(f/'output'/txt).read_bytes()
    print('PASS')
if __name__=='__main__':main()

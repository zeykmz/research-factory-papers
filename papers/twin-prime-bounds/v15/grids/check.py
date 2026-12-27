"""Exhaust the full threshold table independently on a 200 grid."""
from pathlib import Path
from tempfile import TemporaryDirectory
from math import factorial
import subprocess as sp, sys, os
def run(path,short=False):
    if not __debug__:raise SystemExit('Enable assertions')
    here=Path(__file__).resolve().parent
    with TemporaryDirectory() as t:
        exe=Path(t)/'test'
        sp.run([os.environ.get('CXX','g++'),'-O1','-std=c++17','-fopenmp','-DTRACE_ADVANCED',*(['-DSHORT_FINAL'] if short else []),'-fsanitize=undefined','-fno-sanitize-recover',here/'layer.cpp','-o',exe],check=True)
        for d in range(4,8):
            with open(path) as f:
                result=sp.run([exe,str(d),'200'],stdin=f,text=True,capture_output=True,env={**os.environ,'OMP_NUM_THREADS':'1'},check=True)
            assert result.stdout==(here/f'{"small" if short else "test"}{d}.txt').read_text()
            diag,*cells=result.stderr.splitlines()
            assert diag=='200 63 3490 146'
            K=d-1
            weights=[j*(j*K)**K for j in range(97)]
            assert max(weights)<2**62
            L=64**K*factorial(K+1)
            count=0
            for line in cells:
                k,s,r,B,m,y,rho,e=map(int,line.split())
                assert k==K and 0<m<=y and rho==-(-(2**32*B*K**k)//(s+k)**k)<=2**32
                v=-(-y*rho//2**32)
                score,j=max((m*j*L-v*z,j) for j,z in enumerate(weights))
                assert e==score*k*k//(64*(s+k)*L)
                p=j*k*k
                q=64*(s+k)
                assert e*q**(k+1)*factorial(k+1)<=m*p*q**k*factorial(k+1)-y*B*p**(k+1)
                count+=e>0
            print(d,len(cells),count,result.stdout.splitlines()[-1],flush=True)
if __name__=='__main__':
    for short in [False,True]:run(sys.argv[1],short)

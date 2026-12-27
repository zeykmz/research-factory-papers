"""Independent arithmetic replay on the 200 grid, including signed-overflow instrumentation."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp, os, sys
from math import factorial

def check(selected):
    if not __debug__:raise SystemExit('Enable assertions')
    here=Path(__file__).resolve().parent
    with TemporaryDirectory() as t:
        exe=Path(t)/'trace'
        sp.run([os.environ.get('CXX','g++'),'-std=c++17','-O1','-fopenmp','-DTRACE_CELLS',*(['-DINDEPENDENT'] if not selected else []),'-fsanitize=undefined','-fno-sanitize-recover',here.parent/'grids/cross.cpp','-o',exe],check=True)
        for d,n in enumerate([4800,2000,1000,800],4):
            top=10**5*n*4*10**13*(n*3//25)*230000000
            bottom=14*factorial(d)*(n//4)**(d+2)*10**8
            assert top<2**127 and bottom<2**127
            assert 230000000*(3*2400**2+2400+1)<4*10**15
            with open(selected or os.devnull) as f:
                a=sp.run([exe,str(d),'200'],stdin=f,capture_output=True,text=True,env={**os.environ,'OMP_NUM_THREADS':'1'},check=True)
            diagnostics,*cells=a.stderr.splitlines()
            assert diagnostics==('200 63 3490 146' if selected else '200 0 0 0')
            t0=t1=0
            for line in cells:
                K,s,t,r,R,c,b,m,p,v=map(int,line.split())
                assert K+1==d and 0<=b<=c and 10**8<=R<=230000000
                order=K+(t==r)
                den=2*(s+r*(t==r))+order
                if t==r:R=R*(r+1)*(6*(2*r+1)**2+2)//(3*(2*r+1)**3)
                assert p==200*10**5*(c*den+order**2*b)//(m*den)
                assert v==max(p,200*10**5*((c-b)*10**8+R*b)//(m*10**8))
                t0+=p
                t1+=v
            *lines,last=a.stdout.splitlines()
            assert list(map(int,last.split()))[:5]==[d,200,4,t0,t1]
            print(d,top.bit_length(),bottom.bit_length(),len(cells),len(lines),t0,t1)
if __name__=='__main__':check(sys.argv[1] if len(sys.argv)>1 else None)

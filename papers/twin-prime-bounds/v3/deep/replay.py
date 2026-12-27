"""From this directory run python3 replay.py, optionally with --fine."""
import argparse, os, subprocess, tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
env=dict(os.environ,OMP_NUM_THREADS=os.getenv('OMP_NUM_THREADS','3'))
def output(exe,*args):
    return subprocess.run([str(exe),*map(str,args)],text=True,stdout=subprocess.PIPE,
                          cwd=here,check=True,env=env).stdout.strip()
def require(expected,observed):
    if expected!=observed:raise ArithmeticError((expected,observed))
def read(name):return (here/name).read_text().strip()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fine',action='store_true')
    args=p.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        def build(name):
            exe=Path(tmp)/name
            subprocess.run(['g++','-std=c++17','-fopenmp','-O3',str(here/(name+'.cpp')),'-o',str(exe)],check=True)
            return exe
        group=build('group')
        independent=build('check')
        coarse=read('coarse.txt')
        require(coarse,output(independent))
        require(coarse,'\n'.join(output(group,d,200,2,3) for d in (8,9)))
        print('matched both independent coarse sums',flush=True)
        savings=[]
        for depth,n,b,k in [(8,1400,4,7),(9,800,6,4)]:
            line=read(f'g{depth}.txt')
            d,N,B,cut,gain=map(int,line.split())
            require((d,N,B,cut),(depth,n,b,k))
            if gain<=0:raise ArithmeticError(gain)
            C=N*B
            top=2*(17*N//40-(10-d)*(cut+2))
            final=gain*(C+15)*top**(d-2)//((C-2)*(top-d+2)**(d-2))
            savings.append(final)
            print('depth',d,'raw',gain,'after density correction',final)
            if args.fine:
                require(line,output(group,d,N,B,cut))
                print('matched',d,gain,flush=True)
        require(sum(savings),int(read('sum.txt')))
        print('additional saving at scale 10^18',sum(savings))
if __name__=='__main__':main()

import subprocess,tempfile,sys
from pathlib import Path
here=Path(__file__).resolve().parent
def regen(full):
    with tempfile.TemporaryDirectory() as tmp:
        def build(src):
            path=str(Path(tmp)/src)
            subprocess.run(['g++','-std=c++17','-O3','-fopenmp',str(here/(src+'.cpp')),'-o',path],check=True)
            return path
        def compare(file,*args):
            assert (here/file).read_bytes()==subprocess.run(list(map(str,args)),stdout=subprocess.PIPE,check=True).stdout
            print('matched',file,flush=True)
        f=build('fifth')
        compare('cells600.txt',build('check'))
        for n in ([600,1000,1600,3200] if full else [600]):
            compare(f'cells{n}.txt',f,n)
            if n>=1600:compare(f'fine{n}.txt',f,n,800)
if __name__=='__main__':
    assert __debug__
    regen('--full' in sys.argv)

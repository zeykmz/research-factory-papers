"""Check both strip ledgers, replay v7 kernels and change traversal on all grids."""
import argparse
import io
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
from contextlib import redirect_stdout
from check import check,here,root,cases,v7
from cross import calculate

def verify(full):
    if not __debug__:raise RuntimeError('Enable assertions')
    buf=io.StringIO()
    with redirect_stdout(buf):delta=check()
    assert buf.getvalue()==(here/'result.txt').read_text()
    assert delta==calculate(root,here)
    print('two strip ledgers',delta,flush=True)
    with TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        def build(src):
            exe=tmp/src.stem
            sp.run(['g++','-std=c++17','-O3','-I',str(tmp),str(src),'-o',str(exe)],check=True)
            return exe
        for file,title,lower in [('penalty','penalty','N/1000'),('by_pair','ordinary','cut')]:
            code=(v7/'grid'/(file+'.cpp')).read_text()
            old='for(int k='+lower+';'
            assert code.count(old)==1 and code.count('int main(')==1
            path=tmp/(title+'.cpp')
            path.write_text(code.replace(old,'for(int k=3*N/25;'))
            (tmp/(title+'.hpp')).write_text(code.split('int main(')[0])
            exe=build(path)
            for name,params in cases.items():
                if (name=='C')!=(file=='penalty'):continue
                args=params[1:] if name=='C' else params
                got=sp.check_output([exe,*map(str,args)])
                assert got==(here/(name+'.txt')).read_bytes()
                print('original traversal',name,'matches',flush=True)
        if full:
            got=sp.check_output([build(here/'replay.cpp')])
            assert got==b''.join((here/(name+'.txt')).read_bytes() for name in cases)
            print('reversed traversal and explicit masks match all five grids',flush=True)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full',action='store_true')
    verify(parser.parse_args().full)

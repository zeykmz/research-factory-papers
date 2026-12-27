"""Replay the v7 unit numerator on the v6 overlap, without using v13's kernel."""
import os
import subprocess as sp
from pathlib import Path
from tempfile import TemporaryDirectory
from profiles import rows,path,D,Fr
from collections import Counter

inject="""
#include <numeric>
#include <unordered_map>
std::unordered_map<int, std::vector<int>> triples;
void restrict_to_selected(int N){
    const int step=std::lcm(800,N), stepOld=step/800, stepNew=step/N;
    int i,j,k,cnt=0;
    while(std::cin>>i>>j>>k){
        cnt++;
        for(int a=i*stepOld;a<(i+1)*stepOld;a++)
        for(int b=j*stepOld;b<(j+1)*stepOld;b++)
        for(int c=k*stepOld;c<(k+1)*stepOld;c++){
            int u=a/stepNew, v=b/stepNew, w=c/stepNew;
            if(u>=v && v>=w)triples[u*N+v].push_back(w);
        }
    }
    assert(cnt==3490);
    unsigned long long count=0;
    for(auto &entry:triples){
        auto &z=entry.second;
        std::sort(z.begin(),z.end());
        z.erase(std::unique(z.begin(),z.end()),z.end());
        count+=z.size();
    }
    std::cerr<<count<<std::endl;
}
"""

def run():
    if not __debug__:raise SystemExit('Enable assertions.')
    src=path(7,'grid/by_pair.cpp').read_text()
    for old,new in [('using namespace std;',inject+'\nusing namespace std;'),
                    ('I gain=D==4?', 'restrict_to_selected(N); I gain=D==4?'),
                    ('int g=1;', 'if(!triples.count(i*N+j))continue;int g=1;'),
                    ('for(int k=cut;k<=min(j,N/8-1);++k){',
                     'for(int k:triples.at(i*N+j)){if(k<cut||k>min(j,N/8-1))continue;')]:
        assert src.count(old)==1
        src=src.replace(old,new)
    w=dict(rows(9,'weights.txt',1))
    sel=path(6,'third/selected.txt').read_bytes()
    excess=Fr()
    with TemporaryDirectory(dir=Path(__file__).resolve().parent) as td:
        tmp=Path(td); source=tmp/'project.cpp'; exe=tmp/'project'
        source.write_text(src)
        env=dict(os.environ,OMP_NUM_THREADS='1',TMPDIR=str(tmp))
        # No OpenMP flag. No parallel traversal.
        sp.run([os.getenv('CXX','g++'),'-std=c++17','-O3',source,'-o',exe],check=True,env=env)
        for d,n,expected in [(4,4800,737280),(5,2000,57674),(6,1000,8620),(7,800,3490)]:
            p=sp.run([exe,str(d),str(n)],input=sel,capture_output=True,check=True,env=env)
            assert int(p.stderr)==expected
            *out,end=[tuple(map(int,s.split())) for s in p.stdout.splitlines()]
            *ref,_=rows(13,f'cross/orig{d}.txt')
            actual={(i,j):z for i,j,z in out}
            assert len(actual)==len(out) and end==(d,n,n//50,sum(actual.values()))
            assert actual=={(i,j):x for i,j,y,x,g in ref if x}
            amount=sum(Fr(7*max(0,w.get(i*5,D)+w.get(j*5,D)-D),D)*(Fr(y,g)-actual.get((i,j),0)) for i,j,y,x,g in ref)
            print('depth',d,'triples',expected,'positive pairs',len(actual),'removed unit floors',end[-1],'excess debit',amount,flush=True)
            excess+=amount
    assert excess==Fr(6905292246559,300000)
    print('prior overcharge retained',excess)
if __name__=='__main__': run()

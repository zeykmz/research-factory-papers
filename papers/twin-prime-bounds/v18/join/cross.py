"""Cross-check all joined section totals via the two alternate C++ implementations."""
from pathlib import Path
from argparse import ArgumentParser
from tempfile import TemporaryDirectory
import os
import subprocess as sp
import sys

def instrument(root17,root18):
    a=(root17/'prices/reference.cpp').read_text()
    b=(root18/'mixedcheck/mixed.cpp').read_text()
    a=a[a.index('using std::max;'):a.index('    I part=increase')]
    a=a.replace('void tuple(const std::array<int,R>& k,int j,Record& out)','std::pair<I,I> get(const std::array<int,R>& k,int j,I mixed,I oldB,I linecheck)')
    a=a.replace('if(deficit<=0)return;\n    out.all++;','assert(deficit>0);')
    a+='''    assert(tally<=oldB && line.old==linecheck && oldB<=mixed);
    I joint=max(max(guaranteed,mixed)+basic.first+basic.rest,line.old+paired.first+paired.rest);
    return {gross,joint};
}
}
'''
    b='#include <cstdint>\n#include <array>\n#include <cstdio>\n'+b
    b=b.replace('namespace coverage {','namespace alt {\n'+a+'namespace coverage {')
    b=b.replace('    Z old=0,fresh=0;\n};','    Z old=0,fresh=0,inc=0,joint=0;\n};')
    b=b.replace('    read_weight(argv[3]);','    read_weight(argv[3]);alt::setup();alt::fill_options<true>();')
    b=b.replace('                part.changes+=after>before;', '''                part.changes+=after>before;
                auto value=r==4?
                    alt::get<4,true>({t[3],t[2],t[1],t[0]},j,updated+h,h,chord):
                    alt::get<5,true>({t[4],t[3],t[2],t[1],t[0]},j,updated+h,h,chord);
                assert(value.second>=best+value.first);
                part.inc+=num*value.first/den;
                part.joint+=num*value.second/den;
''')
    b=b.replace('<<decimal(g.fresh)<<"\\n";','<<decimal(g.fresh)<<" "<<decimal(g.inc)<<" "<<decimal(g.joint)<<"\\n";')
    assert 'g.joint' in b and 'std::pair<I,I> get' in b
    return b

def main():
    if not __debug__:sys.exit('Assertions required')
    p=ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path)
    p.add_argument('--v18',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--table',type=Path,default=Path(__file__).with_name('join.txt'))
    args=p.parse_args()
    a=args.v18.resolve()
    def version(i):
        return a.joinpath(*(['prior']*(18-i))) if (a/'prior').exists() else a.parent/f'v{i}'
    d=args.folder.resolve()
    weights=version(9)/'weights.txt'
    prev=version(13)/'switch'
    os.environ.setdefault('OMP_NUM_THREADS','1')
    with TemporaryDirectory() as tmp:
        src=Path(tmp)/'check.cpp'
        src.write_text(instrument(version(17),a))
        exe=Path(tmp)/'check'
        sp.run([os.environ.get('CXX','g++'),'-std=c++17','-O3','-fopenmp','-march=native','-I',version(8)/'switch','-I',prev,src,'-o',exe],check=True)
        data=sp.check_output([exe,d/'slots',d,weights],cwd=prev,input=weights.read_bytes())
    rows=lambda x:[tuple(map(int,l.split())) for l in x.splitlines()]
    tab=rows(data)
    assert len(tab)==710
    assert tab==[x[:8] for x in rows(args.table.read_bytes())]
    print('Agreed on all',len(tab),'rows for',sum(x[3] for x in tab),'profiles. Joint credit',sum(x[7] for x in tab))
if __name__=='__main__':main()

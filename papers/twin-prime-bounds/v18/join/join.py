"""Recompute and combine the v18 regional and v17 terminal credits on each section."""
from pathlib import Path
from argparse import ArgumentParser
from tempfile import TemporaryDirectory
from hashlib import sha256
import os
import subprocess as sp
import sys

def instrument(root17,root18):
    a=(root17/'prices/upgrade.cpp').read_text()
    b=(root18/'mixed/price.cpp').read_text()
    # Preserve all terminal expressions and capture both increments before rounding.
    a=a[a.index('using Z='):a.index('        if(surplus==0)return;')]
    a=a.replace('void emit(int z)','Components emit()').replace('++out.profiles;','(void)out;')
    a=a.replace('I loss=chord-max(old,whole);','I basicGain=surplus,robustGain=surplus; I loss=chord-max(old,whole);')
    a=a.replace('surplus=max(guard,surplus-loss);','robustGain=guard; surplus=max(guard,surplus-loss);')
    a+='''        return {surplus,basicGain,robustGain,old,whole,chord,D};
    }
};
}
'''
    a='''namespace later{
    struct Components{long long inc,raw,safe,aux,direct,chord;int d;};
'''+a
    b=b.replace('using I=long long;',a+'using I=long long;',1)
    b=b.replace('I count=0,old=0,now=0;', 'I count=0,old=0,now=0,increment=0,fused=0,rounding=0,loss=0,absorbed=0;')
    b=b.replace('load(argv[1],argv[2]);','load(argv[1],argv[2]);later::prepare(argv[3]);')
    b=b.replace('        mixed+=before;', '''
        mixed+=before;
        later::Task z;
        z.j=j; z.r=r;
        for(int m=0;m<r;m++)z.k[m]=k[m];
        auto v=z.emit();
        assert(v.d==guaranteed && max<I>(0,direct)==v.direct && v.chord==line);
        assert(0<=v.safe && v.safe<=v.inc && v.inc<=v.raw);
        I S=region+terminal_total+uplift;
        I H=max({S+extra,v.aux,v.direct});
        I joint=max(H+v.raw,line+v.safe);
        assert(joint>=revised+v.inc && joint<=cap);
        I terminalCredit=numerator*v.inc/denominator;
        I separate=numerator*(revised+v.inc)/denominator;
        I fused=numerator*joint/denominator;
        I rounding=separate-after-terminalCredit;
        I gap=fused-separate;
        I absorbed=extra-(revised-alternative);
        assert(rounding==0||rounding==1);
        assert(gap>=0 && absorbed>=0);
        if((absorbed>0 || gap>0) && r==4){
            static bool logged[2]={};
            int index=gap>0;
            #pragma omp critical
            {
                if(!logged[index]){
                    cerr<<"sample "<<index<<" j "<<j<<" k";
                    for(int m=0;m<r;m++)cerr<<" "<<k[m];
                    cerr<<" delta "<<delta<<" S "<<S<<" plus "<<extra<<" C "<<v.direct<<" L "<<line<<" G "<<v.raw<<" safe "<<v.safe<<" T "<<v.aux<<" Q "<<alternative<<" newQ "<<revised<<" joint "<<joint<<" gap "<<gap<<" absorbed "<<absorbed<<endl;
                    logged[index]=true;
                }
            }
        }
''')
    b=b.replace('        row.now+=after;', '''        row.now+=after;
        #pragma omp atomic update
        row.increment+=terminalCredit;
        #pragma omp atomic update
        row.fused+=fused;
        #pragma omp atomic update
        row.rounding+=rounding;
        #pragma omp atomic update
        row.loss+=gap;
        #pragma omp atomic update
        row.absorbed+=(absorbed>0);
''')
    b=b.replace('<<row.now<<"\\n";','<<row.now<<" "<<row.increment<<" "<<row.fused<<" "<<row.rounding<<" "<<row.loss<<" "<<row.absorbed<<"\\n";')
    assert 'row.absorbed<<' in b and 'Components emit()' in b
    return b

def main():
    if not __debug__:sys.exit('Assertions required')
    p=ArgumentParser(description=__doc__)
    p.add_argument('folder',type=Path,help='directory containing slots and sector3.log through sector7.log')
    p.add_argument('--v18',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--values',type=Path,help='v18 mixed output prior to combining with terminal')
    args=p.parse_args()
    a=args.v18.resolve()
    def version(i):
        return a.joinpath(*(['prior']*(18-i))) if (a/'prior').exists() else a.parent/f'v{i}'
    d=args.folder.resolve()
    slots=d/'slots'
    assert sha256(slots.read_bytes()).hexdigest()=='f7d507c9717a16f7d2a3a040e33a98f229768ae183cab6d42c872fceb194c0ad'
    for m in range(3,8):
        sector=f'sector{m}.log'
        ref=version(9)/'bonus' if m==3 else version(4)/'switch'
        assert (d/sector).read_bytes()==(ref/sector).read_bytes()
    weights=version(9)/'weights.txt'
    assert sha256(weights.read_bytes()).hexdigest()=='5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c'
    prev=version(13)/'switch'
    os.environ.setdefault('OMP_NUM_THREADS','1')
    with TemporaryDirectory() as tmp:
        src=Path(tmp)/'check.cpp'
        src.write_text(instrument(version(17),a))
        exe=Path(tmp)/'check'
        sp.run([os.environ.get('CXX','g++'),'-std=c++17','-O3','-fopenmp','-march=native','-I',a/'mixed','-I',prev,src,'-o',exe],check=True)
        data=sp.check_output([exe,slots,d,weights],cwd=prev)
    rows=lambda x:[tuple(map(int,l.split())) for l in x.splitlines()]
    tab=rows(data)
    old=rows((version(17)/'prices/main.txt').read_bytes())
    assert len(tab)==len(old)==710
    if args.values:
        assert [x[:6] for x in tab]==rows(args.values.read_bytes())
    for x,y in zip(tab,old):
        assert x[:4]==y[:4] and x[6]==y[-1]
        assert x[7]==x[5]+x[6]+x[8]+x[9] and 0<=x[8]<=x[3]
    assert sum(x[4] for x in tab)==330061483622115+21503580428289
    print('totals',*(sum(x[i] for x in tab) for i in range(3,11)),file=sys.stderr)
    sys.stdout.buffer.write(data)
if __name__=='__main__':main()

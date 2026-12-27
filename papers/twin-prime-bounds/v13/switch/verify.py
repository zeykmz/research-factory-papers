"""Verify mixed estimates at the first two extractions of the v9 switched account."""
import argparse,os,subprocess,sys,tempfile
from fractions import Fraction
from pathlib import Path
from hashlib import sha256

here=Path(__file__).resolve().parent
digest='f7d507c9717a16f7d2a3a040e33a98f229768ae183cab6d42c872fceb194c0ad'

def earlier(path,k):
    for _ in range(k):
        path=path/'prior' if (path/'prior').is_dir() else path.parent/('v'+str(int(path.name[1:])-1))
    return path

def previous():
    for root in here.parents:
        for p in (root/'v9',root/'prior/prior/prior/prior',root/'prior/prior/prior',root/'prior/prior',root/'prior',root):
            if (p/'bonus/sector3.log').is_file() and (p/'weights.txt').is_file():return p
    raise FileNotFoundError('Use --v9 PATH to select the v9 source archive.')

def rows(path,drop=0):
    return [tuple(map(int,l.split())) for l in path.read_text().splitlines()[drop:]]

def regional(v9):
    weights=(v9/'weights.txt').read_bytes()
    assert sha256(weights).hexdigest()=='5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c'
    # Reconstruct each choice from the original v9 fourth-factor rows.
    old=rows(v9/'switch/matrix.txt')
    fine=rows(v9/'bonus/regions.txt')
    assert len(old)==len({x[:3] for x in old})==29
    assert len(fine)==len({x[:3] for x in fine})==84
    assert all(34<=i<40 and 20<=j<39 and 6<=k<12 and min(m,v)>0 for i,j,k,m,v in fine)
    coarse=[]
    for i,j in sorted({p[:2] for p in fine}):
        group=[p for p in fine if p[:2]==(i,j)]
        coarse.append((8000,4,i,j,sum(p[-2] for p in group),sum(p[-1] for p in group)))
    assert coarse==[x for x in rows(v9/'fourth/matrix.txt') if x[:2]==(8000,4) and x[2]<40]
    assert {(i//2,j//2,k) for i,j,k,m,v in fine}=={x[:3] for x in old}
    revised=[];changes=[]
    for a,b,c,*terms in old:
        assert len(terms)==5 and min(terms)>=0
        x=terms[-1]
        y=sum(v for i,j,k,m,v in fine if (i//2,j//2,k)==(a,b,c))
        changes.append((a,b,c,x,y,max(0,y-x)))
        revised.append((a,b,c,sum(terms[:-1])+max(x,y)))
    assert sum(v[-1]>0 for v in changes)==13 and sum(v[-1] for v in changes)==121969378766381
    assert changes==rows(v9/'bonus/changes.txt')
    assert [(3,10000,2422971756890954)]+revised==rows(v9/'bonus/sector3.log')

def ledger(v9):
    regional(v9)
    v4=earlier(v9,5)/'switch'
    original=(v4/'c8.log').read_text().splitlines()
    assert original[1]=='C 8000 2 54116282346118231'
    for name,value in (('bands1.txt',55051185492132075),('bands.txt',54116282346118231)):
        assert (here/name).read_text().splitlines()[0]==original[0]
        data=rows(here/name,1)
        assert [(a,b) for a,b,c in data]==[(i,j) for i in range(20) for j in range(i+1)]
        assert min(c for a,b,c in data)>=0 and sum(c for a,b,c in data)==value
    pairs={(a,b):c for a,b,c in data}
    debit=0
    for d in range(3,8):
        src=v9/'bonus' if d==3 else v4
        head,*rest=rows(src/f'sector{d}.log')
        assert head[0]==d and sum(r[-1] for r in rest)==head[-1]
        debit+=head[-1]
        for i,j,k,c in rest:
            assert 0<=k<=j<=i<20 and c>0
            pairs[i,j]-=c
    assert min(pairs.values())>=0 and debit==34282856481134504
    numerator=3211533703347000001+sum(pairs.values())
    price=-(-numerator//10**6)
    assert price==3231367129212
    mass=Fraction((v9/'mass.txt').read_text().splitlines()[6].split()[-1])
    assert (v9/'cross_mass.txt').read_text().split()[-1]==str(mass)
    gross=-(-(mass*price*10**6)//1)
    previous=v9/'bonus/result.log'
    report=here/'result.txt'
    expected=f'base savings {debit} upper cap {price} columns 840'
    assert previous.read_text().splitlines()[0]==report.read_text().splitlines()[0]==expected
    old,now,audit=rows(previous,1),rows(report,1),rows(here/'audit.txt')
    assert len(old)==len(now)==len(audit)==2
    sums=[0]*3
    for r,(a,b,z,s) in enumerate(zip(old,now,audit,rows(v9/'sections.txt'),strict=True),4):
        assert a==b[:4] and len(b)==6 and b[0]==s[0]==z[0]==r and b[1]==s[-1]
        assert 0<b[2]<=b[3]<=b[4]<=b[5]
        assert z[1]+z[3]+z[5]==b[1] and z[2]+z[4]+z[6]==b[3] and z[7]>=b[3]
        print('Length, sections, v9, first only, mixed',r,b[1],*b[3:])
        for i in range(3):sums[i]+=b[i+3]
    assert sum(row[-1] for row in audit)-sums[0]==133277318077192
    base,first,final=(gross-s for s in sums)
    assert base==90561708500619157 and final==90546705116498114
    print('Gross, old, first only, mixed upper',gross,base,first,final)
    print('Decrease against v9',base-final)
    return final

def test(v9,full,table):
    v8=earlier(v9,1)/'switch'
    v4=earlier(v9,5)/'switch'
    with tempfile.TemporaryDirectory() as wd:
        tmp=Path(wd)
        def build(src,include):
            exe=tmp/src.stem
            args=[os.getenv('CXX','g++'),'-O3','-std=c++17','-fopenmp','-Wno-return-type','-I',include,'-I',here,src,'-o',exe]
            subprocess.run(args,check=True)
            return exe
        def go(*args):
            return subprocess.run(args,check=True,capture_output=True,cwd=here)
        bands=build(here/'bands.cpp',v4)
        for n,d,name in [('1000','1','bands1.txt'),('8000','2','bands.txt')]:
            if not full and n=='8000':break
            data=go(bands,n,d)
            assert data.stdout==(here/name).read_bytes()
            print(data.stderr.decode().strip(),flush=True)
        # Compare the two independent arrays directly, including the entries
        # that do not win on any production section.
        probes=['''#define main first_main
#include "price.cpp"
#undef main
int main(){
    setup();pair_setup();
    for(int k=120;k<400;k++)for(int w=0;w<2;w++){
        cout.write((char*)firstU[w][k],200*8);
        cout.write((char*)pairprice[w][k],210*8);
    }
    cout.write((char*)firstD,sizeof(firstD));
}''','''#define main other_main
#include "average.cpp"
#undef main
#include "secondary.hpp"
int main(){
    audit::table();audit::makeSingles();audit::makePairs();
    for(int k=120;k<400;k++)for(int w=0;w<2;w++){
        cout.write((char*)audit::single[k+400*w],200*8);
        cout.write((char*)audit::pairCost[k+400*w],210*8);
    }
    cout.write((char*)audit::direct,sizeof(audit::direct));
}''']
        results=[]
        for i,body in enumerate(probes):
            src=tmp/f'probe{i}.cpp'
            src.write_text(body+'\n')
            results.append(go(build(src,v8)).stdout)
        assert len(results[0])==529800*8 and results[0]==results[1]
        print('New price table entries matched',len(results[0])//8,flush=True)
        if not full:return
        if table is None:
            table=tmp/'table'
            assert go(build(v4/'slots.cpp',v4),'4000',table).stdout==(v4/'slots4.log').read_bytes()
        else:
            assert sys.byteorder=='little'
            table=table.resolve()
        if sys.byteorder=='little':
            assert sha256(table.read_bytes()).hexdigest()==digest
        for d in range(3,8):
            name=f'sector{d}.log'
            src=v9/'bonus' if d==3 else v4
            (tmp/name).write_bytes((src/name).read_bytes())
        for name in ('price.cpp','cross.cpp'):
            p=go(build(here/name,v8),table,tmp,v9/'weights.txt')
            assert p.stdout==(here/'result.txt').read_bytes()
            if name=='price.cpp':assert p.stderr==(here/'audit.txt').read_bytes()
            print('All priced sections matched with',name,flush=True)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--v9',type=Path)
    parser.add_argument('--table',type=Path,help='use an existing little-endian v4 slot table after checking the digest')
    parser.add_argument('--checks',action='store_true')
    parser.add_argument('--full',action='store_true')
    args=parser.parse_args()
    root=args.v9.resolve() if args.v9 else previous()
    os.environ.setdefault('OMP_NUM_THREADS','2')
    ledger(root)
    if args.checks or args.full:test(root,args.full,args.table)

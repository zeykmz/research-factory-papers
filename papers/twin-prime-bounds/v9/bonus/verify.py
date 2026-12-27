"""Mixed fourth-factor estimates. Verify the ledger and optionally rebuild the grids and prices."""
import argparse, os, subprocess, sys, tempfile
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

here=Path(__file__).resolve().parent
digest='f7d507c9717a16f7d2a3a040e33a98f229768ae183cab6d42c872fceb194c0ad'

def rows(src):
    return [tuple(map(int,line.split())) for line in src.read_text().splitlines()]

def v4switch(v8):
    root=v8
    for n in (7,6,5,4):
        root=root/'prior' if (root/'prior').is_dir() else root.parent/f'v{n}'
    return root/'switch'

def group(v9,n,step,file):
    src=rows(here/file)
    assert [r[:3] for r in src]==sorted(set(r[:3] for r in src))
    block=Counter()
    count=Counter()
    fine=Counter()
    for i,j,k,c,x in src:
        assert 34<=i<40 and 20<=j<39 and 6<=k<12 and x>0 and c>0
        count[i,j]+=c
        block[i,j]+=x
        fine[i//2,j//2,k]+=x
    data=[r for r in rows(v9/'fourth/matrix.txt') if r[:2]==(n,step) and r[2]<40]
    assert [(n,step,i,j,count[i,j],block[i,j]) for i,j in sorted(block)]==data
    if n==8000:
        assert len(src)==84 and len(block)==52 and sum(count.values())==1935983
    print('N, input rows, positive triples, pair bins, regions',n,len(src),sum(count.values()),len(block),len(fine))
    return fine

def ceiling(x):return -((-x)//1)

def ledger(v8,v9):
    v4=v4switch(v8)
    group(v9,2000,1,'coarse.txt')
    new=group(v9,8000,4,'regions.txt')
    old=Counter()
    base=Counter()
    for t,u,v,*terms in rows(v9/'switch/matrix.txt'):
        assert len(terms)==5 and min(terms)>=0
        old[t,u,v]=terms[-1]
        base[t,u,v]=sum(terms[:-1])
    assert len(old)==29 and set(old)==set(new)
    assert sum(old.values())==625746079097599 and sum(new.values())==736123419786472
    revised=old|new
    gain=sum((new-old).values())
    assert len(new-old)==13 and len(old-new)==16 and gain==121969378766381
    assert [(*k,old[k],new[k],revised[k]-old[k]) for k in sorted(old)]==rows(here/'changes.txt')
    print('Old, new, mixed fourth, increase',sum(old.values()),sum(new.values()),sum(revised.values()),gain)
    def sector(fourth,file):
        all_terms=base+fourth
        total=sum(all_terms.values())
        assert [(3,10000,total)]+[(*k,all_terms[k]) for k in sorted(all_terms)]==rows(file)
        return total
    common=sector(revised,here/'sector3.log')
    assert common==sector(old,v9/'switch/sector3.log')+gain
    for d in range(4,8):
        head,*data=rows(v4/f'sector{d}.log')
        assert head[0]==d and head[-1]==sum(r[-1] for r in data)
        common+=head[-1]
    mass=Fraction((v9/'mass.txt').read_text().splitlines()[6].split()[-1])
    assert (v9/'cross_mass.txt').read_text().split()[-1]==str(mass)
    def price(savings,src):
        cap=ceiling(Fraction(3211533703347000000+54116282346118231+1-savings,10**6))
        head,*data=src.read_text().splitlines()
        assert head==f'base savings {savings} upper cap {cap} columns 840'
        assert len(data)==2
        total=0
        for line,record in zip(data,rows(v9/'sections.txt'),strict=True):
            length,hits,control,credit=map(int,line.split())
            assert (length,hits)==(record[0],record[-1]) and 0<control<credit
            total+=credit
        print('Savings and cap',savings,cap)
        return ceiling(cap*mass*10**6),total
    g0,x0=price(common-gain,v9/'switch/result.log')
    g,x=price(common,here/'result.log')
    assert g0-x0==90561867748577476 and g-x==90561708500619157
    print('Gross decrease, credit decrease, net decrease',g0-g,x0-x,g0-x0-g+x)
    print('Mixed gross, credit, upper',g,x,g-x)
    return g-x

def adapt(tmp,v9):
    # Restrict t to the switched range and retain a third bin index.
    # Only the counters and output change. Keep the fourth-factor kernels intact.
    def patch(filename,until,replacements,body):
        c=(v9/filename).read_text()
        start,c2=c.split(until)
        for a,b in replacements:
            assert start.count(a)==1
            start=start.replace(a,b)
        c=start+body+'\n};\nint main('+c2.split('\nint main(')[1]
        (tmp/Path(filename).name).write_text(c)
    patch('fourth/child.cpp','            count[t-34]',[
        ('count[10][19]={},amount[10][19]={};','count[6][19][13]={},amount[6][19][13]={};'),
        ('t<44','t<40'),('I cells=0,total=0;',''),
        ('total+=value;cells++;','int z=100*k/n; amount[t-34][u-20][z]+=value; count[t-34][u-20][z]++;')
    ],r'''        }
        for(int t=0;t<6;t++)for(int u=0;u<19;u++)for(int z=0;z<13;z++)
            if(count[t][u][z])cout<<t+34<<" "<<u+20<<" "<<z<<" "<<count[t][u][z]<<" "<<amount[t][u][z]<<"\n";
    }''')
    patch('fourth/sweep.cpp','            total[it-34]',[
        ('total[10][19]={}, count[10][19]={};','total[6][19][13]={}, count[6][19][13]={};'),
        ('it<44','it<40'), ('I val=0, cnt=0;',''),
        ('val+=p;cnt++;','int z=100*v/n; total[it-34][iu-20][z]+=p; count[it-34][iu-20][z]++;')
    ],r'''        }
        for(int it=0;it<6;it++)for(int iu=0;iu<19;iu++)for(int z=0;z<13;z++)
            if(count[it][iu][z])std::cout<<it+34<<" "<<iu+20<<" "<<z<<" "<<count[it][iu][z]<<" "<<total[it][iu][z]<<"\n";
    }''')
    s=(v9/'switch/independent.cpp').read_text()
    assert s.count('34160887102368123LL')==1
    (tmp/'independent.cpp').write_text(s.replace('34160887102368123LL','34282856481134504LL'))

def replay(v8,v9,full,table):
    v4=v4switch(v8)
    cmd=subprocess.check_output
    with tempfile.TemporaryDirectory() as wd:
        tmp=Path(wd)
        adapt(tmp,v9)
        def build(src):
            exe=tmp/src.stem
            subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17','-fopenmp','-I',v9/'fourth',src,'-o',exe],check=True)
            return exe
        for src in ('child.cpp','sweep.cpp'):
            exe=build(tmp/src)
            assert cmd([exe,'2000','1'])==(here/'coarse.txt').read_bytes()
            if full:assert cmd([exe,'8000','4'])==(here/'regions.txt').read_bytes()
            print('Matched regional bins with',src,flush=True)
        if not full:return
        if table is None:
            table=tmp/'slots.bin'
            assert cmd([build(v4/'slots.cpp'),'4000',table])==(v4/'slots4.log').read_bytes()
        else:
            assert sys.byteorder=='little'
        if sys.byteorder=='little':
            assert sha256(table.read_bytes()).hexdigest()==digest
        for d in range(3,8):
            file=f'sector{d}.log'
            (tmp/file).write_bytes(((here if d==3 else v4)/file).read_bytes())
        for source in [v8/'switch/average.cpp',tmp/'independent.cpp']:
            assert cmd([build(source),table,tmp,v9/'weights.txt'])==(here/'result.log').read_bytes()
            print('Repriced all sections with',source.name,flush=True)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required.')
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--v8',type=Path)
    p.add_argument('--v9',type=Path)
    p.add_argument('--checks',action='store_true')
    p.add_argument('--full',action='store_true')
    p.add_argument('--table',type=Path,help='reuse a little-endian v4 slot table after digest verification')
    opt=p.parse_args()
    v9=opt.v9.resolve() if opt.v9 else (here.parent if (here.parent/'weights.txt').is_file() else here.parent.parent/'v9')
    v8=opt.v8.resolve() if opt.v8 else (v9/'prior' if (v9/'prior').is_dir() else v9.parent/'v8')
    ledger(v8,v9)
    os.environ.setdefault('OMP_NUM_THREADS','2')
    if opt.full or opt.checks:replay(v8,v9,opt.full,opt.table)

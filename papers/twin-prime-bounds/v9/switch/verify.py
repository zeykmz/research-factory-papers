"""Check v9 inactive-region totals, then optionally regenerate all decisions."""
import argparse, os, subprocess, sys, tempfile
from collections import Counter
from functools import cache
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

here=Path(__file__).resolve().parent
digest='f7d507c9717a16f7d2a3a040e33a98f229768ae183cab6d42c872fceb194c0ad'
costs=[1281830703051231,349612316021300,19421501366116,24391778588327,625746079097599]

def rows(path):
    return [tuple(map(int,line.split())) for line in path.read_text().splitlines()]

def gather(parts):
    cols=[]
    for part in parts:
        cells=Counter()
        for i,j,k,x in part:
            assert 0<=k<13 and k<=j<=i<20 and x>0
            cells[i,j,k]+=x
        cols.append(cells)
    return [(*key,*(col[key] for col in cols)) for key in sorted(set().union(*cols))]

def previous(v,steps):
    for _ in range(steps):
        v=v/'prior' if (v/'prior').is_dir() else v.parent/('v'+str(int(v.name[1:])-1))
    return v

def as_rows(data):
    return [tuple(map(int,line.split())) for line in data.splitlines()]

def ceiling(x):return -((-x)//1)

@cache
def offsets(shape):
    """Sum distribution of ordered-within-label offsets by Gaussian binomials."""
    if not shape:return (1,)
    (width,m),*tail=shape
    a=list(offsets(tuple(tail)))+[0]*(m*(width-1))
    for j in range(1,m+1):
        # Multiply by (1-z^(width+j-1))/(1-z^j), up to final degree.
        d=width+j-1
        for t in range(d,len(a))[::-1]:a[t]-=a[t-d]
        for t in range(j,len(a)):a[t]+=a[t-j]
    return tuple(a)

def sections(src,r):
    den,*numbers=map(int,(src/'weights.txt').read_text().split())
    cuts,w=numbers[::2],numbers[1:-1:2]
    assert cuts[0]==120 and cuts[-1]==1000 and numbers[-1]==0
    assert all(x<y for x,y in zip(cuts,cuts[1:]))
    assert len(w)+1==len(cuts) and all(0<=x<=den for x in w)
    widths=[b-a for a,b in zip(cuts,cuts[1:])]
    counts=[0]*r
    profiles=0
    def visit(labels,need,span):
        nonlocal profiles
        pending=r-len(labels)
        if pending:
            for i in range(labels[-1] if labels else 0,len(w)):
                if pending*cuts[i]>=need:break
                visit(labels+[i],need-cuts[i],span+widths[i])
            return
        if span<=need:return
        heights=[w[i] for i in labels]
        if sum(heights)<=den+sum(max(0,x+y-den) for j,x in enumerate(heights) for y in heights[:j]):return
        profiles+=1
        poly=offsets(tuple(sorted((widths[i],m) for i,m in Counter(labels).items())))
        for j in range(1,r):
            if 0<=need-j<len(poly):counts[j]+=poly[need-j]
    visit([],1000,0)
    return profiles,(*counts[1:],sum(counts))

def ledger(v8,v9):
    v4=previous(v8,4)/'switch'
    matrix=rows(here/'matrix.txt')
    assert len(matrix)==29 and all(len(r)==8 and min(r)>=0 for r in matrix)
    assert [sum(r[c] for r in matrix) for c in range(3,8)]==costs
    assert [r[:4] for r in matrix]==rows(v4/'sector3.log')[1:]
    assert rows(here/'sector3.log')==[(3,10000,sum(costs))]+[(*r[:3],sum(r[3:])) for r in matrix]
    control=sum(x for n,s,i,j,c,x in rows(v8/'fourth/matrix.txt') if (n,s)==(16000,4) and i<40)
    assert control==costs[-1]
    assert (here/'sweep.hpp').read_text()==(v8/'fourth/sweep.cpp').read_text().split('    void go() const {')[0]+'};\n'
    common=sum(costs)
    for d in range(4,8):
        first,*rest=rows(v4/f'sector{d}.log')
        assert first[0]==d and first[2]==sum(r[-1] for r in rest)
        common+=first[2]
    cap=ceiling(Fraction(3211533703347000000+54116282346118231+1-common,10**6))
    print('Five columns',*costs)
    print('Original, revised and increase on 29 regions',costs[0],sum(costs),sum(costs[1:]))
    print('Common savings x 10^18, new cap x 10^12',common,cap)
    def price(base,name):
        entry,*credits=(here/name).read_text().splitlines()
        assert entry==f'base savings {common} upper cap {cap} columns 840'
        assert len(credits)==2
        net=0
        info=(base/'mass.txt').read_text().splitlines()
        for r,line in enumerate(credits,4):
            profiles,sections_row=sections(base,r)
            print('r, counts by offset, total',r,*sections_row)
            assert [r,profiles]==list(map(int,info[r-3].split()))
            length,count,alt,actual=map(int,line.split())
            assert (r,*sections_row)==rows(base/'sections.txt')[r-4]
            assert (length,count)==(r,sections_row[-1]) and 0<alt<actual
            net+=actual
        m=Fraction(info[6].split()[-1])
        assert (base/'cross_mass.txt').read_text().split()[-1]==str(m)
        gross=ceiling(cap*m*10**6)
        print(name,'gross, repriced credits and switched upper x 10^18',gross,net,gross-net,flush=True)
        return gross-net
    revised=price(v9,'result.log')
    control=price(v8,'control.log')
    old=int(next(r.split()[-1] for r in (v8/'account.txt').read_text().splitlines() if r.startswith('switch gross')))
    assert old==90435856350856712 and control==90433868347717490
    assert revised==90561867748577476
    print('Switched decrease at fixed v8 weights',old-control,flush=True)
    return revised

def cmd(*args):
    return subprocess.check_output(args)

def checks(v8,v9,full,table,control):
    v4=previous(v8,4)/'switch'
    v7=previous(v8,1)/'grid'
    flags=[os.environ.get('CXX','g++'),'-O3','-std=c++17','-fopenmp','-I',v7]
    with tempfile.TemporaryDirectory() as temp:
        tmp=Path(temp)
        def build(src,exe):
            subprocess.run([*flags,src,'-o',tmp/exe],check=True)
            return tmp/exe
        primary=[build(v4/'inactive.cpp','old')]+[build(here/(key+'.cpp'),key) for key in ('inactive','wedge','head','child')]
        direct=build(here/'cross.cpp','cross')
        for a,b,c,filename in [(4000,4000,2,'coarse.txt'),(10000,16000,4,'matrix.txt')]:
            if not full and b>4000:break
            data=[as_rows(cmd(exe,*args)) for exe,args in zip(primary,[(str(a),),(str(b),),(str(b),),(str(b),),(str(b),str(c))])]
            assert data[0][0][:2]==(3,a)
            assert data[0][0][-1]==sum(r[-1] for r in data[0][1:])
            data[0]=data[0][1:]
            assert gather(data)==rows(here/filename)
            assert cmd(direct,str(a),str(b),str(c))==(here/filename).read_bytes()
            print('All five columns agree on both traversals',a,b,c,flush=True)
        if not full:return
        if table is None:
            table=tmp/'slots.bin'
            assert cmd(build(v4/'slots.cpp','buildslots'),'4000',table)==(v4/'slots4.log').read_bytes()
        else:
            assert sys.byteorder=='little'
        if sys.byteorder=='little':
            assert sha256(table.read_bytes()).hexdigest()==digest
        for i in range(3,8):
            p=f'sector{i}.log'
            (tmp/p).write_bytes(((here if i==3 else v4)/p).read_bytes())
        for source in [v8/'switch/average.cpp',here/'independent.cpp']:
            exe=build(source,source.stem)
            assert cmd(exe,table,tmp,v9/'weights.txt')==(here/'result.log').read_bytes()
            print('Repriced every v9 section with',source.name,flush=True)
            if control:
                assert cmd(exe,table,tmp,v8/'weights.txt')==(here/'control.log').read_bytes()
                print('Repriced every v8 control section with',source.name,flush=True)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required.')
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('--v8',type=Path)
    arg.add_argument('--v9',type=Path)
    arg.add_argument('--control',action='store_true',help='also reprice v8 weights in --full')
    arg.add_argument('--checks',action='store_true')
    arg.add_argument('--full',action='store_true')
    arg.add_argument('--table',type=Path,help='reuse a local v4 little-endian table after a digest check')
    a=arg.parse_args()
    root=here.parent
    v8=a.v8.resolve() if a.v8 else (root/'prior' if (root/'prior').is_dir() else root.parent/'v8')
    v9=a.v9.resolve() if a.v9 else (root if (root/'weights.txt').is_file() else root.parent/'v9')
    ledger(v8,v9)
    os.environ.setdefault('OMP_NUM_THREADS','2')
    if a.full or a.checks:checks(v8,v9,a.full,a.table,a.control)

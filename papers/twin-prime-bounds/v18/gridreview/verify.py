"""Production geometry, historical column lineage and an actual failed pointwise split."""
from argparse import ArgumentParser
from array import array
from collections import Counter
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
from math import lcm
import os
from pathlib import Path
import subprocess as sp
from tempfile import TemporaryDirectory

def parse(data):
    return [tuple(map(int,x.split())) for x in data.splitlines()]

class Data:
    def __init__(self,path):
        self.root=path
    def version(self,i):
        if i==18:return self.root
        if (self.root/'prior').is_dir():return self.root.joinpath(*(['prior']*(18-i)))
        return self.root.parent/f'v{i}'
    @cache
    def hashes(self,i):
        return {f:h for h,f in (ln.split(maxsplit=1) for ln in (self.version(i)/'SHA256SUMS').read_text().splitlines())}
    def raw(self,i,file):
        data=(self.version(i)/file).read_bytes()
        if i!=18:assert sha256(data).hexdigest()==self.hashes(i)[file],(i,file)
        return data
    def read(self,i,file):
        return parse(self.raw(i,file))

def witness():
    N=4800
    T=lambda a:min(4*(N+a),8*N-12*a)
    def cap(x,n):
        return min(5*N,4*(N+x+n),8*N-12*x)
    i,j,k,z=785,442,406,353
    assert 800*(j+1)<=80*N and (i//24,j//24)==(32,18)
    assert T(i+k+2)>8*(i+k+2+2*(j+1))
    assert T(i+k+2)>8*(i+j+3*k+5)
    # The 1,3 parent selection dominates all other options throughout.
    other=max(cap(i,1),cap(i+j,2),cap(i+j+k,3),cap(j+k,2),5*N-3*k)
    assert other<T(i+k)==23964 and cap(i+k,2)==23972
    assert T(i+k)+T(i+k+2)==47936
    # Terminal choice 2,3,4 is uniformly valid. No other child has as large a level.
    assert T(j+k+z+3)>8*(j+k+z+3+2*(i+1))
    alt=max(cap(i+z,2),cap(j+z,2),cap(i+j+z,3),cap(i+k+z,3))
    assert alt==23760
    assert T(j+k+z)+T(j+k+z+3)==47940
    assert T(j+k+z+3)==23952
    # Upper bound all new child candidates on a positive volume earlier box,
    # for the entire last interval. Offsets (0,.02),(.98,1),(.98,1).
    lo=T(i+k+F(98,100))
    hi=max(alt,T(j+k+z+F(196,100)))
    assert lo==F(599198,25) and hi==F(599112,25) and lo>hi
    M,Q=200000,10**13
    start=-(-(23972-8*(i+j+k))*M//(8*z))-M
    inc=4*M//(8*(z+1))
    assert (start,inc)==(572522,282) and M<start<start+inc<3*M
    d0=(2*M*Q//start)-(2*M*Q//(start+inc))-4000
    reserve=z*d0+z*d0//(2*z+1)
    assert (d0,reserve)==(3439619265,1215902977632)
    print('Production witness',i,j,k,z,'parent >=',lo,'new masks <=',hi,'conditional surplus 0, reserve',reserve)

def cpp(src):
    a=src.raw(18,'paired/lift.cpp').decode()
    b=src.raw(18,'direct/direct.cpp').decode()
    b=b[b.index('bool selected['):b.index('// (k+1)')]
    a=a[:a.index('struct Totals {')]
    # Run a single production prefix. Check the precise level pair and price.
    hook='reflected+=reflected/(2*r+1);'
    assert a.count(hook)==1
    a=a.replace(hook,hook+'''
                if(r==353){
                    assert(H==23972&&H2==47936&&d==0&&d2==4);
                    assert(basic==0&&diff==3439619265LL);
                    assert(reflected==1215902977632LL);
                    done=true;
                }
''')
    return '''#include<bits/stdc++.h>
bool done=false;
'''+a+b+'''
int main(int argc,char**argv){
    assert(argc==2 && sizeof(unsigned)==4);
    selection();
    tables(); init_ratio();
    Mask A0[1]{},A1[2],A2[4],A3[8];
    append<0>(A1,A0,0,785);append<1>(A2,A1,785,442);append<2>(A3,A2,1227,406);
    Bound root=base(785,442,406,4800);
    auto p=gains<3>(A3,4800,1633,406,root,step(step(step(R0,785),442),406),7LL*786*443*407,1,96,true);
    assert(done&&p.paid>0&&p.next>=p.paid);
    for(int N:{4800,2000,1000,800,1600,600}){
        ifstream f(argv[1]);
        auto orig=cin.rdbuf(f.rdbuf());
        auto exclude=make_runs(N);
        cin.rdbuf(orig);
        vector<unsigned> rows;
        for(auto& [pair,ks]:exclude)for(int k:ks){
            auto [i,j]=pair;
            assert(!clear_cell(i,j,k,N));
            assert(i<1024&&j<1024&&k<1024);
            rows.push_back((i<<20)+(j<<10)+k);
        }
        assert(is_sorted(rows.begin(),rows.end()));
        size_t counted=0;
        for(int i=N/50;i<N/4;i++)for(int j=N/50;j<=i;j++){
            if(!marked[200*i/N][200*j/N])continue;
            for(int k=N/50;k<=j && k<3*N/25;k++)if(!clear_cell(i,j,k,N))counted++;
        }
        assert(counted==rows.size());
        unsigned sz=rows.size();
        cout.write((char*)&sz,4);
        cout.write((char*)rows.data(),4*sz);
    }
}
'''

def geometry(src,selected):
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/'audit'
        sp.run([os.environ.get('CXX','g++'),'-O2','-std=c++17','-x','c++','-','-o',exe],input=cpp(src).encode(),check=True)
        path=src.version(6)/'third/selected.txt'
        proc=sp.run([exe,path],input=path.read_bytes(),capture_output=True,check=True)
        result=array('I',proc.stdout)
    assert result.itemsize==4
    at=0
    for N,reported in zip([4800,2000,1000,800,1600,600],parse(proc.stderr),strict=True):
        common=lcm(N,800);run=common//800;block=common//N
        def bins(a):
            return set(p//block for p in range(a*run,(a+1)*run))
        actual=set()
        raw=0
        for x,y,z in selected:
            for i,j,k in product(bins(x),bins(y),bins(z)):
                if i>=j>=k:
                    raw+=1
                    actual.add((i<<20)+(j<<10)+k)
        count=result[at];at+=1
        assert len(actual)==count
        assert all(h in actual for h in result[at:at+count])
        assert all(result[i]<result[i+1] for i in range(at,at+count-1))
        at+=count
        assert reported==(N,len({v>>10 for v in actual}),raw,count)
        print('Mesh, ordered projections, distinct, repeated',N,raw,count,raw-count)
    assert at==len(result)

def ledger(src,selected):
    touched={(i//4,j//4) for i,j,k in selected}
    assert len(touched)==63
    assert src.raw(9,'weights.txt')==src.raw(15,'side/weights.txt')==src.raw(14,'compact/base/weights.txt')
    values=src.read(9,'weights.txt')
    assert values[0]==(100000,)
    # Expand each run on the 1000 grid and verify whole-block constancy.
    w=[];val=100000
    for k,v in values[1:]:
        assert k>len(w)
        w.extend([val]*(k-len(w)));val=v
    assert len(w)==1000 and val==0
    assert all(len(set(w[i:i+5]))==1 for i in range(0,250,5))
    def weight(i,j):
        return 7*max(0,w[5*i]+w[5*j]-100000)
    assert weight(32,18)>0
    def check(raw,d,n):
        *rows,tail=raw
        assert tail==(d,n,n//50,*map(sum,zip(*(r[2:] for r in rows))))
        assert sorted(set(r[:2] for r in rows))==[r[:2] for r in rows]
        assert all(4<=j<=i<50 for i,j,*_ in rows)
        return rows
    def start(v,name,d,n):
        return Counter({(i,j):a for i,j,a in check(src.read(v,name),d,n)})
    # Check the inherited withdrawal on the raw v6 support hyperedges.
    cubes=set(selected)
    rounding=F()
    for d,n in enumerate((4800,2000,1000,800),4):
        paid=Counter()
        for line in src.read(6,f'third/edges{d}.txt'):
            if len(line)!=2:continue
            key,amount=line
            q,code=divmod(key,8)
            q,k=divmod(q,100)
            i,j=divmod(q,160)
            targets=[(a,a+1) if code&b else (a,) for a,b in zip((i,j,k),(4,2,1))]
            if any(t in cubes for t in product(*targets)):paid[i//4,j//4]+=amount
        *witnesses,foot=src.read(13,f'cross/orig{d}.txt')
        assert foot==(d,n,n//50,sum(paid.values()))
        assert paid==Counter({(i,j):old for i,j,old,y,g in witnesses})
        for i,j,old,y,g in witnesses:
            assert g==7-sum(a>=b for a in (i,j) for b in (25,31,36))
            assert (i,j) in touched and g>0 and old>=g*y
            rounding+=F((old-g*y)*weight(i,j),100000*g)
    assert rounding==F(6905292246559,300000)
    print('Historical excess withdrawal, kept intact',rounding)
    history=base=short=ordinary=excluded=fullold=fullnew=0
    for label,d0,sizes in [('grid',4,(4800,2000,1000,800)),('short',5,(1600,800,600))]:
        for d,n in enumerate(sizes,d0):
            name=f'{label}{d}.txt'
            def layer(v,path):
                rows=check(src.read(v,path+name),d,n)
                for i,j,a,b,c in rows:
                    assert 0<=a<=b and 0<=c<=b-a and b>0
                    if label=='short' or (i,j) not in touched:assert b==a+c
                return (Counter({(i,j):a for i,j,a,_,_ in rows}),Counter({(i,j):b for i,j,_,b,_ in rows}),
                        tuple(sum(weight(*r[:2])*r[l] for r in rows) for l in range(2,5)),len(rows))
            if label=='grid':
                old=start(10,'moment/'+name,d,n)
                increase=start(12,'density/'+name,d,n)
                removal=start(13,f'cross/removed{d}.txt',d,n)
                assert removal<=increase and set(removal)<=touched
                left,right,price,_=layer(14,'compact/grids/')
                assert old+increase==left
                history+=sum(weight(i,j)*(v-removal[i,j]) for (i,j),v in increase.items())+price[2]
            prev,curr,p,_=layer(15,'grids/')
            if label=='grid':
                assert prev==right
                base+=p[2]
            else:base+=p[1]
            assert src.raw(18,'paired/'+name)==src.raw(18,'direct/'+name)
            here,_,q,lines=layer(18,'paired/')
            assert curr==here and p[1]==q[0]
            if label=='grid':
                fullold+=q[0];fullnew+=q[1]
                ordinary+=q[2];excluded+=q[1]-q[0]-q[2]
            else:short+=q[2]
            print(name,'rows, eligible change, excluded change',lines,q[2],q[1]-q[0]-q[2])
    assert history==114480333502947837859
    assert (ordinary,short,excluded)==(1496430852152979036,84892263877889538,7547834034636077)
    prev=history+base
    new=prev+ordinary+short
    assert prev==133238150553062137016 and new==134819473669093005590
    side=sum(p for d,n in enumerate((4000,2200,1600,1200,1000,1000,800,800),4) for x,y,p in src.read(15,f'side/t{d}-{n}.txt'))
    assert side==26315050899287
    assert int(src.raw(15,'endpoint.txt'))==int(src.raw(14,'endpoint.txt'))+history//100000-prev//100000-side
    assert new//100000-prev//100000==15813231160309
    assert fullnew//100000-fullold//100000==15039786861876
    print('Joint numerators old, new',prev,new)
    print('Overpayment if overlap ignored',(new+excluded)//100000-new//100000)
    print('Extended and separate decreases',new//100000-prev//100000,fullnew//100000-fullold//100000)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    p=ArgumentParser(description=__doc__)
    p.add_argument('--v18',type=Path,default=Path(__file__).resolve().parents[1])
    src=Data(p.parse_args().v18.resolve())
    selected=src.read(6,'third/selected.txt')
    assert len(selected)==len(set(selected))==3490
    witness()
    geometry(src,selected)
    ledger(src,selected)
    print('PASS')

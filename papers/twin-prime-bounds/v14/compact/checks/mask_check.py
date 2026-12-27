"""Diagnostic for ordered.cpp. Compare pruned lists with full mask enumeration at N=200."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp, os, sys
here=Path(__file__).resolve().parent
source=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'grids/ordered.cpp'
sel=Path(sys.argv[2]) if len(sys.argv)>2 else None
probe=r'''
// Independent rebuilt levels use units of 1/(8N), not cusp losses.
long long visitedLevel[8],visitedChild[8];
int marks[8];
struct Cand {int size,selected,hi_test,lo_test;};
Cand plain(int k,int mask){
    int size=0, selected=0,lo=0,hi=0,maxLo=0,maxHi=0;
    for(int i=0;i<k;i++){
        bool used=mask>>i&1;
        int x=marks[i];
        if(used){size++;selected+=x;continue;}
        maxLo=max(maxLo,lo+2*x);
        maxHi=max(maxHi,hi+2*(x+1));
        lo+=x;hi+=x+1;
    }
    return {size,selected,maxHi,maxLo};
}
void parentcheck(int N,int k,Levels code,int sum,int last){
    assert(last==marks[k-1]);
    int total=0;
    int H=0,P=0,C=0;
    auto cp=[&](int top,int middle,int high){
        P=max({P,top+H,middle});H=max(H,top);C=max(C,high);
    };
    auto T=[&](int s){return min(4*N+4*s,8*N-12*s);};
    for(int j=1;j<=k;j++){
        int x=marks[j-1];total+=x;
        if(j<3)continue;
        if(j==3){
            int a=5*N-3*x,b=8*N-16*marks[1];
            cp(min(a,b),min(2*a-3,2*b-16),min(a-3,b-16));
        }
        for(int mask=1;mask<(1<<j);mask++){
            if(j==3 && (mask==2||mask==4))continue;
            if(j>=4 && mask<=(1<<(j-1)))continue;
            if(j==4 && (mask==12||mask==15))continue;
            auto a=plain(j,mask);
            int u=a.selected,v=u+a.size;
            bool conditional=j>3||mask==5||mask==6;
            if(conditional && T(u)<=8*(u+a.lo_test))continue;
            int peak=max(T(u),T(v));
            if(4*u<=N && N<=4*v)peak=5*N;
            int mid=min(8*N+4*(u+v),16*N-12*(u+v));
            int hi=conditional && T(v)<=8*(v+a.hi_test)?0:T(v);
            cp(peak,mid,hi);
        }
        if(j&1)assert(C>8*(total+j+2*(x+1)));
    }
    assert(total==sum && 5*N-H==code.a && 10*N-P==code.reflected() && 5*N-C==code.corner);
    visitedLevel[k+1]++;
}
void childcheck(int N,int j,int z,int p,Pair q){
    marks[j-1]=z;
    auto T=[&](int s){return min(4*N+4*s,8*N-12*s);};
    int best=0,both=0;
    bool match=false;
    for(int mask=(1<<(j-1))+1;mask<(1<<j);mask++){
        if(j==4&&(mask==12||mask==15))continue;
        auto a=plain(j,mask);
        int u=a.selected,v=u+a.size;
        if(T(v)<=8*(v+a.hi_test))continue;
        int mid=min(8*N+4*(u+v),16*N-12*(u+v));
        if(mid<=10*N-p)continue;
        best=max(best,min(T(u),T(v)));
        both=max(both,T(u)+T(v));
        if(u==N/4-q.distance&&a.size==q.n)match=true;
    }
    assert(match && 5*N-best==q.single && 10*N-both==q.both);
    visitedChild[j]++;
}
'''
if not __debug__:raise SystemExit("Enable assertions")
expected={4:(9557,11630),5:(54837,39194),6:(126255,29236),7:(122358,17789)}
s=source.read_text()
def replace(old,new):
    global s
    assert s.count(old)==1,old
    s=s.replace(old,new)
replace('template<int D> struct Grid',probe+'\ntemplate<int D> struct Grid')
replace('int total=t+u+v;', 'marks[0]=t;marks[1]=u;marks[2]=v;int total=t+u+v;')
replace('Levels now=old;', 'marks[R]=z;Levels now=old;')
replace('int h=cap-old.a-8*sum;', 'parentcheck(N,K,old,sum,last);int h=cap-old.a-8*sum;')
replace('int u=q.single,v=q.both;', 'childcheck(N,D,z,p,q);int u=q.single,v=q.both;')
s=s[:s.rindex('}')]+'''    fprintf(stderr,"%d %lld %lld\\n",d,visitedLevel[d],visitedChild[d]);
}
'''
with TemporaryDirectory() as tmp:
    exe=Path(tmp)/'inspect'
    sp.run([os.getenv('CXX','g++'),'-x','c++','-std=c++17','-O3',*(['-DINDEPENDENT'] if sel is None else []),'-','-o',exe],input=s,text=True,check=True)
    for d in range(4,8):
        p=sp.run([exe,str(d),'200'],input=sel.read_bytes() if sel else b'',capture_output=True)
        print(p.stderr.decode().strip(),flush=True)
        p.check_returncode()
        assert tuple(map(int,p.stderr.split()))==(d,*expected[d])
        print('Footer',p.stdout.decode().splitlines()[-1],flush=True)

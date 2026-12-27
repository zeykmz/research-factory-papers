"""Cross-check the new nonlinear arithmetic on deterministic synthetic inputs."""
import argparse
from collections import Counter
from importlib.util import spec_from_file_location, module_from_spec
from math import prod
import os
from pathlib import Path
import random
import subprocess
import tempfile

SOURCE = r'''
#define main original_main
#include "direct.cpp"
#undef main
template<int T> void evaluate(){
    using R=Grid<T>;
    constexpr int k=T-1;
    typename R::Indices v{};
    Z b=1;
    int s=0;
    for(int& x:v){
        if(scanf("%d",&x)!=1)std::exit(2);
        s+=x;
        b*=x+1;
    }
    long long h,y;
    if(scanf("%lld%lld",&h,&y)!=2)std::exit(3);
    I den=R::power(s+k);
    I rho=((b*R::power(k)<<32)-1)/den+1;
    I tax=R::coefficient(y,rho);
    printf("%lld %lld %lld %lld %d\n",(long long)rho,(long long)tax,
           (long long)R::min_product(v),(long long)R::nonlinear(h,tax,s,v[0]),R::trial(h,tax));
}
int main(){
    int d;
    while(scanf("%d",&d)==1)switch(d){
        case 4:evaluate<4>();break;
        case 5:evaluate<5>();break;
        case 6:evaluate<6>();break;
        case 7:evaluate<7>();break;
        default:std::exit(4);
    }
    return 0;
}
'''

def sample(n):
    gen=random.Random(488183)
    for d,limit in enumerate([4800,2000,1000,800],4):
        K=d-1
        for j in range(n):
            grid=gen.choice((200,limit,200*gen.randint(1,limit//200)))
            cut=grid//50
            if j%5==0:
                k=tuple(range(cut+K,cut,-1))
            elif j%5==1:
                k=(grid//4-1,grid//4-2)+tuple(range(grid*3//25-1,grid*3//25-(K-1),-1))
            else:
                k=tuple(sorted(gen.sample(range(cut+1,grid//4),K),reverse=True))
            assert len(k)==K and len(set(k))==K
            r=gen.choice([2,cut,min(k[-1]-1,grid*3//25-1)])
            y=2*(r+1)*gen.choice((1,2,10**10,2*10**13,gen.randrange(1,2*10**13+1)))
            h=gen.choice((0,1,y,y-1,y//2,gen.randint(1,y)))
            yield d,k,h,y

def run(here,refpath,count):
    spec=spec_from_file_location('integer_reference',refpath)
    ref=module_from_spec(spec)
    spec.loader.exec_module(ref)
    tests=list(sample(count))
    raw=''.join(' '.join(map(str,(d,*k,h,y)))+'\n' for d,k,h,y in tests)
    with tempfile.TemporaryDirectory(dir=here) as folder:
        tmp=Path(folder)
        env=dict(os.environ,TMPDIR=folder,OMP_THREAD_LIMIT='1',OMP_NUM_THREADS='1')
        source=tmp/'stress.cpp'
        exe=tmp/'stress'
        source.write_text(SOURCE)
        subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O2','-fopenmp','-I',here,
                        '-fsanitize=undefined','-fno-sanitize-recover=all',source,'-o',exe],
                       env=env,check=True)
        result=subprocess.run([exe],check=True,input=raw,text=True,stdout=subprocess.PIPE,env=env)
    cases=Counter()
    for (d,k,h,y),record in zip(tests,result.stdout.splitlines(),strict=True):
        K=d-1
        rho,penalty,b,g,j=map(int,record.split())
        assert rho==ref.ceil(2**32*prod(t+1 for t in k)*K**K,(sum(k)+K)**K)
        assert penalty==ref.ceil(y*rho,2**32)
        assert b==ref.paired(k)
        assert g==ref.uplift(k,h,y)
        L,costs=ref.penalty(K)
        assert j==max((i*h*L-penalty*v,i) for i,v in enumerate(costs))[1]
        cases[d]+=1
    assert all(cases[k]==count for k in (4,5,6,7))
    print('Synthetic arithmetic checks',dict(cases))
    print('PASS')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    here=Path(__file__).resolve().parent
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--count',type=int,default=3000)
    parser.add_argument('--ref',type=Path,default=here.parent/'adversary'/'replay.py')
    args=parser.parse_args()
    run(here,args.ref.resolve(),args.count)

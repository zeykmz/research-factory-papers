// g++ -O3 -std=c++17 independent.cpp -lgmpxx -lgmp -o independent
// ./independent 60000 [s60000.txt] > reconstructed.txt
#ifdef NDEBUG
#error Enable assertions
#endif
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <vector>

using I = std::int64_t;
using U = std::uint64_t;
using std::min;
using std::max;

struct Block {
    U count=0, total=0;
    bool present=false;
};
static Block reference[20][20][20];

void load(const char* file) {
    std::ifstream data(file);
    assert(data);
    int x,y,z,previous=-1;
    U c,v;
    while(data>>std::ws && !data.eof()){
        data>>x>>y>>z>>c>>v;
        assert(data && 20>x && x>=y && y>=z && z>=0 && c && v);
        int index=400*x+20*y+z;
        assert(index>previous);
        previous=index;
        reference[x][y][z]={c,v,true};
    }
    assert(data.eof());
}

// Precompute rounded endpoints with exact rational operations. In addition,
// compare each to the unrounded four-term polynomial in the atanh argument.
std::vector<U> endpoints(int n) {
    int limit=3*n/20;
    std::vector<U> table;
    mpz_class scale("10000000000000");
    static_assert(sizeof(unsigned long)>=8);
    for(int v=0;v<=limit;v++){
        mpz_class d=12*(3*n/25)+v;
        mpq_class z=mpq_class(v)/d;
        mpq_class z2=z*z, state=24*n*scale*z/d;
        mpz_class result=0;
        mpq_class exact=state*(1+z2*(mpq_class(1,3)+z2*(mpq_class(1,5)+z2/7)));
        for(int k=1;k<=7;k+=2){
            mpz_class q=state.get_num()/state.get_den();
            result+=q/k;
            state=z2*q;
        }
        assert(result<=exact && exact-result<8);
        assert(result>=0 && result*800000<(mpz_class(1)<<64));
        assert(table.empty() || table.back()<=result);
        table.push_back(result.get_ui());
    }
    return table;
}

I cube(I t){return t<=0?0:t*t*t;}

struct PairRule {
    int correction,high,low;
};

int main(int argc,char** argv) {
    assert(argc==2 || argc==3);
    const int n=std::atoi(argv[1]);
    assert(n>=1000 && n<=60000 && n%1000==0);
    if(argc==3)load(argv[2]);
    const auto values=endpoints(n);
    const int width=n/1000,a=120*width,b=140*width;
    std::vector<PairRule> rules(2*b);
    for(int p=2*a;p<2*b;p++){
        // Positive-part integral over the square by finite differences of cubes.
        I t=p-n/4;
        int extra=int(2*(cube(t+2)-2*cube(t+1)+cube(t)));
        int l=3*(n-p)-12*a, r=6*n-15*p-12*a;
        rules[p]={l-6-extra,min(l,r),min(l-12,r-36)};
    }
    U cells=0,raw=0,crossing=0,clipped=0,tied=0;
    int seen=0,paying=0;
    // Scan all 1540 ordered coarse blocks including unlisted zero blocks.
    // No sum cutoff. Within a block visit the largest fine index first.
    for(int x=0;x<20;x++)
    for(int y=0;y<=x;y++)
    for(int z=0;z<=y;z++){
        Block out;
        const int lx=a+width*x,ly=a+width*y,lz=a+width*z;
        for(int i=lx+width-1;i>=lx;--i)
        for(int j=min(i,ly+width-1);j>=ly;--j)
        for(int k=min(j,lz+width-1);k>=lz;--k){
            int sum=i+j+k;
            int best=0,chosen=-1;
            // Reverse tie order: accept equality to favor the smallest omitted index.
            for(int omit:{i,j,k}){
                int candidate=rules[sum-omit].correction-6*omit;
                if(candidate>=best)best=candidate,chosen=omit;
            }
            if(!best)continue;
            auto t=rules[sum-chosen];
            int high=t.high-6*chosen;
            int low=max(0,t.low-6*chosen);
            assert(low<=best && best<high && size_t(high)<values.size());
            U span=high-low,delta=values[high]-values[low];
            U reduce=(delta*(high-best)+span-1)/span;
            U g=values[high]-reduce;
            U weight=U(2*i+1)*(2*j+1)*(2*k+1);
            int repeats=(1+(i==j))*(1+(k==i)+(k==j));
            U cost=((g*800000)/weight)/repeats;
            out.total+=cost;
            ++out.count;
            crossing+=(sum-chosen==n/4-1);
            clipped+=(t.low<6*chosen);
            tied+=(repeats!=1);
        }
        ++seen;
        if(argc==3){
            auto expected=reference[x][y][z];
            if(expected.count!=out.count || expected.total!=out.total || expected.present!=(out.total>0)){
                std::cerr<<"Different block "<<x<<' '<<y<<' '<<z<<" expected "<<expected.count<<' '<<expected.total
                         <<" reconstructed "<<out.count<<' '<<out.total<<'\n';
                return 1;
            }
        }
        if(out.total){
            ++paying;
            std::cout<<x<<' '<<y<<' '<<z<<' '<<out.count<<' '<<out.total<<'\n';
        }
        cells+=out.count;
        raw+=out.total;
    }
    assert(seen==1540);
    std::cerr<<"N blocks positive zero cells raw crossing clipped tied\n"
             <<n<<' '<<seen<<' '<<paying<<' '<<seen-paying<<' '<<cells<<' '<<raw
             <<' '<<crossing<<' '<<clipped<<' '<<tied<<'\n';
}

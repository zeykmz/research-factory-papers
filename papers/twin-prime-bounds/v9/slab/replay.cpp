// Alternative outer traversal with explicit subset reconstruction.
// The v7 leaf kernels are supplied by verify.py at build time.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <cstdint>
#include <iostream>
#include <vector>
namespace penalty {
#include "penalty.hpp"
}
namespace ordinary {
#include "ordinary.hpp"
}

namespace replay {
using std::min;
using std::max;
using ordinary::Bound;
using ordinary::Mask;
using W=__int128;
using I=int64_t;
std::array<int,6> x{};
I totals[50][50];

template<int K> void masks(Mask* store){
    for(int m=0;m<(1<<K);m++){
        int b=0,c=0;
        Mask result{};
        for(int p=0;p<K;p++){
            if(m&(1<<p)){
                result.sum+=x[p];
                ++result.n;
            } else {
                result.lo=max(result.lo,b+2*x[p]);
                result.hi=max(result.hi,c+2*(x[p]+1));
                b+=x[p];
                c+=x[p]+1;
            }
        }
        store[m]=result;
    }
}

// Descend one factor at a time. The final one-dimensional sums use
// the same integer v7 leaf operations as the inherited moment tables.
template<int K,int D> void descend(int N,Bound parent){
    int total=0,run=0;
    W denominator=7;
    bool distinct=true;
    for (int p=0;p<K;p++){
        run=(p && x[p]==x[p-1])?run+1:1;
        denominator*=run*(x[p]+1);
        distinct=distinct && run==1;
        total+=x[p];
    }
    Mask data[1<<K];
    masks<K>(data);
    int cutoff=N/50;
    if constexpr(K==D-1){
        auto v=ordinary::gains<K>(data,N,total,x[K-1],parent,1,denominator,run,cutoff,distinct);
        totals[200*x[0]/N][200*x[1]/N]+=v;
    } else {
        for(int t=x[K-1];t>=cutoff;--t){
            x[K]=t;
            int gate=8*(total+K+3*(t+1));
            if constexpr(K==4)if(gate>=5*N)continue;
            if constexpr(K==5)if(8*(total+t+6+3*(cutoff+1))>=5*N)continue;
            auto next=parent;
            ordinary::levels<K>(data,t,N,next);
            if(next.pairSum>=10*N)continue;
            if constexpr(K==4)if(next.corner<=gate)continue;
            descend<K+1,D>(N,next);
        }
    }
}

template<int D>void sweep(int N){
    for(auto& row:totals)for(I& a:row)a=0;
    // Sweep from the third coordinate upwards. A necessary condition for
    // any payment is i+j+3*k < 5*N/8 with i>=j>=k.
    for(int k=N/8-1;k>=3*N/25;--k)
    for(int j=k;8*(2*j+3*k)<5*N;++j)
    for(int i=j;8*(i+j+3*k)<5*N;++i){
        assert(i<N/4 && i+4*j<N);
        if constexpr(D==3){
            totals[i*200/N][j*200/N]+=penalty::cell(i,j,k,N,2);
        } else {
            auto base=ordinary::base(i,j,k,N);
            if(base.pairSum>=10*N || base.corner<=8*(i+j+3*k+5))continue;
            x[0]=i;x[1]=j;x[2]=k;
            descend<3,D>(N,base);
        }
    }
    I sum=0;
    for(int i=0;i<50;++i)for(int j=0;j<=i;++j)if(totals[i][j]){
        std::cout<<i<<" "<<j<<" "<<totals[i][j]<<"\n";
        sum+=totals[i][j];
    }
    std::cout<<D<<" "<<N<<" "<<(D==3?2:N/50)<<" "<<sum<<"\n";
}
}
int main(){
    penalty::tables();
    replay::sweep<3>(8000);
    ordinary::tables();
    replay::sweep<4>(4800);
    replay::sweep<5>(2000);
    replay::sweep<6>(1000);
    replay::sweep<7>(800);
}

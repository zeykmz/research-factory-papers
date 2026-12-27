// Two constructions of the linear sieve values. All arithmetic is integral.
#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using i64=std::int64_t;
using wide=__int128_t;
constexpr i64 Q=10000000000000LL;
constexpr int M=200000, edges=12*M;
using Series=std::array<std::vector<i64>,2>;
Series build(i64 scale,bool corrected) {
    Series value;
    for (auto& h:value) h.resize(edges+1);
    // Store the constant plus twice the sum of all points to the left,
    // treating the delayed initial point with half weight.
    wide prefix[2]={4*wide(scale)*M,0};
    for(int k=M;k<=edges;++k) for(int g=0;g<2;++g) {
        int a=(g==0?2:1)*M, m=k-M;
        wide z=prefix[g];
        if(m>=a) {
            i64 ordinate=value[1-g][m];
            if(m==a) prefix[g]-=ordinate;
            z=prefix[g]+ordinate;
            prefix[g]+=2*wide(ordinate);
            if(corrected) {
                const i64 early=g==0 ? scale : -2*scale;
                const i64 end=(wide(value[g][m-M])-ordinate)*M/m;
                z+=(wide(early)-end)/(6*M);
            }
        }
        assert(0<=z && z<=wide(3*scale)*(2*k));
        value[g][k]=z/(2*k);
    }
    return value;
}
std::vector<i64> certify() {
    auto original=build(Q,false), companion=build(1000000000000000000LL,true);
    for(int g=0;g<2;++g){
        i64 lo=0,hi=0;
        int atlo=M,athi=M;
        for(int k=M;k<=edges;++k){
            i64 diff=companion[g][k]-original[g][k]*100000;
            if (diff<lo) lo=diff,atlo=k;
            if (diff>hi) hi=diff,athi=k;
            if (k>M) {
                i64 h=original[g][k]-original[g][k-1];
                assert((g?h:-h)>=-22 && std::abs(h)<=110000000);
            }
        }
        i64 err=std::max(-lo,hi)+36;
        assert(err<100000*(g?11:4));
        std::cerr<<(g?"f":"F")<<" nodes "<<edges-M+1<<" min "<<lo<<" at "<<atlo
                 <<" max "<<hi<<" at "<<athi<<" absolute error numerator at 10^18 "<<err<<"\n";
    }
    assert(original[0][edges]==original[1][edges]);
    std::cerr<<"endpoint "<<original[1][edges]<<" at 10^13\n";
    return std::move(original[1]);
}

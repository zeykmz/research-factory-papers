#pragma once
#include <algorithm>
#include <utility>
#include <vector>

// All quantities in a common integer unit, with Q and J multiples of 3, e.g. 1/(24*N).
// The caller tests J > max(H,D) throughout the ordered interior.
// For an exact point set the three lower and upper endpoints equal.
namespace reflected {
using interval=std::pair<int,int>;
using intervals=std::vector<interval>;
struct box{
    int t,u,v,T,U,V;  // lower endpoints, then upper endpoints
};
struct level{
    int L,U,S,w;
    level(int Q,int J,int eps):
        L(2*J-Q+eps), U(2*(Q-J)/3-eps), S(J-L), w(U-L) {}
};
inline intervals forward(const box &h,level k,int P){
    intervals a;
    if(k.w<0||k.S<2*h.U)return a;
    if(h.v>k.w)P=std::min(P,k.w/(h.v-k.w));
    int lo[]={0,h.u,h.t,h.u+h.t},hi[]={0,h.U,h.T,h.U+h.T};
    for(int b=0;b<4;++b){
        int right=std::min(lo[b]+k.w,k.S);
        for(int j=3-b;;j=(j-1)&(3-b)){
            int y=lo[j]+h.v,Y=hi[j]+h.V,Z=hi[3-b-j];
            for(int p=0;p<=P&&Y+p*h.V<=k.U;++p)
                if(y>=k.L-p*k.w)right=std::max(right,k.S-Z);
            if(!j)break;
        }
        a.emplace_back(hi[b],right);
        int z=(b==0&&hi[3]>k.U)?h.U:0;
        for(int n=1;n<=P+1;++n){
            if(hi[b]+n*h.V>k.S)break; // irrelevant outside [0,S]
            a.emplace_back(hi[b]+n*h.V,std::min(lo[b]+h.v+n*k.w,k.S-z));
        }
    }
    return a;
}
inline bool covers(intervals a,int S,int Q){
    if(a.empty())return false;
    std::sort(a.begin(),a.end());
    int m=(int)a.size();
    a.emplace_back(Q,0);
    for(int i=0;i<m;++i){
        if(i)a[i].second=std::max(a[i].second,a[i-1].second);
        if(a[i].second>=a[i+1].first)continue;
        for(int j=i;j>=0;--j)
            if(a[j].second<a[j+1].first && a[i].second+a[j].second<S
               && a[i+1].first+a[j+1].first>S)return false;
    }
    return true;
}
} // namespace reflected

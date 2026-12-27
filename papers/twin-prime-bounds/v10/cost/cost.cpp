// Independent integer reconstruction of the third correction on v<.120.
#include "ordinates.hpp"
#include <omp.h>
#ifdef NDEBUG
#error "Enable assertions"
#endif
std::vector<i64> table;
constexpr int H=5;  // scale is 8*n
constexpr i64 unit=1000000000000000000LL;
struct Audit {
    wide bins[50][50]={};
    i64 roots=0,leaves=0,refined=0,saturation=0,partial=0,ties=0;
    i64 subset[4]={};
    void merge(Audit const& x) {
        for(int i=0;i<50;++i)for(int j=0;j<=i;++j)bins[i][j]+=x.bins[i][j];
        roots+=x.roots;leaves+=x.leaves;refined+=x.refined;
        saturation+=x.saturation;partial+=x.partial;ties+=x.ties;
        for(int k=0;k<4;++k)subset[k]+=x.subset[k];
    }
};
template<class Int>
inline i64 upper(Int numerator,i64 denominator) {
    if(numerator<=2*denominator)return 0;
    if(numerator>=12*denominator)return table.back()+11;
    Int u=numerator*M;
    const i64 r=u/denominator;
    const Int rem=u-r*Int(denominator);
    const Int signed_chord=rem*(table[r+1]-table[r]);
    return table[r]+201+(signed_chord+(denominator-1))/denominator;
}
inline i64 lower(i64 p,i64 d) {
    if (p<=2*d)return -(Q*(2*d-p)+d-1)/d;
    if (p>=12*d)return table.back()-11;
    i64 u=p*M, idx=u/d;
    return table[idx]-12+(u-idx*d)*(table[idx+1]-table[idx])/d;
}
// A candidate is the smaller of two affine forms. Entries at a corner are
// in eighths of one mesh unit. Sorted candidates A,B,C,D,E,F use respectively
// x, x+y, x+y+z, the flexible test, x+z and y+z.
struct Candidate {
    int p,q,dp,dq;
    int level(int a) const {return std::min(p+a*dp,q+a*dq);}
    int least(int width) const {return std::min(p,q+width*dq);}
    int ceiling(int width) const {return std::min(p+width*dp,q);}
};
inline Candidate sum_candidate(int s,int n) {
    const int r=4*s-n;
    return {5*n+r,5*n-3*r,4,-12};
}
inline int allowed(int i,int j,int k,int n){
    // (s+2u) < T(s) is equivalent to s+4u<1 and 5s+4u<2.
    auto test=[&](int s,int u){return std::max(s+4*u,5*s+4*u-n)<n;};
    return test(k+i,j)+2*test(k+j,i);
}
inline i64 jensen(int i,int j,int k,int n) {
    i64 a=2*i+1,b=2*j+1,ab=a*b,r=i*(i+1LL),s=j*(j+1LL);
    // Retain the same unreduced denominator as the original chord formula.
    i64 denominator=ab*(16LL*k*(k+1));
    wide top=(wide(ab)*5*n-16*(r*b+s*a))*(2*k+1)-denominator;
    assert(top>=2*wide(denominator));
    return upper(top,denominator);
}
inline i64 corner_sum(int m,int i,int j,int k,int n,int mask,Audit& log){
    Candidate c[6]={sum_candidate(i,n),sum_candidate(i+j,n),sum_candidate(i+j+k,n),
                    {5*n-3*k,8*n-16*j,0,0},sum_candidate(i+k,n),sum_candidate(j+k,n)};
    const int widths[6]={1,2,3,1,2,2};
    int floor_level=std::min(c[3].p-3,c[3].q-16);
    int chosen=15|(mask<<4);
    for(int h:{0,1,2,4,5})if(chosen&(1<<h))
        floor_level=std::max(floor_level,c[h].least(widths[h]));
    if(floor_level>=m+24+96*(k+1)){
        ++log.saturation;
        return 8*(table.back()-11);
    }
    i64 best=0;
    // For a sum candidate, just the count of selected increments matters.
    // Use a binary selector for the x,y,z coordinates at each corner.
    constexpr int select[6]={1,3,7,0,5,6};
    for(int h=0;h<6;++h){
        if(!(chosen&(1<<h)) || c[h].ceiling(widths[h])<floor_level)continue;
        i64 value=0;
        constexpr int pop[8]={0,1,1,2,1,2,2,3};
        for(int vertex=0;vertex<8;++vertex) {
            int depth=pop[vertex&select[h]];
            int level=h==3?std::min(c[3].p-(vertex>>2)*3,c[3].q-8*(vertex&2)):
                           c[h].level(depth);
            value+=lower(level-m-8*pop[vertex],8*(k+(vertex>>2)));
        }
        best=std::max(best,value);
    }
    return best;
}
inline int best_at_upper(int x,int y,int z,int n,int mask){
    int best=std::min(5*n-3*z,8*n-16*y);
    for(int p:{x,x+y,x+y+z})best=std::max(best,sum_candidate(p,n).level(0));
    if(mask&1)best=std::max(best,sum_candidate(x+z,n).level(0));
    if(mask&2)best=std::max(best,sum_candidate(y+z,n).level(0));
    return best;
}
template<int depth> i64 box(int i,int j,int k,int n,Audit& log){
    const int m=8*(i+j+k);
    const int slack=H*n-m-16*k;
    if(slack<=0)return 0;
    const bool tied=i==j || j==k;
    const int mask=allowed(i+1,j+1,k+1,n);
    if constexpr(depth>0) {
        if(tied || slack<40 || mask!=allowed(i,j,k,n)) {
            ++log.refined;
            i64 result=0;
            for(int e=7;e>=0;--e) {
                int x=2*i+(e&1),y=2*j+((e>>1)&1),z=2*k+(e>>2);
                if(x>=y && y>=z)result+=box<depth-1>(x,y,z,2*n,log);
            }
            assert(0<=result && result<unit);
            return result;
        }
    }
    ++log.leaves;++log.subset[mask];
    log.partial+=slack<40;
    i64 gap;
    if(tied){
        ++log.ties;
        const int top=best_at_upper(i+1,j+1,k+1,n,mask);
        gap=8*(upper(i64(H*n-m),8*k)-std::max<i64>(0,lower(top-m-24,8*(k+1))));
    } else {
        const i64 ref=slack<40?upper(i64(H*n-m),8*k):jensen(i,j,k,n);
        gap=8*ref-corner_sum(m,i,j,k,n,mask,log);
    }
    assert(0<=gap && gap<9*Q);
    int symmetry=(1+(i==j))*(1+(j==k)+(i==k));
    wide denom=wide(7*8*4)*symmetry*k*(k+(j!=k))*i*(i+1)*j*(j+1);
    wide numer=wide(n)*(2*j+1)*(2*i+1)*gap*(unit/Q);
    wide award=numer?1+(numer-1)/denom:0;
    assert(0<=award && award<unit);
    return award;
}
int main(int argc,char**argv){
    table=certify();
    const int n=argc>1?std::atoi(argv[1]):8000;
    assert(n==1000 || n==8000);
    Audit total{};
    #pragma omp parallel num_threads(3)
    {
        Audit part{};
        // For fixed v and u, solve the three strict upper inequalities for t.
        #pragma omp for schedule(dynamic,1)
        for(int k=3*n/25-1;k>=n/1000;--k){
            for(int j=k;5*j<n && 2*j+3*k<5*n/8;++j){
                int last=std::min({n/4,n-4*j,5*n/8-3*k-j});
                part.roots+=last-j;
                for(int i=last-1;i>=j;--i){
                    auto value=box<2>(i,j,k,n,part);
                    part.bins[i/(n/200)][j/(n/200)]+=value;
                }
            }
        }
        #pragma omp critical
        total.merge(part);
    }
    wide sum=0;
    for(int i=0;i<50;++i)for(int j=0;j<=i;++j)if(wide z=total.bins[i][j]){
        assert(0<z && z<unit);
        std::cout<<i<<" "<<j<<" "<<i64(z)<<"\n";
        sum+=z;
    }
    assert(sum<unit);
    std::cerr<<"roots "<<total.roots<<" refined "<<total.refined<<" leaves "<<total.leaves
             <<" tied "<<total.ties<<" cut "<<total.partial<<" saturated "<<total.saturation<<"\n";
    std::cerr<<"masks";
    for(i64 v:total.subset)std::cerr<<" "<<v;
    std::cerr<<"\ntotal "<<i64(sum)<<"\n";
}

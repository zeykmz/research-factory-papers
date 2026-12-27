// All level calculations in units 1/(72*N). Output excludes the pair weight.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
using namespace std;
using I=int64_t;
using W=__int128_t;
constexpr I Q=1000000000000000000LL;

#include "probe.hpp"
struct Grid{
    int n,step;
    int T(int x) const {return min(36*(n+x),72*n-108*x);}
    int H0(int i,int j,int k) const{
        int h=max({T(i),T(i+j),T(i+j+k),min(45*n-27*k,72*(n-2*j))});
        if(T(i+k)>72*(i+k+2*j)) h=max(h,T(i+k));
        if(T(j+k)>72*(j+k+2*i)) h=max(h,T(j+k));
        return h;
    }
    int low(int z) const{return min(T(z),T(z+2));}
    int high(int z) const{return min(36*(n+z+2),72*n-108*z);}
    int ceildiv(int x,int b) const{return (x+b-1)/b;}
    // A positive return value is an upper bound on the chosen parent.
    int parent(int i,int j,int k) const{
        int d=72*(i+j+3*k), dp=d+360;
        if(H0(i,j,k)>d || dp>=45*n) return 0;
        int p=max(min(low(i+k),72*(n-2*j-2)),min(low(j+k),72*(n-2*i-2)));
        int r=max(min(high(i+k),72*(n-2*j)),min(high(j+k),72*(n-2*i)));
        if(20*j>=3*n){
            int cap1=min(72*(n-2*j-2),45*n-27*(i+1-j));
            int cap2=min(72*(n-i-j-2),72*(7*n+6*j)/13);
            p=max(p,min(low(j+k),max(cap1,cap2)));
            cap1=min(72*(n-2*j),45*n-27*(i-j-1));
            cap2=min(72*(n-i-j),ceildiv(72*(7*n+6*(j+1)),13));
            r=max(r,min(high(j+k),max(cap1,cap2)));
        }else if(100*i>=18*n && 100*k<11*n){
            if(40*k<3*n) return 0;
            int y=max({dp,ceildiv(72*(17*n+6*(k+1)),29),
                       ceildiv(72*(7*n+6*(j+1)),13),72*(n-2*(j+k)),
                       72*(n-2*i),72*n-108*(i+k)});
            r=max(r,y);
            int c=max({36*(n+i),72*(n-2*i),45*n-27*k,72*n-108*(i+k)});
            if(dp>=max({36*(n+i+1),72*(n-2*i-2),45*n-27*(k+1),72*n-108*(i+k+2)})){
                int f=min({72*(n-i-2*k-3),72*(7*n+3*(i+j))/13,45*n-27*(j+1-k),
                           72*(11*n-6*(i+1)+6*j)/17,72*(8*n+3*i)/14,45*n});
                if(d>=c && f>y) p=max(p,f);
                int b=min({72*(n-i-2*k),ceildiv(72*(7*n+3*(i+j+2)),13),45*n-27*(j-k-1),
                           ceildiv(72*(11*n-6*i+6*(j+1)),17),ceildiv(72*(8*n+3*(i+1)),14),45*n});
                r=max(r,b);
            }
        }
        return p>dp && r<45*n?r:0;
    }
    I cell(int i,int j,int k,int r) const{
        const int sig=i+j+k;
        const int x=72*(n-2*j-2),y=72*(n-2*i-2);
        const int a=min(x,72*(n-j-2*k-3)),b=min(y,72*(n-i-2*k-3));
        const int c=min(x,72*n-108*(i+k+2)),e=min(y,72*n-108*(j+k+2));
        const I den=I(i+1)*(j+1)*(k+1);
        I sum=0;
        for(int l=ceildiv(r-72*sig,360);l<k;l+=step){
            int h=min(k,l+step);
            int w=8*(5*n+sig+l);
            int level=max({
                min({a,72*n-108*(i+1+h),max(36*(n+i+l),w)}),
                min({b,72*n-108*(j+1+h),max(36*(n+j+l),w)}),
                min({y,72*(n-i-2*j-3),72*n-108*(k+1+h),max(36*(n+k+l),w)}),
                min({c,w,72*(n-j-1-2*h)}),
                min({e,w,72*(n-i-1-2*h)}),
                min({a,w,72*(n-j-k-2-2*h)})
            });
            level=Probe(n,i,j,k,l,h).best(max(r,level)); if(level<=r)continue;
            const I z=72*l;
            const I start=r-72*(sig+l), end=min<I>(level-72*(sig+l),4*z);
            if(end<=start)continue;
            assert(start>0);
            auto piece=[&](I a,I b)->I{
                return W(Q)*144*n*(b-a)*(h-l)/(W(den)*h*a*b);
            };
            if(start<3*z) sum+=piece(start,min(end,3*z));
            if(end>3*z){
                I left=max(start,3*z),m=left+end;
                sum+=W(piece(left,end))*(8*z-m)*(m-2*z)/(4*z*(m-4*z));
            }
        }
        return sum;
    }
    void run() const{
        I count[10][19]={},amount[10][19]={};
        #pragma omp parallel for collapse(2) schedule(dynamic)
        for(int t=34;t<44;t++)for(int u=20;u<39;u++){
            I cells=0,total=0;
            for(int i=t*(n/200);i<(t+1)*(n/200);i++)
            for(int j=u*(n/200);j<min(i,(u+1)*(n/200));j++){
                if(i+4*j+5>98*n/100)break;
                int k0=max(6*n/100,ceildiv(n-i-2*j,6));
                k0=max(k0,min(ceildiv(45*n-72*(i+j),243),ceildiv(n-i-3*j,3)));
                for(int k=k0;k<min(j,12*n/100) && 72*(i+j+3*k+5)<45*n;k++){
                    int r=parent(i,j,k);
                    if(!r)continue;
                    I value=cell(i,j,k,r);
                    if(value){total+=value;cells++;}
                }
            }
            count[t-34][u-20]=cells;amount[t-34][u-20]=total;
        }
        for(int t=34;t<44;t++)for(int u=20;u<39;u++)if(count[t-34][u-20])
            cout<<n<<" "<<step<<" "<<t<<" "<<u<<" "<<count[t-34][u-20]<<" "<<amount[t-34][u-20]<<"\n";
    }
};
int main(int argc,char** argv){
    if(argc!=3)return 1;
    Grid g{atoi(argv[1]),atoi(argv[2])};
    if(g.n<1000||g.n>32000||g.n%1000||g.step<1||g.step>g.n/100)return 2;
    g.run();
}

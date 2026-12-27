// Independent interval walk on fourth-factor cells. No include from child.cpp.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
using std::min;
using std::max;
using I=int64_t;
using Wide=__int128;
constexpr I Q=1000000000000000000;
struct Check {
    int n,step;
    int T(int x) const {return min(36*(n+x),72*n-108*x);}
    bool inactive(int t,int u,int v) const {
        int d=72*(t+u+3*v);
        if(max({T(t),T(t+u),T(t+u+v),min(45*n-27*v,72*(n-2*u))})>d)return false;
        for(int b:{t,u}){
            int A=t+u+v-b;
            if(T(A)>max(d,72*(A+2*b)))return false;
        }
        return true;
    }
    // direction +1 for an upper bound and -1 for a lower bound.
    int trial(int t,int u,int v,int dir) const {
        const bool up=dir>0;
        const int m=up?1:0;
        auto rat=[&](int x,int d){return (x+(d-1)*m)/d;};
        auto peak=[&](int a){
            // Bound each affine piece on [a,a+2] separately.
            return min(36*(n+a+2*m),72*n-108*(a+2-2*m));
        };
        auto cap=[&](int x){return 72*(n-2*(x+1-m));};
        int v1=min(peak(t+v),cap(u)),v2=min(peak(u+v),cap(t));
        int b=max(v1,v2);
        if(20*u>=3*n){
            int h1=min(cap(u),45*n-27*(t-u-dir));
            int h2=min(72*(n-t-u-2+2*m),rat(72*(7*n+6*(u+m)),13));
            b=max({b,min(h1,peak(u+v)),min(h2,peak(u+v))});
        }else if(50*t>=9*n && 100*v<11*n){
            int y=max({72*(t+u+3*v+5),(72*(17*n+6*(v+1))+28)/29,
                       (72*(7*n+6*(u+1))+12)/13,72*(n-2*u-2*v),72*(n-2*t),72*n-108*(t+v)});
            if(up)b=max(y,b);
            int x=t+m,r=u+m,z=v+m;
            if(72*(x+r+3*z)>=max({T(x),72*(n-2*x),45*n-27*z,72*n-108*(x+z)})){
                int f=min({72*(n-t-2*v-3+3*m),rat(72*(7*n+3*(t+u+2*m)),13),
                           45*n-27*(u-v-dir),rat(72*(11*n+6*(u-t+dir)),17),
                           rat(72*(8*n+3*x),14),45*n});
                if(up||f>y)b=max(f,b);
            }
        }
        return b;
    }
    static I part(int n, I den,int a,int b,int w) {
        if(b<=a)return 0;
        return Wide(2)*Q*72*n*w*(b-a)/(Wide(a)*b*den);
    }
    I price(int t,int u,int v,int r) const {
        int x[]={t,u,v};
        int sig=t+u+v;
        int start=(r-72*sig+359)/360;
        if(start>=v)return 0;
        int end=(v-start-1)/step;
        int lo=1+end,hi=-1;
        int levels[3841];
        for(int mask:{1,5,6,9,10,12}){
            int sum=0,A=0,M=0,req=0;
            for(int pos=0;pos<3;pos++){
                if(mask&(1<<pos)){sum+=x[pos];A+=x[pos]+1;}
                else {M=max(M,req+2*(x[pos]+1));req+=x[pos]+1;}
            }
            // Determine exactly which q cells can beat r before pricing them.
            if(72*(n-M)<=r||72*n-108*A<=r)continue;
            int l0=r/8+1-5*n-sig;
            int h0=(n-req-r/72-1)/2;
            if(mask&8){
                l0=min(l0,r/36+1-n-sum);
                h0=(72*n-r-1)/108-A;
            }
            int begin=(max(0,l0-start)+step-1)/step;
            int last=h0>=v?end:(h0-start)/step-1;
            if(begin>last)continue;
            assert(last<=end&&end<=3840);
            if(hi<lo){
                lo=begin;hi=last;
                std::fill(levels+lo,levels+hi+1,0);
            }else{
                if(begin<lo){std::fill(levels+begin,levels+lo,0);lo=begin;}
                if(last>hi){std::fill(levels+hi+1,levels+last+1,0);hi=last;}
            }
            for(int j=begin;j<=last;++j){
                int a=start+j*step,h=min(a+step,v);
                int rise=8*(5*n+sig+a);
                int use=A,need=M;
                if(mask&8){rise=max(rise,36*(n+sum+a));use+=h;}
                else need=max(need,req+2*h);
                int c=min({72*n-108*use,72*(n-need),rise});
                assert(c>r);
                levels[j]=max(c,levels[j]);
            }
        }
        I value=0;
        for(int j=lo;j<=hi;++j){
            if(!levels[j])continue;
            int l=start+j*step,h=min(v,l+step),w=h-l;
            I den=I(t+1)*(u+1)*(v+1)*h;
            int z=72*l;
            int a=r-72*sig-z,b=min(4*z,levels[j]-72*sig-z);
            assert(a>0&&b>=a);
            value+=part(n,den,a,min(3*z,b),w);
            a=max(a,3*z);
            if(a<b){
                I q=part(n,den,a,b,w), m=a+b;
                // P(x)=(3-x)/2 + 1/(x-2), where x=m/(2z).
                value+=Wide(q)*((6*z-m)*(m-4*z)+8LL*z*z)/(4LL*z*(m-4*z));
            }
        }
        return value;
    }
    void go() const {
        I total[10][19]={}, count[10][19]={};
        #pragma omp parallel for collapse(2) schedule(dynamic)
        for(int it=34;it<44;it++)for(int iu=20;iu<39;iu++){
            I val=0, cnt=0;
            for(int u=iu*n/200;u<(iu+1)*n/200;u++)
            for(int t=max(u+1,it*n/200);t<(it+1)*n/200;t++){
                if(t+4*u+5>98*n/100)break;
                int left=6*n/100,right=min({u,12*n/100,(5*n/8-t-u-3)/3});
                if(50*t>=9*n && 20*u<3*n)left=max(left,3*n/40);
                while(left<right){
                    int k=(left+right)/2;
                    if(inactive(t,u,k))right=k;
                    else left=k+1;
                }
                for(int v=left;v<min(u,12*n/100)&&t+u+3*v+5<5*n/8;v++){
                    assert(inactive(t,u,v));
                    if(trial(t,u,v,-1)<=72*(t+u+3*v+5))continue;
                    int r=trial(t,u,v,+1);
                    if(r>=45*n)continue;
                    I p=price(t,u,v,r);
                    if(p>0){val+=p;cnt++;}
                }
            }
            total[it-34][iu-20]=val;count[it-34][iu-20]=cnt;
        }
        for(int it=0;it<10;it++)for(int iu=0;iu<19;iu++)
            if(count[it][iu])std::cout<<n<<" "<<step<<" "<<it+34<<" "<<iu+20<<" "<<count[it][iu]<<" "<<total[it][iu]<<"\n";
    }
};
int main(int argc,char**argv){
    if(argc!=3)return 1;
    Check test{std::atoi(argv[1]),std::atoi(argv[2])};
    if(test.n<1000||test.n>32000||test.n%1000||test.step<1||test.step>test.n/100)return 2;
    test.go();
}

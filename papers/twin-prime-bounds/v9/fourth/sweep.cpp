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
    // Discrete independent capacities covering [0,S/2]. Use ordered masks
    // for the first group and, for each such mask, maximize the second load.
    struct Test {
        int n,s,top,used;
        struct Entry {int first,c,length,second[16];};
        Entry line[16];
        Test(int n,int i,int j,int k,int l,int h):n(n),s(216*(i+j+k+l)),top(216*h),used(0){
            int load[4]={216*h,216*(k+1),216*(j+1),216*(i+1)};
            int all=load[0]+load[1]+load[2]+load[3];
            for(int x=0;x<16;x++){
                int left=0;
                for(int a=0;a<4;a++)if(x&(1<<a))left+=load[a];
                if(left>43*n)continue;
                Entry& r=line[used];
                r.first=left;r.c=all-left;r.length=0;
                const int a=load[0]*(1-(x&1)),b=x&2?0:load[1],c=x&4?0:load[2],d=x&8?0:load[3];
                int values[8]={0,a,b,a+b,c,a+c,b+c,a+b+c};
                for(int shift=0;shift<2;shift++)
                for(int q=0;q<8;q++){
                    int bits=(shift<<3)|q;
                    if(bits&x)continue;
                    int y=values[q]+shift*d;
                    if(y<=60*n&&all-y<=86*n)r.second[r.length++]=y;
                }
                if(r.length)used++;
            }
        }
        bool feasible(int b)const{
            int S=216*n-3*b-1,U=144*n-2*b-1;
            int w=U-6*b+216*n-1,d=3*b-s;
            if(w<=0)return false;
            int p=min(top,b-s/3),extra=p>w?2:0;
            if(extra&&d>5*w)return false;
            int through=0;
            while(2*through<S){
                int before=through;
                for(int e=0;e<used;e++){
                    const Entry& x=line[e];
                    if(x.first>through)continue;
                    int place=0;
                    if(extra){
                        if(x.first+p<=through)place++;
                        if(x.first+2*p<=through)place++;
                    }
                    int best=-1;
                    for(int j=0;j<x.length;j++){
                        int y=x.second[j];
                        if(y>U)continue;
                        if(extra>place&&y+p<=U){
                            y+=p;
                            if(!place&&y+p<=U)y+=p;
                        }
                        best=max(best,y);
                    }
                    if(best<0)continue;
                    through=max(through,S-x.c+best-(extra-place)*p);
                    if(2*through>=S)return true;
                }
                if(before==through)return false;
            }
            return true;
        }
        int maximal(int b)const{
            if(b>=45*n-1||!feasible(b+1))return b;
            int hi=45*n;
            while(hi>b+1){
                int test=(hi+b+1)/2;
                if(feasible(test)) b=test;
                else hi=test;
            }
            return b;
        }
    };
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
        for(int j=0;j<=end;++j){
            int l=start+j*step,h=min(v,l+step),w=h-l;
            int ref=(lo<=j&&j<=hi)?max(r,levels[j]):r;
            levels[j]=Test(n,t,u,v,l,h).maximal(ref);
            if(levels[j]<=r)continue;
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

// Integer lower sums for the ordinary active branch. Single thread.
// g++ -std=c++17 -O3 point.cpp -o point
// ./point 4 2000 < weights.txt
#ifdef NDEBUG
#error Assertions are part of the certificate.
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using namespace std;
using I=int64_t;
using W=__int128;
constexpr I Q=1000000000000LL,M=200000,L=12*M;
I upper[L+1],lower[L+1];
int weights[1000];
void setup(){
    int scale,start=0,height,stop,next;
    assert(scanf("%d",&scale)==1 && scale==100000);
    height=scale;
    while(scanf("%d%d",&stop,&next)==2){
        assert(start<stop && stop<=1000 && next<=height && next>=0);
        while(start<stop)weights[start++]=height;
        height=next;
    }
    assert(start==1000 && weights[119]==scale && weights[120]==90836);
    for(int k=0;k<250;k++)assert(weights[k]==weights[k-k%5]);
    W a=4*Q*M,b=0;
    for(I i=M;i<=L;i++){
        if(i>3*M)a+=lower[i-M]+lower[i-M-1];
        if(i>2*M)b+=upper[i-M]+upper[i-M-1];
        upper[i]=a/(2*i);
        lower[i]=b/(2*i);
    }
}
struct Selection{
    int sum=0, size=0, low=0, high=0;
};
template<int D> struct Cells{
    static constexpr int K=D-1;
    int n,cut,k[D],weight;
    I count=0,total=0;
    int T(int x)const{return min(4*(n+x),8*n-12*x);}
    int ceiling(int x,int size)const{return min({5*n,4*(n+x+size),8*n-12*x});}
    template<int J> Selection subset(int mask)const{
        Selection v;
        int omitted=0,num=0;
        for(int i=0;i<J;i++){
            if(mask&(1<<i)){v.sum+=k[i];v.size++;}
            else{
                v.low=max(v.low,omitted+2*k[i]);
                v.high=max(v.high,omitted+num+2*k[i]+2);
                omitted+=k[i];num++;
            }
        }
        return v;
    }
    template<int J> void extend(int s,int H,int run,W den){
        if(H>=5*n)return;
        if constexpr(J==K){
            int lo=max(cut,(H-8*s)/104),hi=k[K-1];
            if constexpr(D%2)hi=min(hi,(5*n-8*(s+K)-1)/24-1);
            if(hi<lo)return;
            int best[600],first=hi+1,last=lo-1;
            assert(hi<600);
            for(int mask=1;mask<(1<<K);mask++){
                if constexpr(D==4)if(mask==4||mask==7)continue;
                Selection v=subset<K>(mask);
                int x=v.sum,c=v.size+1;
                int a=max(lo,H/4-n-x+1);
                int b=min({hi+x+c,(8*n-1-H)/12,n-2*v.high-1,
                           (2*n-2*v.high-1)/5})-x-c;
                if(a>b)continue;
                if(first>last){first=a;last=b;fill(best+a,best+b+1,0);}
                if(a<first){fill(best+a,best+first,0);first=a;}
                if(last<b){fill(best+last+1,best+b+1,0);last=b;}
                for(int z=a;z<=b;z++){
                    int m=min(4*(n+x+z),8*n-12*(x+z+c));
                    best[z]=max(best[z],m);
                }
            }
            for(int z=first;z<=last;z++){
                int baseline=H;
                if constexpr(D%2)baseline=max(H,8*(s+K+3*(z+1)));
                if(best[z]<=baseline)continue;
                I u=((H-8*s)*M+8*z-1)/(8*z)-M;
                if constexpr(D%2)u=max(u,2*M);
                if(u>=L)continue;
                assert(u>=M);
                I v=min(L,u+(best[z]-baseline)*M/(8*(z+1)));
                I gain=(D%2?lower[v]-lower[u]:upper[u]-upper[v])-50;
                if(gain<=0)continue;
                W d=den*(z+1)*(z+1)*(z==k[K-1]?run+1:1);
                W a=W(10)*n*weight*gain/d;
                assert(a>=0 && a<=1000000000000000000LL);
                I amount=a;
                assert(amount>=0 && total<=1000000000000000000LL-amount);
                total+=amount; count++;
            }
        }else{
            static_assert(J==3 && D==5);
            int end=k[J-1];
            for(int z=cut;z<=end;z++){
                k[J]=z;
                int upperParent=H;
                for(int mask=1;mask<(1<<J);mask++){
                    if(mask==4||mask==7)continue;
                    Selection v=subset<J>(mask);
                    int x=v.sum+z,c=v.size+1;
                    if(T(x)>8*(x+v.low))upperParent=max(upperParent,ceiling(x,c));
                }
                int mult=z==k[J-1]?run+1:1;
                extend<J+1>(s+z,upperParent,mult,den*(z+1)*mult);
            }
        }
    }
    void run(int N){
        n=N;cut=n/50;
        assert(n%200==0 && 200<=n && n<=3200);
        for(int t=cut;t<n/4;t++)for(int u=cut;u<=t;u++){
            weight=weights[1000*t/n]+weights[1000*u/n]-100000;
            if(weight<=0)break;
            assert(t+1+4*(u+1)<=n);
            for(int v=cut;v<=u && v<3*n/25;v++){
                int s=t+u+v;
                int threshold=8*(s+2*v+5);
                if(threshold>=5*n)break;
                int a=t+1,b=u+1,c=v+1;
                int active=max({T(a),T(a+b),T(a+b+c),min(5*n-3*c,8*n-16*b)});
                if(T(a+c)>8*(a+c+2*b))active=max(active,T(a+c));
                if(T(b+c)>8*(b+c+2*a))active=max(active,T(b+c));
                if(active<=threshold)continue;
                int H=max({ceiling(t,1),ceiling(t+u,2),ceiling(s,3),
                           min(5*n-3*v,8*n-16*u)});
                if(T(t+v)>8*(t+v+2*u))H=max(H,ceiling(t+v,2));
                if(T(u+v)>8*(u+v+2*t))H=max(H,ceiling(u+v,2));
                k[0]=t;k[1]=u;k[2]=v;
                int run=u==v?2+(u==t):1;
                extend<3>(s,H,run,I(a)*b*c*(1+(t==u))*run);
            }
        }
        printf("%d %d %lld %lld\n",D,N,(long long)count,(long long)total);
    }
};
int main(int argc,char** argv){
    assert(argc==3);
    setup();
    int d=atoi(argv[1]),n=atoi(argv[2]);
    if(d==4)Cells<4>().run(n);
    else if(d==5)Cells<5>().run(n);
    else return 1;
}

// A direct lower sum with a single extra factor in the compact argument.
// Every eligible subset can be used only after the fourth exponent is known.
#ifdef NDEBUG
#error Need active assertions
#endif
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <cassert>
#include <iostream>
using namespace std;
using I=int64_t;
using Z=__int128;
constexpr int M=200000;
constexpr I Q=1000000000000LL;
I F[12*M+1],f[12*M+1];
int W[1000];
void setup(const char* path){
    ifstream in(path);
    int n,a,b,c=0;
    assert(in>>n&&n==100000);
    while(in>>a>>b){
        assert(a>c&&a<=1000&&0<=b&&b<=n);
        while(c<a)W[c++]=n;
        n=b;
    }
    assert(c==1000&&n==0);
    Z A=4*Z(Q)*M,B=0;
    for(int i=M;i<=12*M;i++){
        if(i>3*M)A+=f[i-M]+f[i-1-M];
        if(i>2*M)B+=F[i-M]+F[i-1-M];
        F[i]=A/(2*i);
        f[i]=B/(2*i);
    }
}
I upd(I v,int a,int b){return (v*a+b-1)/b;}
struct Bins{
    I c=0,d=0;
};
Bins sums[50][50];
int main(int argc,char**argv){
    assert(argc==3);setup(argv[1]);
    int N=atoi(argv[2]);
    assert(N%200==0&&N>=200&&N<=8000);
    int low=max(1,N/200);
    auto arm=[=](int a,int b){return min(4*(N+a),8*N-12*b);};
    auto parent=[=](int a,int n){return min(5*N,arm(a+n,a));};
    auto cond=[=](int a,int m){return arm(a,a)>8*(a+m);};
    auto fast=[=](int a,int n,int m){return min(arm(a,a+n),8*N-8*m);};
    auto diff=[=](int P,int V,int s,int z,bool even)->I{
        if(V<=P)return 0;
        // Parent argument at its largest. Raise by at least the smaller increment.
        int start=max<I>((even?1:2)*M,upd(P-8*(s+z),M,8*z));
        if(start>=12*M)return 0;
        int end=min<I>(12*M,I(start)+(I(V)-max(P,(even?0:8*(s+3*z+5))))*M/(8*(z+1)));
        if(end<=start)return 0;
        return max<I>(0,(even?F[start]-F[end]:f[end]-f[start])-50);
    };
    auto meet=[=](int a,int b){return max(2*a,a+2*b);};
    auto candidates=[=](int t,int u,int v)->array<int,3>{
        int P=max({parent(t,1),parent(t+u,2),parent(t+u+v,3),min(5*N-3*v,8*N-16*u)});
        int A=max({arm(t+1,t+1),arm(t+u+2,t+u+2),arm(t+u+v+3,t+u+v+3),min(5*N-3*(v+1),8*N-16*(u+1))});
        for(auto [x,m]:{pair<int,int>{t+v,2*u},pair<int,int>{u+v,2*t}}){
            if(cond(x,m))P=max(P,min(parent(x,2),8*N-8*m));
            if(cond(x+2,m+2))A=max(A,arm(x+2,x+2));
        }
        int V=max({fast(t+v,2,2*u+2),fast(u+v,2,2*t+2),fast(v,1,meet(t+1,u+1)),fast(u,1,2*t+2)});
        return {P,A,V};
    };

    constexpr I precision=I(1)<<30;
    #pragma omp parallel for schedule(dynamic,1)
    for(int i=1;i<50;i++)for(int j=1;j<=i;j++){
        int g=W[5*i]+W[5*j]-100000;
        if(g<=0)continue;
        Z active=0,inactive=0;
        for(int t=i*N/200;t<(i+1)*N/200;t++)
        for(int u=j*N/200;u<=min(t,(j+1)*N/200-1);u++)
        for(int v=low;v<=min(u,3*N/25-1);v++){
            auto [P,A,V]=candidates(t,u,v);
            int s=t+u+v,hh=8*(s+2*v);
            // On an inactive third cell we may try a direct increase.
            Z base=Z(precision)*10*g*N*4;
            I den=I(2*t+1)*(2*u+1)*(t==u?2:1);
            if(hh>=P&&u!=v){
                I q=diff(P,V,t+u,v,false);
                inactive+=base*q/(Z(den)*v*(v+1));assert(inactive<Z(1)<<121);
            }
            if(A<=hh+40)continue;
            base*=2;
            den*=I(2*v+1)*(u==v?(u==t?3:2):1);
            // Select z and any subset of t,u,v; the complement has up to 3 entries.
            if(P>=5*N)continue;
            int start=max(low,(P-8*s)/(8*13)+1);
            for(int z=start;z<v;z++){
                int K=max({V, fast(z,1,max(meet(t+1,u+1),t+u+2*v+4)),
                    fast(t+z,2,meet(u+1,v+1)),fast(u+z,2,meet(t+1,v+1)),
                    fast(v+z,2,meet(t+1,u+1)),fast(t+u+z,3,2*v+2),
                    fast(t+v+z,3,2*u+2),fast(u+v+z,3,2*t+2),fast(s+z,4,0)});
                I q=diff(P,K,s,z,true);
                if(q>0){active+=base*q/(Z(den)*z*(z+1));assert(active<Z(1)<<121);}
            }
        }
        assert(active>=0&&inactive>=0&&active/precision<INT64_MAX&&inactive/precision<INT64_MAX);
        sums[i][j]={I(active/precision),I(inactive/precision)};
    }
    I four=0,three=0;
    for(int i=1;i<50;i++)for(int j=1;j<=i;j++){
        Bins b=sums[i][j];
        if(b.c>0||b.d>0)cout<<i<<" "<<j<<" "<<b.c<<" "<<b.d<<"\n";
        assert(INT64_MAX-four>=b.c&&INT64_MAX-three>=b.d);
        four+=b.c;three+=b.d;
    }
    assert(INT64_MAX-four>=three);
    cerr<<N<<" "<<four<<" "<<three<<" "<<four+three<<endl;
}

// Independent single-thread enumeration. Newest, penultimate, third, then middle.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <cstdint>
using namespace std;
using I=int64_t;
using Z=__int128;
constexpr int M=200000,U=M*12;
constexpr I Q=1000000000000LL;
constexpr Z R=Z(1)<<68;
I F[U+1],f[U+1];
int w[1000];
void prepare(){
    int d,k,x,u=0;
    cin>>d; assert(d==100000);
    fill_n(w,1000,d);
    while(cin>>k>>x){
        assert(u<k&&k<=1000&&x>=0&&x<=w[k-1]);
        fill(w+k,w+1000,x);u=k;
    }
    assert(u==1000&&cin.eof()&&w[180]==66720&&w[200]==50000);
    Z A=4*Z(Q)*M,B=2*Q;
    for(int i=M;i<=U;i++){
        I x=i>3*M?f[i-M]:0,y=i>2*M?F[i-M]:0;
        F[i]=(A+x)/(2*i);
        if(i>2*M)f[i]=(B+y)/(2*i);
        A+=2*x;B+=2*y;
    }
    assert(F[M]==2*Q&&f[2*M]==0);
}
inline Z add_factor(Z a,int y){
    Z z=2*a;
    return z<=INT64_MAX?I(z)/(2*y-1):z/(2*y-1);
}
template<int D> struct Search{
    int N,i,j,r,v,k,L,P,gap,V,lo,hi,cap,den;
    Z mass,total;
    I gains[5002],cells=0,positive=0;
    I price(int z){
        int g=D%2?min(gap,V-8*(z+3*(r+1))):gap;
        assert(g>0);
        I h=I(P-8*(z-(D-1)+r))*M;
        I a=max<I>(D%2?2*M:M,h>0?(h+8*r-1)/(8*r):0);
        if constexpr(D%2==0)assert(h>=I(8*r)*M);
        if(a>=U)return 0;
        I e=min<I>(U,a+I(g)*M/(8*(r+1)));
        return max<I>(0,(D%2?f[e]-f[a]:F[a]-F[e])-50)*10*N;
    }
    void finish(int last,int len,int mult,int z,Z a){
        z+=v+1;
        if(z<lo||z>hi)return;
        ++cells;
        I q=gains[z];if(!q)return;
        ++positive;
        if(last==v+1)mult*=len+1;
        total+=(add_factor(a,v+1)/mult)*q/den;
    }
    template<int b>
    void middle(int last,int len,int mult,int z,Z a){
        constexpr int m=D-1-b;
        if constexpr(m==0)finish(last,len,mult,z,a);
        else{
            int left=max(v+1,(lo-z-v-1+m-1)/m);
            int right=min({last,hi-z-m*(v+1),(cap-z)/2});
            if constexpr(b%2)right=min(right,((L-1)/8-z)/3);
            for(int y=right;y>=left;y--){
                int rep=y==last?len+1:1;
                middle<b+1>(y,rep,mult*rep,z+y,add_factor(a,y));
            }
        }
    }
    void third(){
        int c=i+j+2;
        L=max(4*(N+i+1),min(8*N-16*(j+1),5*N-3*(k+1)));
        if(8*(c+3*(k+1))>=L||c+2*(k+1)>cap)return;
        int extra=(i+v+4*j<N&&5*(i+v)+4*j<2*N)?8*N-12*(i+v):0;
        int peak=min(8*N-16*j,5*N-3*k);
        P=max({4*(N+i),peak,extra});
        int right=max({4*(N+i+1),peak,extra-12});
        gap=min(4*(N+i+r)-P,8*N-12*(i+r+2)-right);
        if(gap<=0)return;
        hi=min(cap-v-1,D%2?(V-1)/8-3*(r+1):(L-1)/8-2*(v+1));
        lo=P/8+1-13*r+D-1;
        lo=max(lo,c+k+1+(D-4)*(v+1));
        hi=min(hi,c+v+1+(D-4)*(k+1));
        if(lo>hi)return;
        for(int z=lo;z<=hi;z++)gains[z]=price(z);
        if constexpr(D==4)finish(j+1,1,1,c,mass);
        else middle<4>(k+1,1,1,c+k+1,add_factor(mass,k+1));
    }
    void run(int n){
        N=n;
        for(i=N/5;i<N/4;i++)for(j=9*N/50;j<=i;j++){
            int G=w[1000*i/N]+w[1000*j/N]-100000;
            if(G<=0)continue;
            assert(G<=16720&&j<i&&i+1+4*(j+1)<=N);
            total=0;
            mass=add_factor(add_factor(R*G,i+1),j+1);
            for(r=max(2,(N+999)/1000);r<(D<=7?N/50:3*N/25);r++){
                V=min(4*(N+i+r+2),8*N-12*(i+r+2));
                if(V<=4*(N+i+1)||V<=8*(i+1+2*(j+1)+r+1))continue;
                den=r*(r+1);
                cap=(V-1)/8-r-1;
                int top=min(3*N/25-1,((5*N-1)/8-i-j-2)/3-1);
                int bottom=r+1;
                for(v=bottom;v<=top;v++){
                    if(i+j+2+(D-2)*(v+1)>cap)break;
                    for(k=v;k<=(D==4?v:top);k++)third();
                }
            }
            assert(total>=0&&total/R<=INT64_MAX);
            cout<<i<<" "<<j<<" "<<I(total/R)<<"\n";
        }
        cerr<<D<<" "<<N<<" "<<cells<<" "<<positive<<"\n";
    }
};
int main(int argc,char**argv){
    assert(argc==3);
    int d=atoi(argv[1]),n=atoi(argv[2]);
    constexpr int maxN[]={4000,2200,1600,1200,1000,1000,800,800};
    assert(d>=4&&d<=11&&n>=200&&n<=maxN[d-4]&&n%200==0);
    prepare();
    switch(d){
#define TRY(x) case x:Search<x>{}.run(n);break
        TRY(4);TRY(5);TRY(6);TRY(7);TRY(8);TRY(9);TRY(10);TRY(11);
#undef TRY
    }
}

// Recover a certified cost at the admissibility faces using the two arms separately.
#include <array>
#include <cassert>
#include <iostream>
#include <cstdint>
#include <algorithm>
#include <cstdlib>
using namespace std;
using I=int64_t;using W=__int128_t;
constexpr int M=200000, L=12*M;
constexpr I Q=10000000000000LL;
I plusF[L+1],minusF[L+1];
void tables(){
    W a=4*W(M)*Q,b=0;
    for(int i=M;i<=L;i++){
        if(i>3*M)a+=minusF[i-M-1]+minusF[i-M];
        if(i>2*M)b+=plusF[i-M]+plusF[i-M-1];
        plusF[i]=a/(2*i);minusF[i]=b/(2*i);
    }
}
int H(int x,int N){return min(4*(N+x),8*N-12*x);}
bool eligible(int s,int y,int N){return s+4*y<N&&5*s+4*y<2*N;}
int last(int a,int b,int N){
    return min(N-4*b-1,(2*N-4*b-1)/5)-a;
}
int vol(int a,int b,int N){
    int p=N-a-4*b, q=2*N-5*a-4*b;
    if(p<=0||q<=0)return 0;
    if(p>=6&&q>=14)return 600;
    assert(N%16==0);
    int w=16*b>=3*N?1:5,t=w==1?p:q;
    assert(t>0&&t<=2*w+4);
    auto c=[](int x){return x>0?x*x*x:0;};
    auto b2=[&](int t){return c(t)-2*c(t-w)+c(t-2*w);};
    int h=(b2(t)-b2(t-4))*(w==5?1:25);
    assert(h>=0&&h<=600);
    return h;
}
I savings(int i,int j,int k,int N){
    int s=i+j+k;
    if(i<=j||j<=k||i+4*j>=N||8*(s+2*k)>=5*N)return 0;
    bool A=eligible(i+k+2,j+1,N),B=eligible(j+k+2,i+1,N);
    int level=max({H(i,N),H(i+j,N),H(s,N),min(5*N-3*k,8*N-16*j),
       A?H(i+k,N):0,B?H(j+k,N):0});
    int h=level-8*s;
    if(h>=96*k)return 0;
    int up=max(2*M,int((I(h)*M+8*k-1)/(8*k)));
    I upper=h<=16*k?0:minusF[up]+2000;
    auto one=[&](int a,int b,bool prev){
        if(prev)return I(0);
        int v=vol(a,b,N);
        if(!v)return I(0);
        int lo=H(a+2,N)-8*(s+3);
        if(lo<=16*(k+1))return I(0);
        int ix=min(I(L),I(M)*lo/(8*k+8));
        return v*max(I(0),minusF[ix]-2000-upper);
    };
    I top=max(one(i+k,j,A),one(j+k,i,B));
    W bottom=W(7)*600*(i+1)*(j+1)*(k+1)*(k+1);
    return W(100000)*N*top/bottom;
}
int main(int argc,char **argv){
    int N=argc>1?atoi(argv[1]):32000;
    assert(N>=1000&&N%2000==0&&N<=32000);
    tables();
    I cnt[50][50]={},amt[50][50]={};
    #pragma omp parallel for schedule(dynamic)
    for(int i=N/1000;i<N/4;i++){
        for(int j=N/1000;j<i&&i+4*j<N;j++){
            int a[2]={last(i,j,N),last(j,i,N)};
            I v=0,c=0;
            for(int z=0;z<2;z++){
                int low=max(a[z]-5,N/1000),high=min({a[z],j-1,3*N/25-1});
                for(int k=low;k<=high;k++){
                    if(z&&k>=a[0]-5&&k<=a[0])continue;
                    auto u=savings(i,j,k,N);
                    v+=u;c+=u>0;
                }
            }
            if(c){
                #pragma omp atomic
                cnt[i*200/N][j*200/N]+=c;
                #pragma omp atomic
                amt[i*200/N][j*200/N]+=v;
            }
        }
    }
    for(int i=0;i<50;i++)for(int j=0;j<=i;j++)
        if(cnt[i][j])cout<<i<<" "<<j<<" "<<cnt[i][j]<<" "<<amt[i][j]<<"\n";
}

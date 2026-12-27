// A third-level gain on the old zero region. Grid N divisible by 1000.
#include <algorithm>
#include <cassert>
#include <iostream>
using namespace std;
using I=long long;
using W=__int128_t;
constexpr I Q=1000000000000000LL;
int N;
int T(int x){return min(4*(N+x),8*N-12*x);}
int H(int i,int j,int k){
    int h=max({T(i),T(i+j),T(i+j+k),min(5*N-3*k,8*N-16*j)});
    if(T(i+k)>8*(i+2*j+k))h=max(h,T(i+k));
    if(T(j+k)>8*(2*i+j+k))h=max(h,T(j+k));
    return h;
}
int weight(int x){
    if(x<N/8)return 7;
    if(200*x<31*N)return 6;
    if(200*x<36*N)return 5;
    return 4;
}
I minor(int D,I d){
    if(D<=0)return -((Q*W(-D)+d-1)/d);
    if(D>2*d)D=2*d;
    W b=D+2*d;
    return W(Q)*4*d*D*(3*b*b+W(D)*D)/(3*b*b*b*b);
}
I candidate(int i,int j,int k){
    I f=0;
    for(int a=i;a<=i+1;a++)for(int b=j;b<=j+1;b++)for(int c=k;c<=k+1;c++){
        int val=min(T(a+c),8*N-16*b);
        f+=minor(val-8*(a+b+3*c),8*c);
    }
    return f;
}
I totals[20][20][13];
int main(int argc,char**argv){
    assert(argc==2);
    N=stoi(argv[1]);assert(N>=1000&&N<=20000&&N%1000==0);
    I hit=0,ans=0;
    for(int i=170*N/1000;i<N/5;i++)for(int j=N/10;j<i;j++){
        if(i+4*j+5>98*N/100)continue;
        int g=7;
        for(int k=60*N/1000;k<min(j,110*N/1000);k++){
            int m=8*(i+j+3*k);
            if(m>=5*N)break;
            if(T(i)>m)continue;
            if(H(i,j,k)>m)continue;
            // A candidate cannot become active after its low corner failed.
            if(min(T(i+k),8*N-16*j)<=m&&min(T(j+k),8*N-16*i)<=m)continue;
            I best=max(candidate(i,j,k),candidate(j,i,k));
            if(best<=0)continue;
            I gain=W(1000)*N*g*best/(W(56)*(i+1)*(j+1)*k*(k+1));
            ans+=gain;
            totals[100*i/N][100*j/N][100*k/N]+=gain;
            hit++;
        }
    }
    cout<<3<<" "<<N<<" "<<ans<<endl;
    for(int i=0;i<20;i++)for(int j=0;j<=i;j++)for(int k=0;k<13;k++)if(totals[i][j][k])
        cout<<i<<" "<<j<<" "<<k<<" "<<totals[i][j][k]<<"\n";
}

// Positive third-level gains on the old active region, by 1/800 blocks.
#define TRADE_ONLY
#include "moments.cpp"
#include "cover.h"
int full(int i,int j,int k,int N){
    int h=max({T(i,N),T(i+j,N),T(i+j+k,N),min(5*N-3*k,8*N-16*j)});
    if(T(i+k,N)>8*(i+k+2*j))h=max(h,T(i+k,N));
    if(T(j+k,N)>8*(2*i+j+k))h=max(h,T(j+k,N));
    return h;
}
int main(int argc,char**argv){
    assert(argc==2);
    int N=atoi(argv[1]);assert(N==16000||N==1000||N==4000||N==8000);
    tables();
    static I totals[160][160][100]={};
    int R=N==1000?200:800; int b=N/R;
    #pragma omp parallel for schedule(dynamic)
    for(int ii=4*R/25;ii<R/5;ii++){
      for(int i=b*ii;i<b*(ii+1);i++)for(int j=R/10*b;j<=i;j++){
        if(i+4*j+5>98*R/100*b)continue;
        int g=weight(i,N)+weight(j,N)-7;
        for(int k=7*R/200*b;k<min(11*R/100*b,j);k++){
            if(8*(i+j+3*k+5)>=5*N)break;
            int lower=max(min(low(i+k,2,N),8*N-16*(j+1)),min(low(j+k,2,N),8*N-16*(i+1)));
            int bridge=min({low(j+k,2,N),8*(N-i-j-2),5*N-3*(i+1-j)});
            lower=max(lower,bridge);

            if(full(i+1,j+1,k+1,N)<=8*(i+j+3*k+5))continue;
            int parent=base(i,j,k,N).h;
            lower=flexible(i,j,k,N,max(parent,lower));
            if(parent>=lower)continue;
            I a=((parent-8*(i+j+k))*M+8*k-1)/(8*k);
            I d=I(lower-parent)*M/(8*(k+1));
            assert(a>=2*M);
            if(a>=L||!d)continue;
            I diff=max(I(0),f[min(L,a+d)]-f[a]-2*ERR);
            assert(diff<=Q);
            totals[ii][j/b][k/b]+=W(UNIT/Q)*N*g*diff/(W(7)*(i+1)*(j+1)*k*(k+1)*(1+(i==j)));
        }
      }
    }
    for(int i=0;i<160;i++)for(int j=0;j<=i;j++)for(int k=0;k<100;k++)
        if(totals[i][j][k])cout<<i<<" "<<j<<" "<<k<<" "<<totals[i][j][k]<<"\n";
}

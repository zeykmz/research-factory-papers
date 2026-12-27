// A pointwise increment above the v3 inactive-region choice.
#include "tables.h"
int old(int i,int j,int k,int n){
    int h=max({T(i,n),T(i+j,n),T(i+j+k,n),min(5*n-3*k,8*n-16*j)});
    if(T(i+k,n)>8*(i+k+2*j))h=max(h,T(i+k,n));
    if(T(j+k,n)>8*(2*i+j+k))h=max(h,T(j+k,n));
    return h;
}
int main(int argc,char **argv){
    assert(argc==2);
    int n=atoi(argv[1]);
    assert(n==1000||n==4000||n==16000||n==32000);
    tables();
    I bin[20][20][13]={};
    {
        int l=185*n/1000,h=n/5;
        #pragma omp parallel for schedule(dynamic)
        for(int i=l;i<h;i++)for(int j=15*n/100;j<=i;j++){
            if(i+4*j+5>98*n/100)break;
            int g=7;
            for(int k=n/20;k<n/10;k++){
                int cutoff=8*(i+j+3*k);
                if(cutoff>=5*n)break;
                if(T(i,n)>cutoff||old(i,j,k,n)>cutoff)continue;
                int v=min({low(j+k,2,n),8*(n-i-j-2),5*n-3*(i+1-j)});
                int first=min(8*n-16*(j+1),5*n-3*(i+1-j));
                int second=min(8*(n-i-j-2),8*(7*n+6*j)/13);
                v=max(v,min(low(j+k,2,n),max(first,second)));
                int prior=max(min(high(i+k,2,n),8*n-16*j),min(high(j+k,2,n),8*n-16*i));
                int ref=max(prior,cutoff+40);
                if(v<=ref)continue;
                I a=max(2*M,((prior-8*(i+j+k))*M+8*k-1)/(8*k));
                I d=I(v-ref)*M/(8*(k+1));
                if(a>=L||!d)continue;
                I diff=max(I(0),f[min(L,a+d)]-f[a]-2*ERR);
                if(diff<=0)continue;
                #pragma omp atomic
                bin[i*100/n][j*100/n][k*100/n]+=W(UNIT/Q)*n*g*diff/(W(7)*(i+1)*(j+1)*k*(k+1)*(1+(i==j)));
            }
        }
    }
    for(int i=0;i<20;i++)for(int j=0;j<=i;j++)for(int k=0;k<13;k++)if(bin[i][j][k])
        cout<<i<<" "<<j<<" "<<k<<" "<<bin[i][j][k]<<"\n";
}

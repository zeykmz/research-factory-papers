// A pointwise increment above the v3 inactive-region choice.
#include "tables.h"
#include "delay.h"
int old(int i,int j,int k,int n){
    int h=max({T(i,n),T(i+j,n),T(i+j+k,n),min(5*n-3*k,8*n-16*j)});
    if(T(i+k,n)>8*(i+k+2*j))h=max(h,T(i+k,n));
    if(T(j+k,n)>8*(2*i+j+k))h=max(h,T(j+k,n));
    return h;
}
int main(int argc,char **argv){
    assert(argc==2);
    int n=atoi(argv[1]);
    assert(n==1000||n==4000||n==16000||n==32000||n==8000);
    tables();
    I bin[50][50]={},sz=0,tot=0;
    for(int side=0;side<=1;side++){
        I count=0;
        int l=side?n/5:180*n/1000,h=side?230*n/1000:n/5;
        #pragma omp parallel for schedule(dynamic) reduction(+:count)
        for(int i=l;i<h;i++)for(int j=95*n/1000;j<15*n/100;j++){
            if(i+4*j+5>98*n/100)break;
            int g=1;
            if(g<=0)break;
            for(int k=6*n/100;k<min(j,11*n/100);k++){
                int cutoff=8*(i+j+3*k);
                if(cutoff>=5*n)break;
                if(T(i,n)>cutoff||old(i,j,k,n)>cutoff)continue;
                
                int prior=max(min(high(i+k,2,n),8*n-16*j),min(high(j+k,2,n),8*n-16*i));
                int ref=max(prior,cutoff+40);
                int v=best(i,j,k,n,ref);
                if(v<=ref)continue;
                I a=max(2*M,((prior-8*(i+j+k))*M+8*k-1)/(8*k));
                I d=I(v-ref)*M/(8*(k+1));
                if(a>=L||!d)continue;
                I diff=max(I(0),f[min(L,a+d)]-f[a]-2*ERR);
                if(diff<=0)continue;
                #pragma omp atomic
                bin[i*200/n][j*200/n]+=W(UNIT/Q)*n*g*diff/(W(7)*(i+1)*(j+1)*k*(k+1)*(1+(i==j)));
                count++;
            }
        }
        sz+=count;
    }
    for(int i=0;i<50;++i)for(int j=0;j<=i;++j)if(bin[i][j]){
        cout<<i<<" "<<j<<" "<<bin[i][j]<<"\n";
        tot+=bin[i][j];
    }
    cout<<1<<" "<<n<<" "<<sz<<" "<<tot<<endl;
}

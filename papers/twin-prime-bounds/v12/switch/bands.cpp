// Partition the original v4 upper computation by the first two labels.
#define main old_precision
#include "precision.cpp"
#undef main
int main(int argc,char**argv){
    int n=argc>1?atoi(argv[1]):8000,d=argc>2?atoi(argv[2]):2;
    assert(n>=1000&&n%1000==0&&d>=0&&(n<<d)<=32000);
    tables(); I ans[20][20]={}, grand=0;
    #pragma omp parallel for schedule(dynamic)
    for(int t=0;t<20;t++){
        for(int i=max(n/1000,t*n/100);i<(t+1)*n/100;i++)
        for(int j=n/1000;j<=i;j++){
            I v=0;
            for(int k=n/1000;k<=min(j,n/8-1)&&8*(i+j+3*k)<5*n;k++)v+=cell(i,j,k,n,d);
            ans[t][100*j/n]+=v;
        }
    }
    for(int t=0;t<20;t++)for(int u=0;u<=t;u++){
        cout<<t<<" "<<u<<" "<<ans[t][u]<<"\n";grand+=ans[t][u];
    }
    cerr<<"C "<<n<<" "<<d<<" "<<grand<<"\n";
    if(n==8000&&d==2)assert(grand==54116282346118231LL);
}

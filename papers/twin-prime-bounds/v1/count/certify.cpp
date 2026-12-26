#include <algorithm>
#include <iostream>
#include <vector>
#include <cassert>
#include <cstdint>
using namespace std;
using I=long long;
using W=__int128;
constexpr I M=200000, Q=10000000000000LL, ERR=2000, L=12*M;
constexpr I UNIT=1000000000000000000LL;
vector<I> F(L+1), f(L+1);
I ceildiv(W a,I b){assert(a>=0&&b>0); return (a+b-1)/b;}
void tables(){
    W A=(W)4*Q*M,B=0;
    for(I j=M;j<=L;++j){
        if(j>3*M)A+=f[j-M]+f[j-M-1];
        if(j>2*M)B+=F[j-M]+F[j-M-1];
        F[j]=A/(2*j);f[j]=B/(2*j);
    }
    cout<<"F(12)-f(12) upper x 1e13 = "<<F[L]-f[L]+2*ERR<<"\n";
}
I f_low(I n,I d){
    if(n<=2*d)return 0;
    return max(0LL,f[min(L,n*M/d)]-ERR);
}
I f_high(I n,I d){
    if(n<=2*d)return 0;
    if(n>=12*d)return F[L]+ERR;
    return f[(n*M+d-1)/d]+ERR;
}
I F_high(I n,I d){
    assert(n>=d);return F[min(L,n*M/d)]+ERR;
}
int wt(I i,I N){
// dimensionless numerator in sevenths. below first bin, 7
    if(i*200<25*N)return 7;
    if(i*200<31*N)return 6;
    if(i*200<36*N)return 5;
    if(i*200<40*N)return 4;
    if(i*200<50*N)return 3;
    if(i*200<53*N)return 2;
    if(i*200<55*N)return 1;
    return 0;
}
void baseline(I N){
    assert(!(N%200));
    I a=N/8;
    I base=8*F_high(5,1)*(UNIT/Q);
    I sub=0,plus=0;
    for(I i=a;i<55*N/200;++i){
        I b=wt(i,N);
        I num=min(5*N,8*N-12*(i+1))-8*(i+1); // min λ−t in units 1/(8N)
        sub+=(UNIT/Q)*b*f_low(num,N)/(7*(i+1));
        for(I j=a;j<=i;++j){
            I g=b+wt(j,N)-7;
            if(g<=0)break;
            assert(num>=16*(j+1));
            I Fup=F_high(num-8*(j+1),N);
            plus+=ceildiv(W(UNIT/Q)*g*Fup,7*i*j*(1+(i==j)));
        }
    }
    // x8 factor; sub may exceed UNIT before normalization.
    cout<<"Baseline x 1e18 = "<<base-8*sub+8*plus<<"\n";
}
I theta(I i,I N){return min(4*(N+i),8*N-12*i);}
I minimum(I i,I r,I N){return min(theta(i,N),theta(i+r,N));}
I lower(I i,I j,I k,I N){
   I ll=max({4*(N+i),minimum(i+j,2,N),minimum(i+j+k,3,N),min(5*N-3*(k+1),8*N-16*(j+1))});
   I s=minimum(i+k,2,N);
   if(s>8*(i+2*j+k+4))ll=max(ll,s);
   s=minimum(j+k,2,N);
   if(s>8*(2*i+j+k+4))ll=max(ll,s);
   return ll;
}
void correction(I N){
    assert(!(N%1000));
    I a=N/8, e=N/1000;
    I val=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:val)
    for(I i=e;i<N/4;++i){
        I b=wt(i,N);
        for(I j=e;j<=i;++j){
            I g=b+wt(j,N)-7;
            if(g<=0)break;
            for(I k=e;k<=min(j,a-1);++k){
                if(5*N<=8*(i+j+3*k))break; // f(upper)=0
                I ll=lower(i,j,k,N);
                I n=ll-8*(i+j+2)-8*(k+1), d=8*(k+1);
                n=max(n,2*d);  // smallest useful argument 
                I dlo=f_low(n,d);
                I dhi=min(f_high(n*(8*k)+(5*N-ll)*d,d*(8*k)),f_high(5*N-8*(i+j+k),8*k));
                I diff=max(0LL,dhi-dlo);
                I mul=(i==j&&j==k)?6:((i==j||j==k)?2:1);
                val+=ceildiv((W)(UNIT/Q)*N*diff*g,7*i*j*k*k*mul);
            }
        }
    }
    cout<<"Correction x 1e18 = "<<val<<"\n";
}
int main(int argc,char**argv){
    tables();
    baseline(argc>2?atoll(argv[2]):40000);
    if(argc<=1 || atoll(argv[1])!=0) correction(argc>1?atoll(argv[1]):4000);
}

#include "cuts.h"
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
void tables(){
    W A=(W)4*Q*M,B=0;
    for(I j=M;j<=L;++j){
        if(j>3*M)A+=f[j-M]+f[j-M-1];
        if(j>2*M)B+=F[j-M]+F[j-M-1];
        F[j]=A/(2*j);f[j]=B/(2*j);
        if(j>M){
            assert(F[j]<=F[j-1]+2*ERR && f[j]>=f[j-1]-2*ERR);
            assert(abs(F[j]-F[j-1])<=110000000 && abs(f[j]-f[j-1])<=110000000);
        }
    }
    cout<<"F(12)-f(12) upper x 1e13 = "<<F[L]-f[L]+2*ERR<<"\n";
}

I rlow(I n, I d){ // 1e13 * f, concave extension below 2
    if(n<=2*d)return -(W(Q)*(2*d-n)+d-1)/d;
    I a=n*M/d;
    if(a>=L)return f[L]-ERR;
    return f[a]-(ERR+1)+((f[a+1]-f[a])*(n*M%d))/d;
}
I rup(W n,I d){ // upper f by linear interpolation and curvature
    if(n<=2*d)return 0;
    if(n>=12*d)return F[L]+ERR;
    I a=n*M/d;
    return f[a]+ERR+190+((W)(f[a+1]-f[a])*(n*M%d)+d-1)/d;
}
I Rhigh(I n,I d){ // upper F, use curvature-free convex chord
    assert(n>=d&&n<12*d);
    I a=n*M/d;
    return F[a]+ERR+1-(F[a]-F[a+1])*(n*M%d)/d;
}

I baseline(I N){
    assert(N%1000==0 && N<=100000);
    int a=N/8;
    I base=8*Rhigh(5,1)*(UNIT/Q); W plus=0,sub=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:sub,plus)
    for(int i=a;i<277*N/1000;++i){
        int b=newweight(i,N);
        I n0=min(5*N,8*N-12*i)-8*i,n1=min(5*N,8*N-12*(i+1))-8*(i+1);
        sub+=(W)(UNIT/Q)*b*(rlow(n0,N)+rlow(n1,N))/(KAP*(2*i+1));
        for(I j=a;j<=i;++j){
            I g=b+newweight(j,N)-KAP;
            if(g<=0)break;
            I x=Rhigh(n1-8*(j+1),N);
            I s= i==j ? 2*x : Rhigh(n0-8*j,N)+Rhigh(n0-8*(j+1),N)+Rhigh(n1-8*j,N)+x;
            W p=W(UNIT/Q)*g*s*(2*i+1)*(2*j+1);
            W d=W(16*KAP)*i*(i+1)*j*(j+1);
            plus+=(p+d-1)/d;
        }
    }
    W target=base+8*(plus-sub);
    assert(0<target&&target<4*(W)UNIT);
    return (I)target;
}
int main(int argc,char**argv){
    assert(argc==2);
    tables();
    int N=atoi(argv[1]);
    cout<<"B "<<N<<" "<<baseline(N)<<endl;
}

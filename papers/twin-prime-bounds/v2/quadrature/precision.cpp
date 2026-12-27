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

I baseline(I N){
    assert(!(N%200)&&N<=200000);
    int a=N/8;
    I base=8*Rhigh(5,1)*(UNIT/Q); W plus=0,sub=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:sub,plus)
    for(int i=a;i<55*N/200;++i){
        int b=wt(i,N);
        I n0=min(5*N,8*N-12*i)-8*i,n1=min(5*N,8*N-12*(i+1))-8*(i+1);
        sub+=(W)(UNIT/Q)*b*(rlow(n0,N)+rlow(n1,N))/(7*(2*i+1));
        for(I j=a;j<=i;++j){
            I g=b+wt(j,N)-7;
            if(g<=0)break;
            I x=Rhigh(n1-8*(j+1),N);
            I s= i==j ? 2*x : Rhigh(n0-8*j,N)+Rhigh(n0-8*(j+1),N)+Rhigh(n1-8*j,N)+x;
            W p=W(UNIT/Q)*g*s*(2*i+1)*(2*j+1);
            W d=W(112)*i*(i+1)*j*(j+1);
            plus+=(p+d-1)/d;
        }
    }
    W target=base+8*(plus-sub);
    assert(0<target&&target<4*(W)UNIT);
    return (I)target;
}
I high(I i,I n,I N){return min(4*(N+i+n),8*N-12*i);}
I T(I i,I N){return min(4*(N+i),8*N-12*i);}
I lower8(int i,int j,int k,int N,int mask){
    // Select only candidates that can win somewhere in the box.
    // Bound each coordinate by separate interpolation, in r=1/v for the last.
    I l[6]={};
    I lo1=4*(N+i);
    I lo2=min(T(i+j,N),T(i+j+2,N));
    I lo3=min(T(i+j+k,N),T(i+j+k+3,N));
    I lo4=min(5*N-3*(k+1),8*N-16*(j+1));
    I lo5=(mask&1)?min(T(i+k,N),T(i+k+2,N)):0;
    I lo6=(mask&2)?min(T(j+k,N),T(j+k+2,N)):0;
    I h=max({lo1,lo2,lo3,lo4,lo5,lo6});
    if(h>=8*(i+j+2+13*(k+1)))return 8*(f[L]-ERR);
    bool ok1=4*(N+i+1)>=h;
    bool ok2=high(i+j,2,N)>=h;
    bool ok3=high(i+j+k,3,N)>=h;
    bool ok4=min(5*N-3*k,8*N-16*j)>=h;
    bool ok5=(mask&1)&&high(i+k,2,N)>=h;
    bool ok6=(mask&2)&&high(j+k,2,N)>=h;

    for(int a=i;a<=i+1;++a)for(int b=j;b<=j+1;++b)for(int c=k;c<=k+1;++c){
        I m=8*(a+b+c),d=8*c;
        if(ok1)l[0]+=rlow(4*(N+a)-m,d);
        if(ok2)l[1]+=rlow(T(a+b,N)-m,d);
        if(ok3)l[2]+=rlow(T(a+b+c,N)-m,d);
        if(ok4)l[3]+=rlow(min(5*N-3*c,8*N-16*b)-m,d);
        if(ok5)l[4]+=rlow(T(a+c,N)-m,d);
        if(ok6)l[5]+=rlow(T(b+c,N)-m,d);
    }
    return max(0LL,*max_element(l,l+6));
}
I up(I i,I j,I k,I N){ // s0 cell average upper via separate Jensen
    if(5*N<=8*(i+j+3*k))return 0;
    if(5*N<8*(i+j+3*k+5))return rup(5*N-8*(i+j+k),8*k);
    I a=2*i+1,b=2*j+1;
    I h=5*N*a*b-16*(i*(i+1)*b+j*(j+1)*a);
    I d=16*a*b*k*(k+1);
    return rup((W)h*(2*k+1)-d,d);
}
I cell(int i,int j,int k,int N,int lev){
    if(5*N<=8*(i+j+3*k))return 0;
    bool sorted=(i>j&&j>k);
    int den=!sorted?(i==k?6:2):1;
    bool a=T(i+k+2,N)>8*(i+2*j+k+4), b=T(j+k+2,N)>8*(2*i+j+k+4);
    bool c=!a&&T(i+k,N)>8*(i+2*j+k),d=!b&&T(j+k,N)>8*(2*i+j+k);
    bool touch=5*N<8*(i+j+3*k+5);
    if(lev>0&&(c||d||touch||!sorted)){
        W val=0;
        for(int x=2*i;x<=2*i+1;++x)for(int y=2*j;y<=min(x,2*j+1);++y)
        for(int z=2*k;z<=min(y,2*k+1);++z)val+=cell(x,y,z,2*N,lev-1);
        assert(0<=val&&val<UNIT);
        return (I)val;
    }
    I g=wt(i,N)+wt(j,N)-7;
    I v=up(i,j,k,N), low=lower8(i,j,k,N,a+2*b);
    I del=8*v-low;
    if(!sorted){
        v=rup(5*N-8*(i+j+k),8*k);
        I t=i+1,u=j+1,r=k+1,m=8*(t+u+r);
        I mx=max({4*(N+t),T(t+u,N),T(t+u+r,N),min(5*N-3*r,8*N-16*u)});
        if(a)mx=max(mx,T(t+r,N));
        if(b)mx=max(mx,T(u+r,N));
        del=8*(v-max(0LL,rlow(mx-m,8*r)));
    }
    assert(del>=0);
    W num=W(UNIT/Q)*N*g*del*(2*i+1)*(2*j+1);
    // A tie between u,v puts extra weight on the smaller v.
    // Bound the v^-2 density by its maximum before using order volume.
    W bot=W(224)*i*(i+1)*j*(j+1)*k*(j==k?k:k+1)*den;
    W z=(num+bot-1)/bot;
    assert(z>=0&&z<UNIT);
    return (I)z;
}
I correct(int N,int lev){
    assert(N%1000==0&&lev>=0&&lev<5&&N*(1<<lev)<=32000);
    W val=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:val)
    for(int i=N/1000;i<N/4;++i){
        for(int j=N/1000;j<=i;++j){
            if(wt(i,N)+wt(j,N)<=7)break;
            for(int k=N/1000;k<=min(j,N/8-1);++k){
                if(5*N<=8*(i+j+3*k))break;
                val+=cell(i,j,k,N,lev);
            }
        }
    }
    assert(0<=val&&val<UNIT);
    return (I)val;
}
int main(int argc,char**argv){
    if(argc!=4)return 1;
    int n=atoi(argv[1]),lev=atoi(argv[2]),m=atoi(argv[3]);
    if(n<0||m<0||n>32000||m>200000)return 1;
    tables();
    if(m)cout<<"B "<<m<<" "<<baseline(m)<<endl;
    if(n)cout<<"C "<<n<<" "<<lev<<" "<<correct(n,lev)<<endl;
    return 0;
}

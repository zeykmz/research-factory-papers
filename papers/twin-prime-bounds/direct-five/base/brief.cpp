#ifdef NDEBUG
#error assertions required
#endif
#include <algorithm>
#include <iostream>
#include <cassert>
#include <cstdlib>
#include <cstdint>
#include <vector>
using namespace std;
using i64=int64_t;using big=__int128_t;
constexpr i64 Q=1000000000000LL,M=200000,L=12*M;
i64 f[L+1],F[L+1];
void fill_sieve(){
 big a=0,b=big(4)*Q*M;
 for(int i=M;i<=L;i++){
   if(i>2*M)a+=F[i-M-1]+F[i-M];
   if(i>3*M)b+=f[i-M-1]+f[i-M];
   f[i]=a/(2*i);F[i]=b/(2*i);
 }
}
i64 fup(i64 n,int d){
 if(n<=2*d)return 0;
 i64 ix=(n*M+d-1)/d;
 return (ix>L?F[L]:f[ix])+25;
}
i64 fdown(i64 n,int d){
 if(n<=2*d)return 0;
 return f[min(n*M/d,L)]-25;
}
int w[1001];
void data_in(){
 int d,j=0,h=100000,a,b;
 cin>>d;
 while(cin>>a>>b){
    assert(j<a&&a<=1000&&0<=b&&b<=h);
    while(j<a)w[j++]=h;
    h=b;
 }
 assert(d==100000&&j==1000&&h==0&&w[119]==d&&w[120]==90836&&w[281]&&w[282]==0);
}
void elementary(){
 const int R=100000,A=12000;
 auto plus=[](int t){
    i64 idx=i64(t)*M/12000;
    assert(M<=idx&&idx<=L);
    return F[idx]+25;
 };
 i64 pos=0,neg=0,main=(big(1000000)*R*plus(62500)+A-1)/A;
 for(int i=A;i<28200;i++){
    int a=i+1,b=min(62500-a,R-(5*a+1)/2);
    int h=w[i/100];
    assert(h&&b>=2*A);
    neg+=big(10)*R*h*fdown(b,A)/(big(a)*A);
    for(int j=A;j<=i;j++){
       int g=h+w[j/100]-100000;
       if(g<=0)continue;
       assert(b-j-1>A);
       int u=j+1;
       if(a<=25000)assert(a+4*u<=R);
       else assert(5*a+4*u<=2*R);
       assert(a+u<=43600);
       big den=big(i)*j*A*(1+(i==j));
       pos+=(big(10)*R*g*plus(b-j-1)+den-1)/den;
    }
 }
 cout<<main<<" "<<neg<<" "<<pos<<" "<<main-neg+pos<<"\n";
}
int main(int argc,char**argv){
 assert(argc==2);
 const int n=atoi(argv[1]);
 assert(n%1000==0&&n>=1000&&n<=20000);
 int D=100000;
 data_in();
 fill_sieve();
 elementary();
 auto T=[&](int x){return min(4*(n+x),8*n-12*x);};
 i64 total=0;
 #pragma omp parallel for reduction(+:total) schedule(dynamic)
 for(int i=n/1000;i<n/4;i++)for(int j=n/1000;j<=i;j++){
  int g=w[i*1000/n]+w[j*1000/n]-D;if(g<=0)continue;
  assert(i+1+4*(j+1)<=n);
  i64 val=0;
  for(int k=n/1000;k<=j&&k<3*n/25&&8*(i+j+3*k)<5*n;k++){
    int u=i+1,v=j+1,r=k+1,s=u+v+r;
    int m=max({T(u),T(u+v),T(s),min(5*n-3*r,8*n-16*v)});
    if(T(u+r)>8*(u+2*v+r))m=max(m,T(u+r));
    if(T(v+r)>8*(2*u+v+r))m=max(m,T(v+r));
    i64 high=fup(5*n-8*(s-3),8*k);
    i64 low=fdown(m-8*s,8*r);
    assert(high>=low);
    int mult=i==k?6:i==j||j==k?2:1;
    big q=big(i)*j*k*k*mult;
    val+=(big(high-low)*10*g*n+q-1)/q;
  }
  total+=val;
 }
 cout<<n<<" "<<total<<"\n";
}
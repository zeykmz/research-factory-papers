#ifdef NDEBUG
#error assertions required
#endif
// Direct transition from the third level to the fifth. No fourth payment.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdlib>
using namespace std;
using I=long long;
using Z=__int128_t;
constexpr int m=100000;
constexpr I Q=1000000000000LL;
I lo[2*m+1],hi[2*m+1];
int w[50],N;
int tent(int a){return min(4*(N+a),8*N-12*a);}
int cap(int x,int n){return min({4*(N+x+n),8*N-12*x,5*N});}
struct Offer{int left,right,top;};
I F[50][50];
int main(int argc,char**argv){
 assert(argc==2);N=atoi(argv[1]);assert(200<=N&&N<=1600&&N%200==0);
 I a=0,b=0;
 for(int i=1;i<=2*m;++i){
   a+=Q/(m+i); b+=Q/(m+i-1)+1;
   lo[i]=Z(2*m)*a/(2*m+i);
   hi[i]=Z(2*m)*b/(2*m+i)+1;
 }
 int d,x,y; assert(scanf("%d",&d)==1 && d==100000);
 for(int i=0;i<50;i++) {
   if(i<24) w[i]=d;
   else {assert(scanf("%d%d",&x,&y)==2 && x==5*i);w[i]=y;}
 }
 #pragma omp parallel for schedule(dynamic,1)
 for(int i=0;i<50;i++)for(int j=0;j<=i;j++){
   int g=w[i]+w[j]-d;
   if(g<=0)continue;
   Z amount=0;
   for(int t=i*N/200;t<(i+1)*N/200;t++)
   for(int u=j*N/200;u<=t&&u<(j+1)*N/200;u++)
   for(int v=N/50;v<=u&&v<3*N/25;v++){
     int s=t+u+v;
     int H=max({cap(t,1),cap(t+u,2),cap(s,3),min(5*N-3*v,8*N-16*u)});
     int low=max({tent(t+1),tent(t+u+2),tent(s+3),min(5*N-3*(v+1),8*N-16*(u+1))});
     for(int r:{t,u}){
       int z=t+u-r+v;
       if(8*(z+2*r)<tent(z))H=max(H,cap(z,2));
       if(8*(z+2*r+4)<tent(z+2))low=max(low,tent(z+2));
     }
     if(H==5*N||low<=8*(s+2*v+5))continue;
     for(int k=N/50;k<=v&&8*(s+k+4+3*(N/50+1))<5*N;k++){
       int q=s+k,ini=max(N/50,(H-8*q)/40),end=min(k,(5*N-8*(q+4)-1)/24-1);
       if(ini>end)continue;
       int data[]={t,u,v,k},fixed=H,count=0;
       Offer offer[16];
       for(int mask=1;mask<16;mask++){
         int lit=0,n=0,c=0,bound=8*N,save=8*N;
         for(int h=0;h<4;h++){
           if(mask>>h&1){lit+=data[h];++n;save=bound;}
           else {int r=data[h]+1;bound=min(bound,8*(N-c-2*r));c+=r;}
         }
         fixed=max(fixed,min({4*(N+lit),8*N-12*(lit+n),save}));
         if(bound>H&&4*(N+lit+end)>H&&8*N-12*(lit+n+ini+1)>H)
           offer[count++]={4*(N+lit),8*N-12*(lit+n+1),bound};
       }
       if(!count&&fixed==H)continue;
       int rep=1,mult=1;
       for(int h=1;h<4;h++){rep=data[h]==data[h-1]?rep+1:1;mult*=rep;}
       I div=I(t+1)*(u+1)*(v+1)*(k+1)*mult;
       for(int z=ini;z<=end;z++){
         int child=fixed;
         for(int p=0;p<count;p++){
           auto r=offer[p];
           child=max(child,min({r.left+4*z,r.right-12*z,r.top}));
         }
         int diff=child-max(H,8*(q+4+3*(z+1))); if(diff<=0)continue;
         int start=max(0,(m*(H-8*q-24*z)+8*z-1)/(8*z));if(start>=2*m)continue;
         int stop=min(2*m,start+m*diff/(8*(z+1)));
         I gain=lo[stop]-hi[start]; if(gain<=0)continue;
         amount+=Z(10)*N*g*gain/(Z(div)*(z+1)*(z+1)*(k==z?rep+1:1));
       }
     }
   }
   assert(amount>=0&&amount<1000000000000000000LL);
   F[i][j]=amount;
 }
 Z total=0;
 for(int i=0;i<50;i++)for(int j=0;j<=i;j++)if(F[i][j]){
   total+=F[i][j];printf("%d %d %lld\n",i,j,F[i][j]);
 }
 assert(total>0&&total<1000000000000000000LL);printf("%d %lld\n",N,(I)total);
}

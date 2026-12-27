// Descending index enumeration for the positive-weight strip.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using namespace std;
using I=int64_t;
using Z=__int128_t;
constexpr I Q=1000000000000LL;
constexpr int M=200000,U=12*M;
constexpr Z Scale=Z(1)<<68;
I F[U+1],f[U+1],cells;
int wt[1000];
int N,D,i,j,lo,hi,lowest;
Z paid,total;
void init(){
    int d,a,b=100000,k=0;
    assert(scanf("%d",&d)==1 && d==b);
    while(scanf("%d",&a)==1){
        assert(k<a&&a<=1000);
        while(k<a)wt[k++]=b;
        assert(scanf("%d",&b)==1&&b>=0&&b<=wt[k-1]);
    }
    assert(k==1000&&b==0&&wt[180]==66720&&wt[195]==50000);
    Z v=4*Z(Q)*M,w=0;
    for(int k=M;k<=U;k++){
        if(k>2*M)w+=F[k-M-1]+F[k-M];
        if(k>3*M)v+=f[k-M-1]+f[k-M];
        F[k]=v/(2*k); f[k]=w/(2*k);
    }
}
int ceildiv(I a,int b){assert(a>=0);return (a+b-1)/b;}
void last(int v,int s,int c,int top,Z mass){
    int h=s+D-1;
    int B=(i+v+4*j>=N || 5*(i+v)+4*j>=2*N)?0:8*N-12*(i+v);
    int P=max({4*(N+i),top,B});
    int R=max({4*(N+i+1),top,B-12});
    if(P>=5*N)return;
    int start=max({lo,P/4-N-i+1,(P-8*s)/(8*13)+1});
    int end=min({hi,v-1,(8*N-R-1)/12-i-2,N+i-2*c-1,(2*N-3*i-2*c-9)/5});
    if(D%2)end=min({end,(N+i-2*h-5)/5,(2*N-3*i-2*h-13)/9});
    for(int r=start;r<=end;r++){
        int X=4*(N+i+r),Y=8*N-12*(i+r+2);
        int V=min(X+8,Y);
        int gap=min(X-P,Y-R);
        if(D%2)gap=min(gap,V-8*(h+3*(r+1)));
        if(V<=8*(c+r+1)||gap<=0)continue;
        int a=ceildiv(I(P-8*s-8*r)*M,8*r);
        if(D%2)a=max(a,2*M);
        if(a>=U)continue;
        assert(a>=M);
        int b=min<I>(U,a+I(gap)*M/(8*(r+1)));
        I d=(D%2?f[b]-f[a]:F[a]-F[b])-50;
        if(d>0){
            ++cells;
            Z add=mass*d*10*N/(r*(r+1));
            assert(add>=0 && paid<=((Z(1)<<126)-1)-add);
            paid+=add;
        }
    }
}
void middle(int b,int prev,int s,int c,int L,int top,int run,int p,Z A){
    int h=s+b-1;
    int cap=min(prev,(5*N-1)/8-h-(D-b-1)*(lowest+1)-1);
    if(b&1)cap=min(cap,((L-1)/8-h)/3-1);
    for(int x=lowest;x<=cap;x++){
        int z=h+2*(x+1);
        int run2=x==prev?run+1:1;
        int C=max(c,z);
        if(8*(C+lo+1)>=5*N)break;
        if((b&1)&&8*(z+x+1)>=L)break;
        Z m=2*A/(2*x+1);
        if(b==D-1)last(x,s+x,C,top,m/(p*run2));
        else middle(b+1,x,s+x,C,L,top,run2,p*run2,m);
    }
}
void leading(int g){
    hi=min({(N-4*i-8)/3,N-i-4*j-7,D<=7?N/50-1:3*N/25-1});
    if(hi<lo)return;
    lowest=max(lo+1,min({max(N/4-i+1,(N-4*i-hi)/3+1),N-i-4*j,(2*N-4*j+4)/5-i}));
    int h=i+j+2,c=i+1+2*(j+1);
    Z A=2*(2*Scale*g/(2*i+1))/(2*j+1);
    int kmax=min({3*N/25-1,((5*N-1)/8-h)/3-1,
            (5*N-1)/8-h-(D-4)*(lowest+1)-1});
    for(int k=lowest;k<=kmax;k++){
        int L=max(4*(N+i+1),min(8*N-16*(j+1),5*N-3*(k+1)));
        if(8*(h+3*(k+1))>=L)break;
        int top=min(8*N-16*j,5*N-3*k);
        int C=max(c,h+2*(k+1));
        Z m=2*A/(2*k+1);
        if(D==4)last(k,i+j+k,C,top,m);
        else middle(4,k,i+j+k,C,L,top,1,1,m);
    }
}
int main(int argc,char**argv){
    assert(argc==3);
    D=atoi(argv[1]); N=atoi(argv[2]);
    constexpr int maxN[]={4000,2200,1600,1200,1000,1000,800,800};
    assert(D>=4&&D<=11&&N>=200&&N<=maxN[D-4]&&N%200==0);
    init();lo=(N+999)/1000;
    lo=max(lo,2);
    for(i=N/5;i<N/4;i++)for(j=N*9/50;j<i;j++){
        int g=wt[1000*i/N]+wt[1000*j/N]-100000;
        if(g<=0)break;
        assert(g<=16720&&j<39*N/200);
        paid=0;
        leading(g);
        total+=paid/Scale;
        assert(total>=0&&total<=INT64_MAX);
        printf("%d %d %lld\n",i,j,(long long)(paid/Scale));
    }
    fprintf(stderr,"%d %d %lld %lld\n",D,N,(long long)cells,(long long)total);
}

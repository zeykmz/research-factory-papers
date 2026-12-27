// Last coordinate admitted independently, all previous masks retained.
#ifdef NDEBUG
#error Keep assertions enabled
#endif
#include <cassert>
#include <cstdint>
#include <algorithm>
#include <cstdio>
#include <cstdlib>
using namespace std;
using I=int64_t;
using Z=__int128_t;
constexpr int M=200000,U=12*M;
constexpr I Q=1000000000000LL;
constexpr Z R=Z(1)<<68;
int N,H,top,low,W[1000],amin,amax,bmin,bmax;
I F[U+1],f[U+1];
bool cut[800][161][96];
void init(const char *weights){
    int x,y,z,cnt=0;
    FILE *w=fopen(weights,"r");
    assert(w&&fscanf(w,"%d",&x)==1&&x==100000);
    int t=0;
    while(fscanf(w,"%d %d",&y,&z)==2){
        assert(y<=1000&&t<y&&x>=z&&z>=0);
        while(t<y)W[t++]=x;
        x=z;
    }
    assert(t==1000&&x==0);fclose(w);
    while(scanf("%d %d %d",&x,&y,&z)==3){
        assert(x>=128&&x<160&&y>=80&&y<=x&&z>=28&&z<84&&z<=y);
        assert(!cut[x][y][z]);cut[x][y][z]=true;++cnt;
    }
    assert(cnt==3490);
    Z a=4*Z(Q)*M,b=0;
    for(int i=M;i<=U;i++){
        if(i>2*M)b+=F[i-M-1]+F[i-M];
        if(i>3*M)a+=f[i-M-1]+f[i-M];
        F[i]=a/(2*i);f[i]=b/(2*i);
    }
}
bool selected(int i,int j,int k){
    if(5*(i+1)<=4*N/5 || 10*(j+1)<=N)return false;
    for(int x=800*i/N;x<=(800*i+799)/N;++x)
    for(int y=800*j/N;y<=(800*j+799)/N;++y)
    for(int z=800*k/N;z<=(800*k+799)/N;++z)
        if(cut[x][y][z])return true;
    return false;
}
struct S{int a,b,c,d;};
S state[8][128];
I visit[8]={},pass[8]={},terminal=0,hit=0,nonfinal=0,without=0;
int x[9],g;
Z sum,all;
int T(int a){return min(4*(N+a),8*N-12*a);}
int high(int a,int b){return min({H,4*(N+b),8*N-12*a});}
void last(int s,int P,int inherited,int p){
    int end=x[7]-1;
    int begin=max(low,(P-8*s)/104+1);
    if(begin>end)return;
    int vals[300];
    fill(vals+begin,vals+end+1,inherited);
    for(int m=0;m<128;m++){
        auto t=state[7][m];
        if(8*(N-t.d)<=P)continue;
        int l=max(begin,P/4-N-t.a+1),u=min(end,(8*N-P-1)/12-t.b-1);
        for(int z=l;z<=u;z++)
            vals[z]=max(vals[z],min({4*(N+t.a+z),8*N-12*(t.b+z+1),8*N-8*t.d}));
    }
    for(int z=begin;z<=end;z++){
        ++terminal;
        int child=vals[z];
        if(child<=P)continue;
        int a=(I(P-8*s-8*z)*M+8*z-1)/(8*z);
        assert(a>=M);
        if(a>=U)continue;
        int b=min<I>(U,a+I(child-P)*M/(8*(z+1)));
        I d=F[a]-F[b]-50;
        if(d<=0)continue;
        ++hit;
        nonfinal+=child==inherited;
        without+=inherited>P;
        Z mass=R*g;
        for(int m=1;m<=7;m++)mass=2*mass/(2*x[m]+1);
        mass/=p;
        Z v=mass*d*10*N/(z*(z+1));
        assert(v>=0&&sum<=(Z(1)<<126)-1-v);
        sum+=v;
    }
}
void search(int j,int s,int P,int L,int inherited,int run,int p){
    int hi=min({j==1?N/5-1:x[j-1],j>=3?3*N/25-1:N,(H-1)/8-s-7-(9-j)*top-2});
    if(j&1)hi=min(hi,((H-1)/8-s-j+1)/3-1);
    if(j==1)hi=min(hi,amax-1);
    if(j==2)hi=min(hi,bmax-1);
    for(int k=max(top,j==1?amin:j==2?bmin:0);k<=hi;k++){
        x[j]=k;
        if(j==2){
            g=W[1000*x[1]/N]+W[1000*k/N]-100000;
            if(g<=0)break;
        }
        if(j==3&&selected(x[1],x[2],k))continue;
        ++visit[j];
        int h=P,l=L,r=inherited;
        if(j==3){
            int i=x[1],u=x[2];
            h=max({high(i,i+1),high(i+u,i+u+2),high(s+k,s+k+3),min(H-3*k,8*N-16*u)});
            l=max({T(i+1),T(i+u+2),T(s+k+3),min(H-3*(k+1),8*N-16*(u+1))});
        }
        int bit=1<<(j-1);
        for(int m=0;m<bit&&h<H-8;m++){
            auto t=state[j-1][m];
            int a=t.a+k,b=t.b+k+1;
            state[j][m]={t.a,t.b,max(t.c,s-t.a+2*k),max(t.d,s+j-1-t.b+2*(k+1))};
            state[j][m+bit]={a,b,t.c,t.d};
            r=max(r,min({4*(N+a),8*N-12*b,8*N-8*t.d}));
            if(j<=2|| (j==3&&m!=1&&m!=2) || (j>=4&&!m) || (j==4&&(m==4||m==7)))continue;
            if(a+2*t.c<N&&5*a+2*t.c<2*N)h=max(h,min(high(a,b),8*(N-t.c)));
            if(b+2*t.d<N&&5*b+2*t.d<2*N)l=max(l,T(b));
        }
        if(h>=H-8)continue;
        if((j&1)&&j>=3&&l<=8*(s+j-1+3*(k+1)))continue;
        ++pass[j];
        int next=k==x[j-1]?run+1:1;
        if(j<7)search(j+1,s+k,h,l,r,next,p*next);
        else last(s+k,h,r,p*next);
        if(j==2){
            if(sum>0)printf("%d %d %lld\n",x[1],k,(long long)(sum/R));
            all+=sum/R;sum=0;
        }
    }
}
int main(int argc,char**argv){
    assert(argc==8);
    N=atoi(argv[1]); H=5*N; top=atoi(argv[2]);low=(N+999)/1000;
    assert(N%200==0&&N>=200&&N<=800&&top==N/50);
    amin=atoi(argv[3]);amax=atoi(argv[4]);bmin=atoi(argv[5]);bmax=atoi(argv[6]);
    assert(top<=amin&&amin<amax&&amax<=N/5&&top<=bmin&&bmin<bmax&&bmax<=N/5);
    init(argv[7]);
    search(1,0,0,0,0,0,1);
    for(int j=1;j<=7;j++)fprintf(stderr,"%d %lld %lld\n",j,(long long)visit[j],(long long)pass[j]);
    assert(all>=0&&all<INT64_MAX);
    fprintf(stderr,"terminal %lld gain-cells %lld earlier %lld earlier-best %lld total %lld\n",
            (long long)terminal,(long long)hit,(long long)without,(long long)nonfinal,(long long)all);
}

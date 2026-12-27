// Alternative enumeration via the two equality planes. Single-threaded C++17.
// Compile with -O3 and assertions enabled. Optional -DCHECK_V7 adds a direct
// comparison of each positive numerator with the original v7 terminal leaf.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#ifdef CHECK_V7
#define main old_penalty_main
#include "penalty.cpp"
#undef main
#endif
namespace audit {
using U=std::int64_t;
using Wide=__int128;
constexpr int M=200000, L=12*M;
constexpr U Q=10000000000000LL;
std::vector<U> lower(L+1);

void build(){
    // Store the sums at interior points, adjoining the two endpoints once.
    std::vector<U> upper(L+1);
    Wide sum_upper=0, sum_lower=0;
    for(int i=M;i<=L;i++){
        Wide a=4*Wide(M)*Q;
        if(i>3*M){a+=2*sum_lower+lower[i-M];sum_lower+=lower[i-M];}
        upper[i]=a/(2*i);
        if(i>2*M){
            lower[i]=(2*sum_upper+upper[M]+upper[i-M])/(2*i);
            sum_upper+=upper[i-M];
        }
    }
    assert(lower[L]==5614594835671LL);
#ifdef CHECK_V7
    for(int i=M;i<=L;i++)assert(lower[i]==::f[i]&&upper[i]==::F[i]);
#endif
}

// Integrate the triangular distribution of w(x+z), multiplying by the
// proportion of allowed y offsets. Simpson is exact on each unit interval.
int weight(int w,int t){
    auto product=[=](int twice){
        int triangle=std::min(twice,4*w-twice);
        return triangle*std::clamp(2*t-twice,0,8);
    };
    int integral=0;
    for(int p=0;p<2*w;p++)
        integral+=product(2*p)+4*product(2*p+1)+product(2*p+2);
    assert((25*integral)%(4*w*w)==0);
    return 25*integral/(4*w*w);
}
int first[7],second[15];

int level(int x,int n){return 4*x<n?4*n+4*x:8*n-12*x;}
bool ok(int x,int y,int n){return level(x,n)>8*x+16*y;}
bool partial(int x,int y,int n){
    return ok(x,y,n)&&!ok(x+2,y+1,n);
}
int portion(int x,int y,int n){
    if(!partial(x,y,n))return 0;
    int a=n-x-4*y,b=2*n-5*x-4*y;
#ifdef EXACT_PLANES
    assert(n%16==0);
    return std::min(first[std::min(a,6)],second[std::min(b,14)]);
#else
    if(a>=6)return second[std::min(b,14)];
    if(b>=14)return first[a];
    return 0;
#endif
}
bool ascending(int i,int j,int k,int n){
    return k>=n/1000&&k<3*n/25&&i<n/4&&i>j&&j>k&&i+4*j<n
           &&8*(i+j+3*k)<5*n;
}
void leaf(int i,int j,int k,int n){
    // Positive cells must have been bisected twice in the production grid.
    for(int z:{4,2,1}){
        if((n/z)%1000)continue;
        int t=i/z,u=j/z,v=k/z,m=n/z;
        assert(t<m/4&&u<=t&&v<=u&&v>=m/1000&&v<3*m/25);
        assert(t+4*u<m&&8*(t+u+3*v)<5*m);
        assert(partial(t+v,u,m)||partial(u+v,t,m));
    }
}
U hits[50][50];
Wide recovered[50][50];
U both_cross=0,both_positive=0,positive_by_label[2]={};

void charge(int i,int j,int k,int n){
    const int x=i+k,y=j+k,s=i+j+k;
    int pct[]={portion(x,j,n),portion(y,i,n)};
    if(!pct[0]&&!pct[1])return;
    int ref=std::max({level(i,n),level(i+j,n),level(s,n),
                      std::min(5*n-3*k,8*(n-2*j))});
    if(ok(x+2,j+1,n))ref=std::max(ref,level(x,n));
    if(ok(y+2,i+1,n))ref=std::max(ref,level(y,n));
    int r=ref-8*s;
    if(r>=96*k)return;
    auto bound=[=](U a,int b,bool upward)->U{
        if(a<=2*b)return 0;
        int z=std::min<U>(L,(a*M+(upward?b-1:0))/b);
        return lower[z]+(upward?2000:-2000);
    };
    U top=bound(r,8*k,true);
    auto extra=[&](int label,int p){
        return p*std::max<U>(0,bound(level(label+2,n)-8*(s+3),8*(k+1),false)-top);
    };
    U a=extra(x,pct[0]),b=extra(y,pct[1]),gain=std::max(a,b);
    if(!gain)return;
    Wide z=Wide(gain)*n*100000;
    z/=k+1;z/=k+1;z/=i+1;z/=j+1;z/=4200;
    if(!z)return;
    assert(z<1000000000000000000LL);
    leaf(i,j,k,n);
    both_cross+=partial(x,j,n)&&partial(y,i,n);
    both_positive+=a>0&&b>0;
    positive_by_label[b>a]++;
    hits[200*i/n][200*j/n]++;
    recovered[200*i/n][200*j/n]+=z;
#ifdef CHECK_V7
    assert(z<=::cell(i,j,k,n,0));
#endif
}

void enumerate(int n){
    build();
    for(int a=1;a<=6;a++)first[a]=weight(1,a);
    for(int b=1;b<=14;b++)second[b]=weight(5,b);
    for(int m=n/1000;m<n/4;m++){
        for(int w:{1,5})for(int r=1;r<=2*w+4;r++){
            // m is the complementary coordinate. Recover the selected
            // pair total x uniquely from the plane and its integer slack.
            int tmp=(w==1?n:2*n)-4*m-r;
            if(tmp%w)continue;
            int x=tmp/w;
            if(!partial(x,m,n))continue;
            if(w==5&&n-x-4*m<=6)continue;  // first arm enumerated this pair
            int last=std::min(3*n/25-1,(5*n-8*(x+m)-1)/16);
            for(int k=n/1000;k<=last;k++){
                int u=x-k;
                if(u>=n/4||k>=u||k>=m||m==u)continue;
                int i=std::max(m,u),j=std::min(m,u);
                if(!ascending(i,j,k,n))continue;
                if(m==i&&partial(i+k,j,n))continue; // first choice owns both
                charge(i,j,k,n);
            }
        }
    }
    for(int i=0;i<50;i++)for(int j=0;j<=i;j++)if(hits[i][j]){
        assert(recovered[i][j]<1000000000000000000LL);
        std::printf("%d %d %lld %lld\n",i,j,(long long)hits[i][j],(long long)recovered[i][j]);
    }
    std::fprintf(stderr,"N=%d, selected t+v %lld, u+v %lld, both cut %lld, both profitable %lld\n",
          n,(long long)positive_by_label[0],(long long)positive_by_label[1],
          (long long)both_cross,(long long)both_positive);
}
}
int main(int argc,char **argv){
    if(argc!=2)return 2;
    int n=std::atoi(argv[1]);
    if(n<1000||n>32000||n%1000)return 2;
#ifdef CHECK_V7
    ::tables(); // Its header on stdout is omitted when comparing files.
#endif
    audit::enumerate(n);
}

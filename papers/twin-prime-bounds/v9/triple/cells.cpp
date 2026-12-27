// Lower bound on each triple integral. N is a multiple of 1000.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <cstdint>
#include <cstdlib>
using namespace std;
using I=int64_t;using W=__int128_t;
constexpr I scale=1000000000000000000LL;
int main(int argc,char**argv){
    if(argc!=2)return 1;
    int n=atoi(argv[1]);
    if(n%1000||n<1000||n>80000)return 2;
    int a=3*n/25,w=n/200;
    auto T=[&](int s){return min(n+s,2*n-3*(s+2));};
    auto S=[&](int i){return (i-a)/w;};
    I tally[5][5][5]={},cnt[5][5][5]={};
    for(int k=a;3*k+2*a<5*n/8;++k)
    for(int j=k;2*j+k+2*a<5*n/8;++j)
    for(int i=j;i+j+k+2*a<5*n/8;++i){
        int b=max({T(i+j),T(i+k),T(j+k)});
        I x=b-2*(i+j+k+3+2*a);
        if(x<=0)continue;
        const I m=i==k?6:(i==j||j==k?2:1);
        I d=4*a+x;
        W y=W(scale)*8*n*x/(W(d)*d*(i+1)*(j+1)*(k+1)*m);
        assert(y>=0&&y<scale);
        tally[S(i)][S(j)][S(k)]+=y;
        cnt[S(i)][S(j)][S(k)]+=y>0;
    }
    for(int i=0;i<5;i++)for(int j=0;j<=i;j++)for(int k=0;k<=j;k++)
        if(tally[i][j][k])cout<<i<<" "<<j<<" "<<k<<" "<<cnt[i][j][k]<<" "<<tally[i][j][k]<<"\n";
}

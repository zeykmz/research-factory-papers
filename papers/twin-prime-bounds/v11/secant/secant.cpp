// Lower sums using the true mean of an individual tent and a secant of f.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
using namespace std;
using Int=long long;
using W=__int128_t;
constexpr Int Q=10000000000000LL;
int main(int argc,char**argv){
    assert(argc==2);
    int N=atoi(argv[1]);assert(N>=1000&&N%1000==0&&N<=60000);
    int a=N*3/25, b=N*7/50, m=N/1000;
    auto level=[&](int sum){return min(3*(N+sum),6*N-9*sum);};
    auto kernel=[&](int v){
        assert(0<=v&&v<=6*N/40);
        Int d=12*a+v;
        Int term=W(24)*N*v*Q/(d*d);
        Int res=term;
        for(int l=1;l<=3;l++){
            term=W(term)*v*v/(d*d);
            res+=term/(2*l+1);
        }
        return res;
    };
    Int count[20][20][20]={},out[20][20][20]={};
    for(int k=a;k<b;k++)for(int j=k;j<b;j++)for(int i=j;i<b;i++){
        int S=i+j+k;
        if(8*(S+2*a)>=5*N)break;
        int best=0,h0=0,h1=0;
        for(int p:{i+j,i+k,j+k}){
            int y=level(p+1)-6*(S+2*a)-9-2*(p+1==N/4);
            if(y>best){
                best=y;
                h0=max(0,level(p+2)-6*(S+2*a+3));
                h1=level(p)-6*(S+2*a);
            }
        }
        if(best<=0)continue;
        assert(0<=h0&&h0<=best&&best<h1);
        Int g=(kernel(h0)*(h1-best)+kernel(h1)*(best-h0))/(h1-h0);
        int ties=i==k?6:(i==j||j==k?2:1);
        W den=W(2*i+1)*(2*j+1)*(2*k+1)*ties;
        Int value=W(800000)*g/den;
        int x=(i-a)/m,y=(j-a)/m,z=(k-a)/m;
        count[x][y][z]++;
        out[x][y][z]+=value;
    }
    for(int i=0;i<20;i++)for(int j=0;j<=i;j++)for(int k=0;k<=j;k++)
        if(out[i][j][k])cout<<i<<" "<<j<<" "<<k<<" "<<count[i][j][k]<<" "<<out[i][j][k]<<"\n";
}

#include "previous.hpp"
#include "delay.hpp"
#include "exact.hpp"
#include "orthogonal.hpp"
int main(){
    constexpr int i=3144,j=1960,k=1480,n=16000,b=78080;
    if(!FirstProof(i,j,k,n,b).covers())return 1;
    if(!alternative::full_cover(i,j,k,n,b))return 2;
    int old=base(i,j,k,n).h;
    int v=max(min(low(i+k,2,n),8*n-16*(j+1)),min(low(j+k,2,n),8*n-16*(i+1)));
    int bridge=min({low(j+k,2,n),8*(n-i-j-2),5*n-3*(i+1-j)});
    int baseline=flexible(i,j,k,n,max({old,v,bridge}));
    int before=best(i,j,k,n,baseline);
    if(before>=b)return 3;
    cout<<"cell "<<i<<" "<<j<<" "<<k<<" at "<<n<<" previous "<<before<<" certified "<<b<<" denominator "<<8*n<<"\n";
}

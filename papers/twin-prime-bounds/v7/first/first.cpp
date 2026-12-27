// Directed lower sum for the first-tail choice.  No floating point operations.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
using namespace std;
using I=int64_t;
using W=__int128_t;
constexpr I C=358904, F=1000000000;
static_assert(C%13==0 && C%17==0 && C%8==0 && C%14==0 && C%29==0);

int main(int argc,char **argv){
    if(argc!=2) return 1;
    const I n=atoll(argv[1]);
    if(n<1000 || n>128000 || n%1000) return 2;
    for(int side=0;side<2;side++){
        const I l=side?n/5:180*n/1000, h=side?230*n/1000:n/5;
        I count=0,ans=0;
        #pragma omp parallel for schedule(dynamic) reduction(+:ans,count)
        for(I i=l;i<h;i++) for(I j=95*n/1000;j<150*n/1000;j++){
            const I g=4-side-(8*j>=n);
            // Four affine support tests, each rounded toward larger k.
            I k0=max({75*n/1000,(n-i-2*j+5)/6,(n-3*i-j+2)/3,
                      (5*n-8*(i+j)+26)/27,(2*n-5*i-2*j+8)/9});
            const I cap=min({(C/13)*(7*n+3*(i+j)),(C/17)*(11*n-6*(i+1)+6*j),
                             (C/14)*(8*n+3*i),(C/8)*5*n});
            for(I k=k0;k<min(j,110*n/1000);k++){
                const I b=i+j+3*k;
                if(C*(b+5)>=cap || b+5>=n-i-2*k-3) break;
                const I y=max({C*(b+5),(C/29)*(17*n+6*(k+1)),
                               (C/13)*(7*n+6*(j+1)),C*(n-2*(j+k))});
                const I level=min({cap,C*(n-i-2*k-3),(C/8)*(5*n-3*(j+1-k))});
                if(y>=level) continue;
                const I A=(W(F)*(y-C*b)+C*k-1)/(C*k);
                const I B=W(F)*(level-y)/(C*(k+1));
                assert(A>=0 && B>=0 && 2*(A+B)<F);
                const I value=W(g)*n*B*(F-2*A-B)/(W(7)*(i+1)*(j+1)*k*(k+1));
                if(value>0){ ans+=value; ++count; }
            }
        }
        cout<<n<<" "<<side<<" "<<count<<" "<<ans<<endl;
    }
}

// A second tally at N=1000. Sum over the slice parameter FIRST and
// enumerate all two-way splits as subsets with a distinguished last index.
// The input constants (weights and cap) are explicitly independent copies.
#include <iostream>
#include <cstdint>
#include <cassert>
#include <algorithm>
using namespace std;
using I=int64_t;
using Z=__int128;
constexpr I price=3238255534401LL, Q=1000000000000LL;
constexpr int N=1000;
constexpr int edges[]={155,180,200,250,261,277};
int w(int i){return 6-(upper_bound(edges,edges+6,i)-edges);}
int fact(int n){return n?n*fact(n-1):1;}
I power(I x,int n){I r=1;while(n--)r*=x;return r;}
int main(){
    for(int r:{4,5}){
        I total=0,single=0,number=0;
        #pragma omp parallel for reduction(+:number,total,single) schedule(dynamic)
        for(int i=125;i<250;++i){
            for(int u=1;u<r;++u){
                int volume=0;
                for(int j=0;j<u;j++)
                    volume+=(j%2?-1:1)*power(u-j,r-1)*fact(r)/fact(j)/fact(r-j);
                int k[5]={i};
                auto dfs=[&](auto self,int used,int left)->void{
                    if(used<r-1){
                        for(int t=k[used-1];t*(r-used)<=left;++t){
                            k[used]=t;self(self,used+1,left-t);
                        }
                        return;
                    }
                    k[r-1]=left;
                    assert(k[r-1]>=k[r-2]);
                    int a[5],loss=-7;
                    for(int j=0;j<r;++j){
                        a[j]=w(k[j]);
                        loss+=a[j];
                        for(int h=0;h<j;h++)if(a[h]+a[j]>7)loss-=a[h]+a[j]-7;
                    }
                    if(loss<=0)return;
                    number++;
                    Z den=7*fact(r-1);
                    for(int j=0;j<r;j++){
                        den*=r*k[j]+u;
                        den*=1+count(k,k+j,k[j]);
                    }
                    I best=60000,next=60000;
                    auto use=[&](int lo,int hi){
                        best=max<I>(best,min(40000+60*lo,100*(1000-hi)));
                        next=max<I>(next,min(52000+60*lo,75*(1000-hi)));
                    };
                    for(int mask=1;mask<(1<<(r-1));++mask){
                        int l=0,h=0,lc=0,hc=0;
                        for(int j=0;j<r;j++)if(mask>>j&1){
                            l+=k[j];h+=k[j]+1;
                        }else{
                            lc+=k[j];hc+=k[j]+1;
                        }
                        l=max(l,N-hc);h=min(h,N-lc);
                        use(l,h);use(N-h,N-l);
                    }
                    next=max(next,best);
                    Z x=5*next-300000,y=x+200000;
                    I bonus=(Z)200000*Q*x*x/(next*y*y);
                    I only=max<I>(0,price-((Z(200000)*Q-1)/best+1));
                    Z num=Z(volume)*N*power(r,r)*1000000*loss;
                    single+=num*only/den;
                    total+=num*max(only,bonus)/den;
                };
                dfs(dfs,1,N-u-i);
            }
        }
        cout<<r<<" "<<N<<" "<<price<<" "<<number<<" "<<single<<" "<<total<<endl;
    }
}
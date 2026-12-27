// Independent control using the v8 run-length enumeration, terminal and split tables.
// Compile with the include directory set to v8/switch.
#define main legacy_average_main
#include "average.cpp"
#undef main
#include "secondary.hpp"
int main(int argc,char**argv){
    if(argc!=4){
        cerr<<"usage: average TABLE SECTOR_FOLDER WEIGHTS\n";
        return 2;
    }
    read_weight(argv[3]);
    init(argv[1],argv[2]);
    prepare_terminal();
    audit::table();audit::readBands();audit::makePairs();audit::makeSingles();
    for(int r:{4,5}){
        I hits=0;
        Z plain=0,both=0,firstonly=0,mixed=0;
        #pragma omp parallel for schedule(dynamic) reduction(+:hits,plain,both,firstonly,mixed)
        for(int first=start_cut;first<250;++first){
          for(int j=1;j<r;++j){
            int t[5]={first};
            auto price=[&](int deficit){
                ++hits;
                int d=36000,ls[36],cnt=0,sub[36],ns=0;
                int sums[32]={};
                I chord=0;
                for(int mask=1;mask<(1<<r)-1;++mask){
                    int a=sums[mask]=sums[mask&(mask-1)]+t[__builtin_ctz(mask)];
                    int m=__builtin_popcount(mask);
                    int l=a+max(0,j-r+m),h=a+min(j,m);
                    d=max(d,min(Y-60*h,24000+36*l));
                    if(h<=400&&l>=120)sub[ns++]=l+400*(h-l-1);
                    if(h>END||l<MINSLOT)continue;
                    assert(l>=125&&h>l&&h-l<=2);
                    int kind=h-l==1?0:r==4?1:j==m?2:3;
                    ls[cnt++]=l+kind*END;
                    // Interpolate the direct price over this subset.
                    if(h>=360&&l<=390){
                        auto credit=[](int k)->I{
                            I z=min(60000-60*k,24000+36*k);
                            return cap-(2*Q*Y+z-1)/z;
                        };
                        I left=credit(l),right=credit(h);
                        I bot=r*(h-l),top=r*(a-l)+m*j;
                        assert(top>=0 && top<=bot);
                        if(left>right)top=bot-top;
                        I least=min(left,right),diff=abs(left-right);
                        if(least>=0)chord=max(chord,least+(I)((Z)diff*top*(start_cut+1-r+j)/((start_cut+1)*bot)));
                    }
                }
                assert(d<=37500);
                auto result=audit::evaluate(ls,cnt,sub,ns,d);
                I h=bonus(d,t,r);
                I direct=(2*Q*Y+d-1)/d;
                I oldcost=min(cap-h,direct);
                I upgraded=min({cap-h-result.original,direct,cap-chord});
                I firstcost=min({cap-h-result.first,direct,cap-chord});
                I mixedcost=min({cap-h-result.both,direct,cap-chord});
                assert(3*Q<=mixedcost&&mixedcost<=firstcost&&firstcost<=upgraded);
                assert(3*Q<=upgraded&&upgraded<=oldcost&&oldcost<=cap);
                Z den=Z(DEN)*fact(r-1);
                for(int i=0;i<r;++i){
                    den*=r*t[i]+j;
                    den*=1+count(t,t+i,t[i]);
                }
                int vol=r==4?(j==2?4:1):((j==2||j==3)?11:1);
                Z num=Z(deficit)*N*vol*(r==4?256:3125)*1000000;
                plain+=num*(cap-oldcost)/den;
                both+=num*(cap-upgraded)/den;
                firstonly+=num*(cap-firstcost)/den;
                mixed+=num*(cap-mixedcost)/den;
            };
            // Add a weight to a fixed prefix. The contribution is at
            // most DEN minus the largest previously selected weight.
            auto marginal=[&](int m,int x){
                int z=x;
                for(int i=0;i<m;++i)z-=max(0,W[t[i]]+x-DEN);
                return z;
            };
            auto rec=[&](auto self,int m,int left,int partial,int largest)->void {
                assert(m>=1 && m<=3 && m<=r-2 && 2*start_cut<=left && left<N);
                if(partial+(r-m)*(DEN-largest)<=0)return;
                int least=t[m-1];
                if(m<r-2){
                    for(int k=least;k*(r-m)<=left;++k){
                        t[m]=k;
                        self(self,m+1,left-k,partial+marginal(m,W[k]),max(largest,W[k]));
                    }
                    return;
                }
                // The last two weights and hence the full deficit
                // are constant throughout a run, before enforcing order.
                for(const PairRun &p:runs[left]){
                    if(p.hi<least)continue;
                    int deficit=partial+marginal(m,p.x)+marginal(m,p.y)-max(0,p.x+p.y-DEN);
                    if(deficit<=0)continue;
                    for(int k=max(least,p.lo);k<=p.hi;++k){
                        t[m]=k;
                        t[m+1]=left-k;
                        price(deficit);
                    }
                }
            };
            rec(rec,1,N-j-first,W[first]-DEN,W[first]);
          }
        }
        cout<<r<<" "<<hits<<" "<<decimal(plain)<<" "<<decimal(both)<<" "<<decimal(firstonly)<<" "<<decimal(mixed)<<endl;
    }
}

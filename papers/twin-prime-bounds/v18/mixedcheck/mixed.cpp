// Independent control using the v8 run-length enumeration, terminal and split tables.
// Compile with the include directory set to v8/switch.
#define main legacy_average_main
#include "average.cpp"
#undef main
#include "secondary.hpp"

namespace coverage {
using Span=pair<int,int>;
constexpr int start=40,last=208;
struct Cuts {
    Span choices[30];
    int n=0;
    void add(int l,int h){
        assert(n<30&&l>=120&&h>l&&h-l<=2);
        choices[n++]={l,h};
    }
    void generate(int* levels,bool check){
        sort(choices,choices+n);
        n=unique(choices,choices+n)-choices;
        assert(n&&choices[0].second<=251);
        for(int x=1;x<n;++x)assert(choices[x-1].second<=choices[x].second);
        for(int J:{604,609,614,619})lift(J,levels);
        if(!check)return;
        int ref[200]={};
        for(int J:{604,609,614,619}){
            int L=2*J-1000,S=1000-J,U=2*S/3,w=U-L;
            bool covered[400]={};
            for(int i=0;i<400;++i){
                bool ok=i<w||(L<=i&&i<U);
                for(int x=0;x<n&&!ok;x++){
                    auto [l,h]=choices[x];
                    if(h>S)continue;
                    ok=(h-w<=i&&i+1<=l-1)||(S-l-w<=i&&i+1<=S-h);
                }
                covered[i]=ok;
            }
            for(int t=40;t<200;++t){
                assert(3*t<J);
                bool ok=true;
                if(!covered[t])for(int s=0;s<=t;++s)
                    if(!covered[s]&&(!covered[t+s]||!covered[t+s+1])){ok=false;break;}
                if(ok)ref[t]=10*J;
            }
        }
        for(int t=0;t<200;++t)assert(ref[t]==levels[t]);
    }
    void lift(int J,int* h)const{
        const int L=2*J-1000,S=1000-J,U=2*S/3,w=U-L;
        const int stop=(J-1)/3;
        assert(stop<=last && stop>=start && w>0);
        // Merge the two monotone lists and the middle interval into
        // an ordered disjoint list of gaps, using only signed integers.
        int len=n;
        while(len>0 && choices[len-1].second>S)--len;
        assert(len>0);
        Span gaps[64];
        int g=0,cursor=w;
        auto mark=[&](int a,int b){
            if(a>b)return;
            if(a>cursor)gaps[g++]={cursor,a-1};
            cursor=max(cursor,b+1);
        };
        int first=0,third=len-1;
        bool middle=true;
        while(first<len || third>=0 || middle){
            const int i=first<len?choices[first].second-w:1000;
            const int j=third>=0?S-choices[third].first-w:1000;
            if(middle && L<=min(i,j)){
                mark(L,U-1);
                middle=false;
            }else if(i<=j){
                mark(i,choices[first].first-2);
                ++first;
            }else{
                mark(j,S-choices[third].second-1);
                --third;
            }
        }
        if(cursor<=2*stop+1)gaps[g++]={cursor,2*stop+1};
        assert(g<=62);
        // If s is in gap [a,b] and t+s or t+s+1 is in [c,d], the
        // bad t form exactly [max(a,c-1-b,floor(c/2)), d-a].
        // Process t only in unmarked slots. End at the first obstruction.
        int query=start;
        for(int i=0;i<g&&query<=stop;++i){
            auto [a,b]=gaps[i];
            if(b<query)continue;
            int hi=min(stop,a-1);
            while(query<=hi){
                h[query]=max(h[query],J*10);++query;
            }
            int end=min(b,stop);
            int rr=query;
            for(int v=0;v<g && rr<=end && gaps[v].first<=end;++v){
                const auto [s0,s1]=gaps[v];
                // Use disjoint intervals from this fixed s gap. The
                // first pass can skip a whole initial rejected segment.
                for(int z=0;z<g&&rr<=end;++z){
                    const auto [q0,q1]=gaps[z];
                    if(q1<rr+s0)continue;
                    if(q0>2*end+1 || q0>end+s1+1)break;
                    const int hi2=q1-s0;
                    const int lo2=max({s0,q0-1-s1,q0/2});
                    if(rr>=lo2 && rr<=hi2)rr=hi2+1;
                }
            }
            // Unresolved slots use a two-pointer intersection against
            // the sorted gaps without enumerating individual s.
            for(int t=rr;t<=end;++t)if(h[t]<J*10){
                int z=0;
                bool works=true;
                for(int v=0; v<g && gaps[v].first<=t;++v){
                    const auto [s0,s1]=gaps[v];
                    while(z<g&&gaps[z].second<t+s0)++z;
                    if(z==g)break;
                    if(gaps[z].first<=t+min(t,s1)+1){works=false;break;}
                }
                if(works)h[t]=J*10;
            }
            query=max(query,end+1);
        }
        while(query<=stop){h[query]=max(h[query],J*10);++query;}
    }
};
}
namespace audit {
struct PairEvaluation {Result legacy; I updated;};
PairEvaluation paired(int *ls,int cnt,int *sub,int ns,int d,const int* levels){
    alignas(64) int best[840]={};
    for(int a=0;a<cnt;a++){
        auto row=rows[ls[a]];
        #pragma omp simd
        for(int i=0;i<840;i++)best[i]=max(best[i],row[i]);
    }
    I base[210]={};
    for(int i=0;i<838;i++)base[pairOf[i]]+=10LL*best[i];
    alignas(64) I one[200],pair[210];
    copy(direct[d-36000],direct[d-36000]+200,one);
    copy(boundP,boundP+210,pair);
    for(int p=0;p<ns;p++){
        auto s=single[sub[p]],b=pairCost[sub[p]];
        #pragma omp simd
        for(int i=1;i<200;i++)one[i]=min(one[i],s[i]);
        #pragma omp simd
        for(int i=0;i<210;i++)pair[i]=min(pair[i],b[i]);
    }
    Result ans{};
    I updated=0;
    alignas(64) I improvedCharge[200];
    copy(one,one+200,improvedCharge);
    for(int z=40;z<200;z++)if(levels[z]){
        int h=levels[z]*6-36000;
        assert(h==240||h==540||h==840||h==1140);
        improvedCharge[z]=min(one[z],direct[h][z]);
    }
    int pos=0;
    for(int t=0;t<20;t++){
        I orig=0,upgrade=0;
        for(int u=0;u<=t;u++){
            orig+=base[pos];
            upgrade+=max(base[pos],boundP[pos]-pair[pos]);
            pos++;
        }
        I a=boundT[t]-accumulate(one+10*t,one+10*t+10,I(0));
        ans.original+=orig;
        ans.first+=max(orig,a);
        ans.both+=max(upgrade,a);
        I b=boundT[t]-accumulate(improvedCharge+10*t,improvedCharge+10*t+10,I(0));
        assert(b>=a);
        updated+=max(upgrade,b);
    }
    return {ans,updated};
}
}
struct Totals{
    I count=0,control=0,changes=0;
    Z old=0,fresh=0;
};
Totals groups[6][5][250];

int main(int argc,char**argv){
    if(argc!=4){
        cerr<<"usage: average TABLE SECTOR_FOLDER WEIGHTS\n";
        return 2;
    }
    read_weight(argv[3]);
    auto saved=cout.rdbuf(cerr.rdbuf());
    init(argv[1],argv[2]);
    cout.rdbuf(saved);
    assert(start_cut==120&&DEN==100000&&width==840&&cap==3231367129212LL);
    prepare_terminal();
    audit::table();audit::readBands();audit::makePairs();audit::makeSingles();
    for(int r:{4,5}){
        I hits=0;
        Z plain=0,both=0,firstonly=0,mixed=0;
        #pragma omp parallel for schedule(dynamic) reduction(+:hits,plain,both,firstonly,mixed)
        for(int first=start_cut;first<250;++first){
          for(int j=1;j<r;++j){
            int t[5]={first};
            Totals& part=groups[r][j][first];
            auto price=[&](int deficit){
                ++hits;
                int d=36000,ls[36],cnt=0,sub[36],ns=0;
                int sums[32]={};
                coverage::Cuts cover;
                I chord=0;
                for(int mask=1;mask<(1<<r)-1;++mask){
                    int a=sums[mask]=sums[mask&(mask-1)]+t[__builtin_ctz(mask)];
                    int m=__builtin_popcount(mask);
                    int l=a+max(0,j-r+m),h=a+min(j,m);
                    d=max(d,min(Y-60*h,24000+36*l));
                    cover.add(l,h);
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
                int levels[coverage::last+1]={};
                bool check=part.count%1024==0;
                cover.generate(levels,check);
                auto [result,updated]=audit::paired(ls,cnt,sub,ns,d,levels);
                assert(updated>=result.both);
                if(check){
                    auto original=audit::evaluate(ls,cnt,sub,ns,d);
                    assert(original.original==result.original&&original.first==result.first&&original.both==result.both);
                    part.control++;
                }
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
                Z before=num*(cap-mixedcost)/den;
                mixed+=before;
                I best=max({updated+h,cap-direct,chord});
                assert(best>=cap-mixedcost&&best<=cap-3*Q);
                Z after=num*best/den;
                assert(before<=after);
                ++part.count;part.old+=before;part.fresh+=after;
                part.changes+=after>before;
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
        I profiles=0,replays=0,changes=0;
        Z old=0,fresh=0;
        for(int j=1;j<r;++j)for(int f=start_cut;f<250;++f){
            auto g=groups[r][j][f];
            if(!g.count)continue;
            profiles+=g.count;old+=g.old;fresh+=g.fresh;
            replays+=g.control;changes+=g.changes;
            cout<<r<<" "<<j<<" "<<f<<" "<<g.count<<" "<<decimal(g.old)<<" "<<decimal(g.fresh)<<"\n";
        }
        cout.flush();
        assert(profiles==hits&&old==mixed&&old<=fresh);
        assert(hits==(r==4?1567829:7083081)&&mixed==(r==4?330061483622115LL:21503580428289LL));
        cerr<<r<<" "<<hits<<" "<<decimal(plain)<<" "<<decimal(both)<<" "<<decimal(firstonly)<<" "<<decimal(mixed)<<endl;
        cerr<<"Updated "<<r<<" "<<profiles<<" "<<decimal(fresh)<<" "<<decimal(fresh-old)
            <<" changed "<<changes<<" sampled "<<replays<<endl;
    }
}

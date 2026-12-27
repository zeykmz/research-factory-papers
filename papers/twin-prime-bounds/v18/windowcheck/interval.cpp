// A serial independent computation. The descending arm search follows
// v16/brief_cross. Gap differences avoid packed words and bit shifts.
#ifdef NDEBUG
#error "Enable assertions"
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <utility>
using namespace std;
using Money = int64_t;
using Big = __int128_t;
using Span = pair<int,int>;   // both endpoints included
constexpr int m=200000, limit=12*m;
constexpr int start=40, last=208, fine=100000;
constexpr Money one=1000000000000LL, cap=3333333333333LL;
constexpr int factorial[6]={1,1,2,6,24,120};
constexpr int volume[6][5]={{},{},{},{},{0,1,4,1},{0,1,11,11,1}};
int weights[1000], charge[641][641];
Money A[limit+1], B[limit+1], credit[last+1][1051];
Money number=0,controls=0,checked_levels=0,changes=0;
Money upwards(Money x, Money y){
    assert(x>=0&&y>0);
    return (x+y-1)/y;
}
Money term(int h,int t){
    // h in units of 1/10000. The left endpoint contributes a lower
    // bound, the right contributes an upper bound to subtract.
    const int left=upwards(Money(h)*m,10*t), right=Money(h)*m/(10*t+10);
    const Money lo=(left>limit ? B[limit] : A[left])-25;
    const Money hi=A[min(right,limit)]+25;
    assert(lo>0&&hi>0);
    return max<Money>(0,lo*1000/t-upwards(hi*1000,t+1));
}
void setup(){
    int unit,u,h;
    assert(cin>>unit && unit==fine);
    int prev=0,old=unit;
    while(cin>>u>>h){
        assert(prev<u&&u<=1000&&0<=h&&h<=old);
        fill(weights+prev,weights+u,old);
        prev=u;
        old=h;
    }
    assert(prev==1000&&old==0);
    for(int i=120;i<=640;++i)for(int j=120;j<=640;++j)
        charge[i][j]=max(0,weights[i]+weights[j]-fine);
    // Integrated delay with separate unweighted prefix sums. Subtract
    // the earlier endpoint and add the later one exactly once.
    Big sumA=0,sumB=0;
    for(int i=m;i<=limit;++i){
        const int d=i-m;
        if(i>=2*m){
            B[i]=(sumA*2+A[d]-A[m])/(2*i);
            sumA+=A[d];
        }
        Big sa=Big(4)*one*m;
        if(i>=3*m){
            sa+=sumB*2+B[d]-B[2*m];
            sumB+=B[d];
        }
        A[i]=sa/(2*i);
        assert(A[i]>=0 && A[i]<=2*one && B[i]>=0 && B[i]<=2*one);
    }
    for(int t=start;t<=last;++t)
        for(int h=5200;h<=6250;++h) credit[t][h-5200]=term(h,t);
    cerr<<"delay endpoints "<<A[limit]<<" "<<B[limit]<<'\n';
}
struct Cuts{
    Span choices[30];
    int n=0, direct=6000;
    void insert(int lo,int hi){
        assert(lo>=120&&hi>lo&&hi<=lo+2&&n<30);
        direct=max(direct,min(10000-10*hi,4000+6*lo));
        choices[n++]={lo,hi};
    }
    void initial(int* result){
        sort(choices,choices+n);
        n=unique(choices,choices+n)-choices;
        assert(n>0 && choices[0].second<=251);
        for(int z=1;z<n;++z)assert(choices[z].second>=choices[z-1].second);
        int flank=0;
        for(int t=last;t>=start;--t){
            while(flank<n&&choices[flank].first+t<374)++flank;
            int value=5000+5*t;
            if(direct!=6000)value=max(value,direct);
            if(flank>0)value=max(value,4000+6*(choices[flank-1].first+t));
            if(flank<n)value=max(value,9990-10*(choices[flank].second+t));
            assert(5200<=value&&value<=6250);
            result[t]=value;
        }
    }
    // Independently test all admissible slot inequalities and all s<=t.
    void verify(const int* results,Money old){
        Money baseline=25*(A[limit]+25);
        const int levels[]={599,604,609,614,619};
        int check[last+1];
        for(int t=start;t<=last;++t){
            int h=5000+5*t;
            if(direct>6000)h=max(h,direct);
            for(int k=0;k<n;++k)
                h=max(h,min(9990-10*(choices[k].second+t),4000+6*(choices[k].first+t)));
            check[t]=h;
            baseline-=term(h,t);
        }
        assert(max<Money>(0,cap-baseline)==old);
        for(int J:levels){
            int S=1000-J,L=2*J-1000,U=2*S/3,w=U-L;
            bool hit[2*last+2];
            for(int p=0;p<=2*last+1;++p){
                hit[p]=p+1<=w||(p>=L&&p+1<=U);
                for(int k=0;k<n;++k){
                    auto [l,h]=choices[k];
                    if(h>S)continue;
                    if(h-p<=w&&l-p>=2)hit[p]=true;
                    if(S-l-p<=w&&S-h-p>=1)hit[p]=true;
                }
            }
            for(int t=start;t<=last;++t){
                if(3*t>=J)continue;
                bool ok=true;
                if(!hit[t])for(int s=0;s<=t;++s)
                    if(!hit[s]&&(!hit[t+s]||!hit[t+s+1])){ok=false;break;}
                if(ok)check[t]=max(check[t],J*10);
                ++checked_levels;
            }
        }
        for(int t=start;t<=last;++t)assert(check[t]==results[t]);
        ++controls;
    }
    void lift(int J,int* h)const{
        if(direct>6000 && direct>=J*10)return;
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

struct Row{
    Money count=0,hits=0;
    Big regular=0,whole=0,together=0;
    void report(int r,int j,int a)const{
        assert(regular>=0 && whole>=0 && together>=regular && together>=whole && together<=INT64_MAX);
        cout<<r<<' '<<j<<' '<<a<<' '<<count<<' '<<hits<<' '<<Money(regular)<<' '<<Money(whole)<<' '<<Money(together)<<'\n';
    }
};
template<int r>
struct Profile{
    int k[r],j;
    Row row;
    void evaluate(int z){
        Cuts c;
        for(int a=0;a<r;++a)for(int b=a;b<r;++b){
            // Every nonempty proper subset of four or five labels
            // is a singleton, pair or its complement.
            const int size=1+(b!=a),v=k[a]+(b!=a?k[b]:0);
            const int lo=v+max(0,size+j-r),hi=v+min(size,j);
            c.insert(lo,hi);
            c.insert(1000-hi,1000-lo);
        }
        int h[last+1];
        c.initial(h);
        auto bill=[&](){
            Money b=25*(A[limit]+25);
            for(int t=start;t<=last;++t)b-=credit[t][h[t]-5200];
            assert(b>2*one&&b<5*one);
            return max<Money>(0,cap-b);
        };
        Money old=bill();
        ++number;
        for(int J:{599,604,609,614,619})c.lift(J,h);
        if(row.count<1||number%991==0)c.verify(h,old);
        Money fresh=bill();
        Money direct=max<Money>(0,cap-upwards(20000*one,c.direct));
        auto best=max({old,direct,fresh});
        ++row.count;
        row.hits+=best>0;
        changes+=fresh>max(old,direct);
        const int power=r==4?256:3125;
        Big top=Big(z)*volume[r][j]*power*1000000000;
        Big bottom=Big(fine)*factorial[r-1];
        for(int p=0;p<r;++p)bottom*=r*k[p]+j;
        for(int p=1,q=0;p<=r;++p){
            if(p==r || k[p]!=k[q]){bottom*=factorial[p-q];q=p;}
        }
        row.regular+=old*top/bottom;
        row.whole+=direct*top/bottom;
        row.together+=best*top/bottom;
    }
    template<int p>
    void append(int residual,int cost){
        const int hi=residual/(r-p);
        const int lo=p==r-1?residual:k[p-1];
        if(hi<k[p-1])return;
        for(int a=hi;a>=lo;--a){
            int next=cost+weights[a];
            for(int i=0;i<p;++i)next-=charge[k[i]][a];
            k[p]=a;
            if constexpr(p+1==r){
                if(next>0)evaluate(next);
            }else append<p+1>(residual-a,next);
        }
    }
    void run(int step){
        for(j=1;j<r;++j){
            for(k[0]=120;r*k[0]<1000;k[0]+=step){
                row={};
                append<1>(1000-j-k[0],weights[k[0]]-fine);
                if(row.count)row.report(r,j,k[0]);
            }
        }
        cerr<<"r "<<r<<" cumulative profiles "<<number<<" improved "<<changes<<" controls "<<controls<<" levels "<<checked_levels<<'\n';
    }
};
int main(int argc,char**argv){
    const int step=argc==1?1:atoi(argv[1]);
    assert(step>0);
    setup();
    Profile<4>{}.run(step);
    Profile<5>{}.run(step);
    if(step==1)assert(number==8650910);
}

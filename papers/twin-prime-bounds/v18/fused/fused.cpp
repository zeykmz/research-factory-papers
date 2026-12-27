// Fifth and fourth section fusion. The included components are from
// v8/switch/average.cpp, v13/switch/secondary.hpp and integral.hpp,
// v18/mixedcheck/mixed.cpp and v17/prices/reference.cpp.
// The active entry point and the independent traversal are in the final block.
#include <cstdio>
#include <cstdlib>
#include <limits>

// Lower credits against the v4 uniform price for a rational step weight.
// Uses the unchanged regional table format and costs of v4/switch/average.cpp.
// Compile with GCC -O3 -std=c++17 -fopenmp. Assertions are required.
#ifdef NDEBUG
#error "Build with assertions enabled"
#endif
#include <cstdint>
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
#include <fstream>
#include <cassert>
#include <string>
#include <numeric>
using namespace std;
using I=int64_t;
using Z=__int128;
constexpr int bins=20*20*13, span=2*bins, N=1000;
constexpr I Q=1000000000000LL;
constexpr I B=3211533703347000000LL,C=54116282346118231LL;
constexpr int MINSLOT=125, END=400;
int fact(int n){return n==0?1:n*fact(n-1);}
I cap=0;
I parent[span];
alignas(64) I raw[2*END][span];
alignas(64) int rows[4*END+1][span];
int width, start_cut;
void init(const char* file,const char* folder){
    ifstream in(file,ios::binary);
    in.read((char*)raw,2*END*span*sizeof(I));
    assert(in&&in.peek()==EOF);
    I overall=0;
    for(int j=3;j<=7;++j){
        ifstream s(string(folder)+"/sector"+to_string(j)+".log");
        int n,idx;I expected=0;
        s>>idx>>n>>expected;
        assert(s&&idx==j&&n==(j==3?10000:j==4?3600:j==5?1600:j==6?800:600));
        int a,b,c;I v,total=0;
        while(s>>a>>b>>c>>v){
            assert(a>=b&&a<20&&b>=c&&c>=0&&c<13&&v>0&&v<C);
            parent[13*(20*a+b)+c+(j==3?bins:0)]+=v;
            total+=v;
        }
        assert(s.eof()&&total==expected);
        overall+=total;
    }
    assert(overall>0&&overall<C);
    cap=(B+C+1-overall+999999)/1000000;
    width=0;
    for(int i=0;i<span;++i){
        bool live=false;
        I x[END]={};
        for(int m=MINSLOT;m<END;++m){
            assert(raw[m][i]>=0&&raw[m][i]<C);
            x[m]=max<I>(0,raw[m][i]-parent[i]);
            live|=(x[m]>0);
        }
        if(!live)continue;
        auto store=[&](int n,I v){
            rows[n][width]=min<I>(2000000000,v/10000000);
        };
        for(int m=MINSLOT;m<END;++m){
            store(m,x[m]);
            if(m+1==END)continue;
            I a=x[m],b=x[m+1],floor=min(a,b),diff=abs(a-b);
            // Jensen on the guaranteed common part. Use a uniform density
            // lower factor on the extra, chosen by the side of the split.
            const int h=start_cut+1;
            store(m+END,floor+(Z)diff*(h-2)/(2*h));
            store(m+2*END,floor+(Z)diff*(h-3)*(a>b?8:3)/(h*11));
            store(m+3*END,floor+(Z)diff*(h-3)*(a>b?3:8)/(h*11));
        }
        ++width;
    }
    for(int j=0;j<4*END;++j)
        fill(rows[j]+width,rows[j]+span,0);
    width=(width+7)/8*8;
    cout<<"base savings "<<overall<<" upper cap "<<cap<<" columns "<<width<<endl;
}
// Fallback values and any slots together give a disjoint total at every depth.
I improve(int a[],int n){
    I sum=0;
    for(int i=n;i<n+3;++i)a[i]=4*END;
    const int *p=rows[a[0]],*q=rows[a[1]],*r=rows[a[2]],*s=rows[a[3]];
    if(n<=4){
        #pragma omp simd reduction(+:sum)
        for(int i=0;i<width;++i)
            sum+=max(max(p[i],q[i]),max(r[i],s[i]));
    }else if(n<=8){
        const int *t=rows[a[4]],*u=rows[a[5]],*v=rows[a[6]],*w=rows[a[7]];
        #pragma omp simd reduction(+:sum)
        for(int i=0;i<width;++i)
            sum+=max(max(max(p[i],q[i]),max(r[i],s[i])),max(max(t[i],u[i]),max(v[i],w[i])));
    }else{
        alignas(64) int work[span];
        copy(p,p+width,work);
        for(int j=1;j<n;++j){
            auto t=rows[a[j]];
            #pragma omp simd
            for(int i=0;i<width;++i)work[i]=max(work[i],t[i]);
        }
        sum=accumulate(work,work+width,I(0));
    }
    assert(sum>=0&&sum<C/10000000);
    return sum;
}
constexpr int Y=60000;
I ordinate(I h,I t){
    if(h<=3*t)return 0;
    I s=h-3*t,w=h-t;
    return (Z)4*Q*t*s*(3*w*w+s*s)/((Z)3*w*w*w*w);
}
// Table of the terminal rebates for all attainable integer levels.
constexpr int low=36000, high=37500, slabs=50;
alignas(64) static int single[200][slabs];
alignas(64) static I rebate[slabs][high-low+1];
void prepare_terminal(){
    for(int i=0;i<slabs;++i){
        const int y=12000+10*i;
        for(int k=125;k<200;++k){
            int n=60*k;
            single[k][i]=min(Y-n-60-y-10,24000+3*(n+y)/5);
            assert(single[k][i]<=high);
        }
        for(int h=low;h<=high;++h){
            if(h<=3*y)continue;
            I upper=min(h,3*(y+10));
            I v=ordinate(h,y)+ordinate(h,y+10);
            rebate[i][h-low]=(Z)Y*v*(upper-3*y)/(2*y*upper);
        }
    }
}
I bonus(int d,const int k[],int r){
    alignas(64) int best[slabs];
    fill(best,best+slabs,d);
    for(int j=0;j<r && k[j]<200;++j){
        const int *p=single[k[j]];
        #pragma omp simd
        for(int i=0;i<slabs;++i)best[i]=max(best[i],p[i]);
    }
    I b=0;
    for(int i=0;i<slabs;++i)b+=rebate[i][best[i]-low];
    return b;
}

// Weight array indexed by the left end of a thousandth interval.
int DEN, W[N];
struct PairRun { int lo, hi, x, y; };  // lo and hi inclusive
vector<PairRun> runs[N];
void read_weight(const char* name){
    ifstream in(name);
    int a,w;
    in>>DEN>>a>>w;
    assert(in && DEN>=1 && DEN<=100000 && (a==120||a==125));
    start_cut=a;
    while(a<N){
        int b,v;
        in>>b>>v;
        assert(in && a<b && b<=N && 0<=w && w<=DEN);
        fill(W+a,W+b,w);
        a=b;
        w=v;
    }
    assert(w==0);
    in>>ws;
    assert(in.eof());
    for(int sum=2*start_cut;sum<N;++sum){
        auto &v=runs[sum];
        for(int k=start_cut;2*k<=sum;++k){
            int x=W[k], y=W[sum-k];
            if(v.empty()||v.back().x!=x||v.back().y!=y)
                v.push_back({k,k,x,y});
            else v.back().hi=k;
        }
    }
}
string decimal(Z n){
    assert(n>=0);
    string s;
    do {s.push_back(char('0'+n%10));n/=10;} while(n);
    reverse(s.begin(),s.end());
    return s;
}


// Independent calculation of the new upper estimates with denominator 10^12.
// Uses the I, Z, raw, parent and width declarations in v8/switch/average.cpp.
namespace audit {
constexpr int mesh=200000, limit=12*mesh;
constexpr I unit=10000000000000LL;
I upper[limit+1],lower[limit+1],shape[limit+1];
I boundT[20],boundP[210];
I single[800][200],direct[1501][200],pairCost[800][210];
int pairOf[840];

I up(Z a,Z b){ return a>0?(a+b-1)/b:a/b; }

void table(){
    Z sf=0,sF=0;
    for(int t=mesh;t<=limit;t++){
        if(t<=3*mesh)upper[t]=(2*unit*mesh)/t;
        else{
            upper[t]=(4*Z(unit)*mesh+2*sf+lower[t-mesh])/(2*t);
            sf+=lower[t-mesh];
        }
        if(t>2*mesh){
            lower[t]=(upper[mesh]+2*sF+upper[t-mesh])/(2*t);
            sF+=upper[t-mesh];
        }
        shape[t]=1000000000;
        if(t>3*mesh){
            I d=upper[t]-lower[t-mesh]+22;
            shape[t]=min<I>(shape[t],up(Z(d)*t*1000000000,2*Z(mesh)*unit));
        }
    }
    assert(upper[limit]==5614594835671LL&&lower[limit]==upper[limit]);
}

I antiderivative(int h,int t,int sign){
    // h/60000 divided by t/5000 equals h/(12t).
    I a=I(h)*mesh,b=12*t,k=a/b;
    if(k>=limit)return sign>0?up(Z(upper[limit]+11)*5000,t):Z(lower[limit]-11)*5000/t;
    assert(k>=mesh);
    I mid=upper[k]-up(Z(upper[k]-upper[k+1])*(a-k*b),b);
    return sign>0?up(Z(mid+12)*5000,t):Z(mid-200)*5000/t;
}

// Alternative evaluation by integer heights at t=s/120000.
// T(t)=(1+t)/2; U(t)=.4+.0006*l+.6*t; V(t)=1-.001*b-t.
// On this grid: U=T at 120000-720*l, V=T at 40000-80*b,
// U=V at 45000-75*b-45*l. Integrate each gap separately.
I evalit(int h,int s,int y,int sign){
    // Here y / 1200000=J(t), h/60000=J(0), y/(10*s) is the ordinate.
    assert(h>0&&s>0&&y>=10*s);
    if(y<=30*s)return sign==1?up(2*unit*60000,h):2*unit*60000/h;
    I p=I(y)*mesh,q=10*s,i=p/q,t=p-i*q;
    I val;
    if(i>=limit)val=sign==1?upper[limit]+11:lower[limit]-11;
    else{
        I u=upper[i]-up(Z(upper[i]-upper[i+1])*t,q);
        val=sign==1?u+12:u-200;
    }
    return sign==1?up(Z(val)*y*6000,Z(h)*s):Z(val)*y*6000/(Z(h)*s);
}
I improved(int z,int k,int w,int D){
    int a=120*z,b=120*(z+1);
    // y values in units 1/1200000
    I largest=evalit(37500,a,750000,1)-evalit(37500,b,750000,-1);
    int left=a;
    while(left<b){
        int right=b;
        if(w){
          for(int meet:{120000-720*k,40000-80*(k+w),45000-75*(k+w)-45*k})
             if(left<meet&&meet<right)right=meet;
        }
        int start=600000+5*left,end=600000+5*right,h=30000;
        if(D){
           h=D;
           start=end=D*20;
        }
        if(w){
           int rise=480000+720*k,fall=1200000-1200*(k+w);
           start=max(start,min(rise+6*left,fall-10*left));
           end=max(end,min(rise+6*right,fall-10*right));
           I x=I(start)*right-I(end)*left;
           assert(x%(20*(right-left))==0);
           h=x/(20*(right-left));
        }
        largest-=evalit(h,left,start,-1)-evalit(h,right,end,1);
        left=right;
    }
    assert(largest>=0);
    return up(largest,10);
}

void makeSingles(){
    for(int z=1;z<200;z++){
        auto integral=[&](int h,int k,int w){
            I res=0;
            for(int a=5*z+5;a>5*z;a--){
                int j=std::max(h,30000+6*(a-1));
                if(w){
                    int left=24000+36*(5*k+a-1)/5;
                    int right=60000-12*(5*k+5*w+a);
                    j=max(j,min(left,right));
                }
                I start=antiderivative(37500,a-1,1)-antiderivative(j,a-1,-1);
                I end=antiderivative(37500,a,-1)-antiderivative(j,a,1);
                assert(start>=end);
                res+=start-end;
            }
            return up(res,10);
        };
        for(int p=120;p<400;p++)for(int w=1;w<=2;w++)single[p+(w-1)*400][z]=min(integral(0,p,w),improved(z,p,w,0));
        direct[0][z]=min(integral(0,0,0),improved(z,0,0,0));
        for(int j=1;j<=1500;j++)direct[j][z]=min(integral(36000+j,0,0),improved(z,0,0,36000+j));
    }
}

I ordinate(int a,int b,bool maximum){
    if(a>=12*b) return maximum?upper[limit]+11:lower[limit]-11;
    if(a<=3*b){
        I f=2*unit*b;
        return maximum?up(f,a):f/a;
    }
    I z=I(a)*mesh;
    I v=z/b, r=z-v*b;
    I value=upper[v]-up(Z(upper[v]-upper[v+1])*r,b);
    return maximum?value+12:value-200;
}
void makePairs(){
    constexpr int n=4000;
    auto T=[](int a){return min(5*(n+a),10*n-15*a);};
    #pragma omp parallel for schedule(dynamic)
    for(int k=120;k<400;k++){
        for(int w=1;w<=2;w++){
            I *price=pairCost[k+(w-1)*400];
            for(int j=4;j<800;j++)for(int i=j;i<800;i++){
                // Enumerate the four masks including the empty selection.
                int base=max(T(i),min(T(i+j),T(i+j+2)));
                for(int mask=0;mask<4;mask++){
                    int low=4*k+((mask&1)?i:0)+((mask&2)?j:0);
                    int high=low+4*w+(mask&1)+(mask>>1);
                    base=max(base,min(10*(n-high),4*n+6*low));
                }
                int residual=base-10*(i+j+2);
                int full=25000-10*(i+j+2);
                int idx=clamp<int>(I(mesh)*residual/(10*(j+1)),mesh,limit);
                int band=(i/40)*(i/40+1)/2+j/40;
                Z num=Z(80000000000LL)*(full-residual)*shape[idx];
                Z den=Z(residual)*full*i*j*(i==j?2:1);
                I lo=ordinate(residual,10*(j+1),true);
                I hi=ordinate(full,10*(j+1),false);
                assert(lo>=hi);
                I exact=up(Z(lo-hi)*400000,Z(i)*j*(j+1)*(1+(i==j)));
                price[band]+=min(up(num,den),exact);
            }
            for(int q=0;q<210;q++)price[q]=up(price[q],1000);
        }
    }
}

void readBands(){
    ifstream in("bands.txt");string header;getline(in,header);
    for(int i=0;i<210;i++){
        int t,u;I c;in>>t>>u>>c;
        assert(in&&t*(t+1)/2+u==i);
        boundP[i]=c;
    }
    int live=0;
    for(int i=0;i<span;i++){
        int id=i%bins/13,t=id/20,u=id%20;
        if(u>t){assert(parent[i]==0);continue;}
        int pos=t*(t+1)/2+u;
        boundP[pos]-=parent[i];
        for(int k=125;k<400;k++)if(raw[k][i]>parent[i]){
            pairOf[live++]=pos;
            break;
        }
    }
    assert(live==838&&width==840);
    for(int t=0;t<20;t++){
        for(int u=0;u<=t;u++){
            auto &b=boundP[t*(t+1)/2+u];assert(b>=0);
            boundT[t]+=b;b/=1000000;
        }
        boundT[t]/=1000000;
    }
}
struct Result{I original, first, both;};

Result evaluate(int *ls,int cnt,int *sub,int ns,int d){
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
    }
    return ans;
}
}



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

namespace tail {
// Second traversal for the chord continuation trials. The input is v9/weights.txt.
// Choose unchanged placements (0), or relaxed placements (1).
#ifdef NDEBUG
#error enable assertions
#endif
using std::max;
using std::min;
using I=std::int64_t;
using Z=__int128;
using Levels=std::array<std::uint16_t,165>;
constexpr I S=1000000000000LL, M=200000;
constexpr I Cap=3231367129212LL;
constexpr int N=60000;
constexpr int U=100000;

int weight[1000]{};
I F[12*M+1]{},f[12*M+1]{};
struct Rates{
    I low[165],high[165];
};
Rates rates[1501];
Levels children[2][401],both;
I fee[1501][50],charge[1501][50],terminal[1501][50];
I vertex[401];

I up(Z x,I y){
    return static_cast<I>((x+y-1)/y);
}
I price(int n){
    return Cap-up(2*S*N,n);
}
int d(int k){
    return min(60*(1000-k),24000+36*k);
}

void setup(){
    int last=0,v,at,newvalue;
    assert(std::scanf("%d",&v)==1 && v==U);
    while(std::scanf("%d %d",&at,&newvalue)==2){
        assert(last<at && at<=1000 && 0<=newvalue && newvalue<=v);
        for(int i=last;i<at;i++)weight[i]=v;
        last=at;
        v=newvalue;
    }
    assert(last==1000 && v==0);
    for(int i=0;i<=400;i++)vertex[i]=price(d(i));
    Z a=4*Z(S)*M,b=0;
    for(int j=M;j<=12*M;j++){
        if(j>3*M)a+=f[j-M-1]+f[j-M];
        if(j>2*M)b+=F[j-M-1]+F[j-M];
        F[j]=a/(2*j);
        f[j]=b/(2*j);
    }
    for(int idx=0;idx<=1500;idx++){
        int H=36000+idx;
        for(int y=0;y<165;y++){
            I q=y+35;
            I rem=H-60*(q+200);
            if(q>=107){
                I den=rem*(q+1);
                rates[idx].low[y]=1200*S/den;
                rates[idx].high[y]=up(1200*S,den);
            }else{
                I x=rem*M/(60*q), z=up(rem*M,60*q);
                assert(x>=M && z<=12*M);
                rates[idx].low[y]=(10*F[z]-250)/((q+1)*(q+1));
                rates[idx].high[y]=up(10*F[x]+250,(q+1)*(q+1));
            }
        }
        for(int s=0;s<50;s++){
            I left=12000+10*s,right=left+10;
            I l=max<I>(0,3*left-H),r=max<I>(0,3*right-H);
            I x=(H-right)*(36000-2*right);
            fee[idx][s]=up(Z(1200)*S*r,x);
            charge[idx][s]=up(Z(S)*N*(r-l)*(r+l),3*left*x);
            if(H>3*left){
                auto value=[&](I t){
                    return Z(S)*4*t*max<I>(H-3*t,0)/((H-t)*(H-t));
                };
                I end=min<I>(H,3*right);
                auto g=value(left)+value(right);
                terminal[idx][s]=g*(end-3*left)*N/(2*left*end);
            }
        }
    }
}

template<bool Relaxed> void fill_options(){
    for(int y=0;y<165;y++){
        int q=35+y;
        int level=min(30000+(12000+60*q)/2,60000-3*(12500+60*(q+1))/2);
        both[y]=(Relaxed?level>36000:level>=36300)?level:0;
        for(int u=120;u<=400;u++)for(int w=1;w<=2;w++){
            int a=u+q,b=a+w+1;
            int h=min(d(a),d(b));
            bool fit=h>=36300;
            if constexpr(Relaxed)fit=h>36000 && max(60*u,h-60*b)>=12500;
            children[w-1][u][y]=fit?h:0;
        }
    }
}

I eulerian(int n,int j){
    I result=0,sign=1;
    for(int i=0;i<j;i++){
        I x=1;
        for(int k=1;k<n;k++)x*=j-i;
        result+=sign*x;
        sign=-sign*(n-i)/(i+1);
    }
    return result;
}
I factorial(int n){
    I value=1;
    while(n>0)value*=n--;
    return value;
}
struct Record{
    I all=0,used=0,part=0,whole=0;
};
struct Bid{
    I old=0;
    int top=37500;
    void consider(int a,int width,int r,int j,int m,int sum){
        int b=a+width;
        I start=vertex[a],end=vertex[b];
        I c=min(start,end);
        if(a>390 || b<360 || c<0)return;
        I right=m*j+r*(sum-a),length=r*width;
        I w=121-r+j;
        I linear=start*(length-right)+end*right;
        I value=(linear*w+c*length*(121-w))/(121*length);
        int summit=d(a);
        for(int t=a+1;t<=b;t++)summit=max(summit,d(t));
        if(value>old || (value==old && summit<top)){
            top=summit;
            old=value;
        }
    }
};
struct Improvement{
    I first=0,rest=0;
    void add(bool full,I val){
        if(full)first+=val;
        else rest+=val;
    }
};
struct Charges{
    I small,large,tail;
    I price(int i,int root,bool yes)const{
        int at=root-36000;
        I x=large+(yes?tail:0);
        I A=12000+10*i;
        I legacy=max<I>(0,(small+x-fee[at][i])*1000/(A+10));
        Z initial=19080,shifted=initial-30-10*i;
        Z raw=x*(initial*initial*399+shifted*shifted);
        I g=small+I(raw/(399*shifted*shifted));
        return max(legacy,1000*g/(A+5)-charge[at][i]);
    }
};
Charges evaluate(const I* child,int level){
    auto val=rates[level-36000].low;
    I x=0,y=0,z=0;
    for(int k=0;k<72;k++)x+=max<I>(val[k]-child[k],0);
    for(int k=72;k<160;k++)y+=max<I>(val[k]-child[k],0);
    for(int k=160;k<165;k++)z+=max<I>(val[k]-child[k],0);
    return {x,y,z};
}
}
// Start of the new traversal and the per-section accounting checks.
static_assert(tail::S==Q && tail::N==Y && tail::U==100000);
struct Account {
    Z old=0,current=0,increment=0,fused=0;
    Z carry=0,lift=0,excess=0;
    Z alt=0,prior=0,pure=0,fees=0;
    I count=0,positive=0,extra=0,active=0,used=0,needed=0,improved=0;
};
struct Factor {
    Z num,den;
    I operator()(I price)const{
        assert(price>=0 && price<3*Q);
        Z a=num*price/den;
        assert(a>=0 && a<=numeric_limits<I>::max());
        return I(a);
    }
};
ofstream trace;
template<int R> void section(const array<int,R>& k,int j,Account& acc){
    int net=-DEN;
    for(int i=0;i<R;i++){
        int w=W[k[i]];
        net+=w;
        for(int z=0;z<i;z++)net-=max(w+W[k[z]]-DEN,0);
    }
    if(net<=0)return;
    assert(net<=400000);
    Z denom=DEN*tail::factorial(R-1);
    Z num=Z(1000000000)*net*tail::eulerian(R,j);
    int run=1;
    for(int i=0;i<R;i++){
        num*=R;
        if(i>0)run=k[i]==k[i-1]?run+1:1;
        denom*=run*(R*k[i]+j);
    }
    Factor amount{num,denom};
    // Sets valid for P and P' use all proper subsets. The terminal child
    // and the .600 fallback use only the one- and two-label options.
    coverage::Cuts cover;
    int slots[32],singles[32],ns=0,nr=0;
    int directlevel=36000;
    tail::Levels best=tail::both;
    tail::Bid bid;
    bool permit=false;
    for(int mask=(1<<R)-2;mask>0;--mask){
        int size=0,total=0;
        for(int i=0;i<R;++i)if(mask&(1<<i)){++size;total+=k[i];}
        int lo=total+max(0,j+size-R),hi=total+min(size,j);
        int w=hi-lo;
        assert(w>=1 && w<=2);
        cover.add(lo,hi);
        int d=min(tail::d(lo),tail::d(hi));
        if(hi<=400){
            singles[ns++]=lo+400*(w-1);
            if(lo>=125){
                int band=(w==1?0:(R==4?1:(size==j?2:3)));
                slots[nr++]=lo+END*band;
                directlevel=max(directlevel,d);
                bid.consider(lo,w,R,j,size,total);
            }else assert(d<=36000);
        }else assert(d<=36000);
        if(size>2)continue;
        if(hi<=180 || (lo>=209 && hi<=390))permit=true;
        if(lo>400)continue;
        const auto& other=tail::children[w-1][lo];
        for(int q=0;q<165;q++)best[q]=max(best[q],other[q]);
    }
    assert(directlevel>=36000&&directlevel<=37500);
    int levels[coverage::last+1]={};
    bool audit_now=acc.count%1024==0;
    cover.generate(levels,audit_now);
    auto [base,better]=audit::paired(slots,nr,singles,ns,directlevel,levels);
    if(audit_now){
        auto before=audit::evaluate(slots,nr,singles,ns,directlevel);
        assert(before.both==base.both);
    }
    assert(0<=base.both && base.both<=better);
    I oldbonus=bonus(directlevel,k.data(),R);
    I directcredit=max<I>(0,tail::price(directlevel));
    I line=bid.old;
    I before=max({base.both+oldbonus,directcredit,line});
    I replaced=max({better+oldbonus,directcredit,line});

    // First compute J and T without consulting the continuation prices.
    int J[50];
    I T=0;
    for(int band=0;band<50;band++){
        int a=12000+10*band;
        int here=max((Y+a)/2,directlevel);
        for(int label:k){
            if(label<125 || label>=200)continue;
            int u=60*label+a;
            int trial=min(Y-u-70,24000+3*u/5);
            here=max(here,trial);
        }
        assert(36000<=here&&here<=37500);
        J[band]=here;
        T+=tail::terminal[here-36000][band];
    }
    I baseline=max(directcredit,T);
    bool need_safe=line>baseline;
    I costs[165];
    for(int q=0;q<165;q++){
        int h=best[q];
        assert(!h || (h>36000 && h<=37500));
        costs[q]=(h?tail::rates[h-36000].high[q]:100*Q);
    }
    int cached=0;
    tail::Charges last{},peak{};
    bool known=false;
    I G=0,safe=0,active=0,active_safe=0;
    for(int b=0;b<50;b++){
        int h=J[b];
        bool full=h>=3*(12010+10*b);
        if(!full && !permit)continue;
        if(h!=cached){
            cached=h;
            last=tail::evaluate(costs,h);
        }
        I inc=last.price(b,h,full);
        I sec=inc;
        if(need_safe && h<bid.top){
            if(!known){
                peak=tail::evaluate(costs,bid.top);
                known=true;
            }
            // Left price at U. Penalty and permitted bands remain those at J.
            sec=peak.price(b,h,full);
        }
        assert(inc>=sec&&sec>=0);
        G+=inc;safe+=sec;
        if(full){active+=inc;active_safe+=sec;}
    }
    I oldterm=max(safe,G-max<I>(0,line-baseline));
    I oldactive=max(active_safe,active-max<I>(0,line-baseline));
    assert(oldterm==max(baseline+G,line+safe)-max(baseline,line));
    I whole=max(max(better+oldbonus,baseline)+G,line+safe);
    I missing=max<I>(0,replaced+oldterm-whole);
    assert(missing==0);
    I x=amount(replaced),y=amount(oldterm),f=amount(whole);
    I stdcarry=amount(replaced+oldterm)-x-y;
    I altcarry=f-x-amount(whole-replaced);
    I add=f-amount(replaced+oldterm);
    assert((stdcarry==0||stdcarry==1) && (altcarry==0||altcarry==1) && add>=0);
    ++acc.count;
    acc.old+=amount(before);
    acc.current+=x;
    acc.increment+=y;
    acc.fused+=f;
    acc.carry+=stdcarry;
    acc.lift+=add;
    acc.excess+=missing;
    acc.alt+=altcarry;
    acc.prior+=amount(before+oldterm)-amount(before)-y;
    acc.pure+=amount(whole-replaced-oldterm);
    acc.positive+=oldterm>0;
    acc.active+=amount(oldactive);
    acc.used+=G>0;
    acc.needed+=need_safe;
    acc.improved+=whole>replaced+oldterm;
    acc.extra+=add>0;
    acc.fees+=G-safe;
    if(audit_now || (R==4 && j==1 && k[0]==120 && k[1]==245 && k[2]==280 && k[3]==354)
       || (add>0 && acc.extra==1)){
        trace<<R<<' '<<j;
        for(int a:k)trace<<' '<<a;
        trace<<' '<<net<<' '<<decimal(num)<<' '<<decimal(denom)<<' '<<directlevel<<' '<<permit
             <<' '<<base.both<<' '<<better<<' '<<oldbonus<<' '<<directcredit<<' '<<line
             <<' '<<bid.top<<' '<<T<<' '<<G<<' '<<safe<<' '<<oldterm<<' '<<whole<<' '<<x
             <<' '<<y<<' '<<f<<' '<<stdcarry<<' '<<add<<'\n';
    }
}

template<int R> void go(ostream& detail,int cutoff){
    Z total=0;
    I profiles=0;
    for(int j=1;j<R;++j){
        for(int first=120;first<=cutoff && R*first<=1000-j;++first){
            Account a;
            array<int,R> k{};
            k[0]=first;
            // Exhaust sorted tuples using only sum and order constraints.
            auto walk=[&](auto self,int i,int left)->void{
                if(i==R-1){
                    assert(left>=k[i-1] && left<1000);
                    k[i]=left;
                    section<R>(k,j,a);
                    return;
                }
                for(int p=left/(R-i);p>=k[i-1];--p){
                    k[i]=p;
                    self(self,i+1,left-p);
                }
            };
            walk(walk,1,1000-j-first);
            if(!a.count)continue;
            assert(a.fused==a.current+a.increment+a.lift+a.carry);
            auto key=[&](ostream& out)->ostream&{return out<<R<<' '<<j<<' '<<first<<' '<<a.count;};
            key(cout)<<' '<<decimal(a.old)<<' '<<decimal(a.current)<<' '<<decimal(a.increment)
                     <<' '<<decimal(a.fused)<<' '<<decimal(a.carry)<<' '<<decimal(a.lift)
                     <<' '<<decimal(a.excess)<<'\n';
            key(detail)<<' '<<a.positive<<' '<<a.active<<' '<<decimal(a.increment)
                       <<' '<<decimal(a.alt)<<' '<<decimal(a.prior)<<' '<<decimal(a.pure)
                       <<' '<<a.used<<' '<<a.needed<<' '<<a.improved<<' '<<a.extra<<' '<<decimal(a.fees)<<'\n';
            total+=a.fused;
            profiles+=a.count;
        }
        cout.flush();detail.flush();trace.flush();
        cerr<<"r "<<R<<" j "<<j<<" running "<<profiles<<" "<<decimal(total)<<endl;
    }
    if(cutoff>=249)assert(profiles==(R==4?1567829:7083081));
}

int main(int argc,char** argv){
    assert(argc==6 || argc==7);
    int cutoff=argc==7?atoi(argv[6]):249;
    assert(cutoff>=120 && cutoff<=249);
    read_weight(argv[3]);
    auto saved=cout.rdbuf(cerr.rdbuf());
    init(argv[1],argv[2]);
    cout.rdbuf(saved);
    assert(width==840 && cap==tail::Cap && start_cut==120 && DEN==tail::U);
    prepare_terminal();
    audit::table();audit::readBands();audit::makePairs();audit::makeSingles();
    assert(freopen(argv[3],"r",stdin));
    tail::setup();tail::fill_options<true>();
    for(int i=start_cut;i<N;i++)assert(W[i]==tail::weight[i]);
    ofstream detail(argv[4]);
    trace.open(argv[5]);
    assert(detail&&trace);
    go<4>(detail,cutoff);go<5>(detail,cutoff);
    assert(detail&&trace&&cout);
    return 0;
}

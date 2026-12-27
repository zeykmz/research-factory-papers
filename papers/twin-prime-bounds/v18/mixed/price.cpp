// Mixed first-, second- and third-step estimates. Original positive-profile
// enumeration and baseline comparisons follow v9/switch/independent.cpp.
// Inputs are the slot table, sector directory and weights file.
#ifdef NDEBUG
#error Assertions required
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
using I=long long;
using Z=__int128;
constexpr I IQ=1000000000000LL;
constexpr int nsec=10400;
I parent[nsec],raw[400][nsec],cap;
int used;
alignas(64) int rates[4][400][nsec];
I terminal[1501][50],credit[401];
int lone[200][50];
#include "levels.hpp"
#include "../window/add.inc"
struct Totals{
    I count=0,old=0,now=0;
};
Totals bucket[6][5][250];
I ceiling(I a,I b){return a/b+(a%b!=0);}
void load(const string& file,const string& base){
    I grand=0;
    for(int k=7;k>=3;k--){
        ifstream src(base+"/sector"+to_string(k)+".log");
        int ordinal,n,t,u,v;
        I val,head,subtotal=0;
        src>>ordinal>>n>>head;
        assert(ordinal==k);
        while(src>>t>>u>>v>>val){
            int pos=((k==3?400:0)+20*t+u)*13+v;
            assert(pos>=0&&pos<nsec);
            charged[t][u]+=val;oldg[t]+=val; subtotal+=val;parent[pos]+=val;
        }
        assert(subtotal==head);
        grand+=subtotal;
    }
    assert(grand==34282856481134504LL);
    cap=ceiling(3211533703347000001LL+54116282346118231LL-grand,1000000);
    ifstream in(file,ios::binary);
    in.read((char*)raw,sizeof(raw));
    assert(in);
    for(int it=0;it<20;it++){
        startband[it]=used;
        for(int u=0;u<20;u++){
            edge[it][u]=used;
            for(int inactive=0;inactive<=1;inactive++)for(int v=0;v<13;v++){
                int i=(400*inactive+20*it+u)*13+v;
                bool found=false;
                for(int k=125;k<400;k++)found|=raw[k][i]>parent[i];
                if(!found)continue;
                for(int k=125;k<400;k++){
                    I a=max<I>(0,raw[k][i]-parent[i]),b=k==399?0:max<I>(0,raw[k+1][i]-parent[i]);
                    for(int kind=0;kind<4;kind++){
                        int left[]={1,119,944,354},right[]={0,119,354,944},den[]={1,242,1331,1331};
                        // Integral split excesses, in common units of 10^-18.
                        Z top=Z(den[kind])*min(a,b)+Z(left[kind])*max<I>(0,a-b)+Z(right[kind])*max<I>(0,b-a);
                        rates[kind][k][used]=min<Z>(2000000000,top/(10000000LL*den[kind]));
                    }
                }
                used++;
            }
        }
        edge[it][20]=used;
    }
    startband[20]=used;
    assert(used==838);
    int padded=(used+7)/8*8;
    assert(padded==840);
    cerr<<"base savings "<<grand<<" upper cap "<<cap<<" columns "<<padded<<"\n";
}
void prices(){
    for(int i=0;i<=400;i++){
        I d=min(5000-5*i,2000+3*i);
        credit[i]=cap-ceiling(2*IQ*5000,d);
    }
    for(int s=0;s<50;s++){
        I lower=12000+10*s;
        for(int i=125;i<200;i++)
            lone[i][s]=min(60000-60*(i+1)-int(lower)-10,24000+36*i+int(lower)*3/5);
        for(I level=36000;level<=37500;level++){
            if(level<=3*lower)continue;
            I upper=min(3*(lower+10),level);
            auto point=[&](I k)->I{
                if(3*k>=level)return 0;
                Z x=level-3*k,y=level-k;
                return 4*IQ*k*x*(3*y*y+x*x)/(3*y*y*y*y);
            };
            I height=point(lower)+point(lower+10);
            terminal[level-36000][s]=(Z(30000)*height*(upper-3*lower))/(upper*lower);
        }
    }
}
using Tuple=array<int,5>;
struct Job{Tuple idx;int delta;};
vector<int> cuts,weights;
int den;
void collect(vector<Job>& jobs,int r,Tuple &idx,int at,int start,int sum,int high){
    assert((r==4||r==5)&&at>=0&&at<=r);
    if(at==r){
        if(high<=1000)return;
        int z=-den;
        for(int a=0;a<r;a++){
            z+=weights[idx[a]];
            for(int b=a+1;b<r;b++)z-=max(0,weights[idx[a]]+weights[idx[b]]-den);
        }
        if(z>0)jobs.push_back({idx,z});
        return;
    }
    for(int a=start;a<int(weights.size());a++){
        if(sum+(r-at)*cuts[a]>=1000)break;
        idx[at]=a;
        collect(jobs,r,idx,at+1,a,sum+cuts[a],high+cuts[a+1]);
    }
}
struct Sum {
    I count=0,control=0,total=0,mixed=0,firstonly=0;
    I choices0[3]={},money0[3]={},wrong=0;
    void add(int r,int j,const Tuple &k,int delta){
        alignas(64) int best[848]={};
        int guaranteed=36000, lows[32],highs[32],slots=0;
        I line=0;const I* choices[40];const I* pairs[40];int nc=0;
        for(int mask=(1<<r)-2;mask>=1;--mask){
            int a=0,m=0;
            for(int b=0;b<r;b++)if(mask&(1<<b)){a+=k[b];m++;}
            int low=a+j-min(j,r-m), high=a+min(m,j);
            if(high<=400){lows[slots]=low;highs[slots++]=high;}
            if(high<=400&&low>=120){choices[nc]=firstU[high-low-1][low];pairs[nc]=pairprice[high-low-1][low];nc++;}
            if(high>400||low<125)continue;
            int wt=(low+1==high?0:r==4?1:(m==j?2:3));
            const int *piece=rates[wt][low];
            #pragma omp simd
            for(int s=0;s<used;s++)best[s]=max(best[s],piece[s]);
            guaranteed=max(guaranteed,min(60000-60*high,24000+36*low));
            if(min(credit[low],credit[high])>=0 && high>=360 && low<=390){
                int length=(high-low)*r;
                int toRight=(high-a)*r-j*m, toLeft=length-toRight;
                I common=min(credit[low],credit[high]);
                Z excess=Z(credit[low]-common)*toRight + Z(credit[high]-common)*toLeft;
                I extra=excess*(121+j-r)/(121*length);
                line=max(line,common+extra);
            }
        }
        I region=accumulate(best,best+used,I(0))*10;
        I terminal_total=0;
        for(int s=0;s<50;s++){
            int peak=guaranteed;
            for(int b=0;b<r;b++)if(k[b]>=125&&k[b]<200)
                peak=max(peak,lone[k[b]][s]);
            terminal_total+=terminal[peak-36000][s];
        }
        I direct=cap-ceiling(2*IQ*60000,guaranteed);
        I plain=max(terminal_total,direct);
        I selected=max({region+terminal_total,direct,line});
        
        // Compute the new stopping level independently of all earlier choices.
        int level[209]={};
        widen<619>(level,lows,highs,slots);
        widen<614>(level,lows,highs,slots);
        widen<609>(level,lows,highs,slots);
        widen<604>(level,lows,highs,slots);
        I uplift=0, first_gain=0,extra=0;
        for(int t=0;t<20;t++) {
            I oldband=accumulate(best+startband[t],best+startband[t+1],I(0))*10;
            I cost=0,changed=0;
            for(int z=max(1,t*10);z<(t+1)*10;z++){
                I u=firstD[guaranteed-36000][z];
                for(int j=0;j<nc;j++)u=min(u,choices[j][z]);
                cost+=u;
                if(level[z]){
                    assert(z>=40&&level[z]>36000&&level[z]<37500);
                    u=min(u,firstD[level[z]-36000][z]);
                }
                changed+=u;
            }
            I amt=perband[t]-cost;
            first_gain+=max<I>(0,amt-oldband);
            I fg=0;
            for(int u=0;u<=t;u++){
                int id=t*(t+1)/2+u;
                I oldsum=accumulate(best+edge[t][u],best+edge[t][u+1],I(0))*10;
                I bestcost=pairCap[id];
                for(int ix=0;ix<nc;ix++)bestcost=min(bestcost,pairs[ix][id]);
                fg+=max(oldsum,pairCap[id]-bestcost);
            }
            amt=max(amt,fg);
            assert(amt>=oldband && changed<=cost);
            extra+=max<I>(0,perband[t]-changed-amt);
            uplift+=amt-oldband;
        }
        I alternative=max(selected,region+terminal_total+uplift);
        int volume=j==1||j==r-1?1:r==5?11:4;
        Z numerator=Z(delta)*volume*1000000000;
        Z denominator=Z(den)*(r==5?24:6);
        int run=1;
        for(int b=0;b<r;b++){
            if(b&&k[b]==k[b-1])run++;else run=1;
            denominator*=run*(r*k[b]+j);
            numerator*=r;
        }
        I revised=max(alternative,region+terminal_total+uplift+extra);
        assert(0<=alternative&&alternative<=revised&&revised<=cap);
        I before=numerator*alternative/denominator, after=numerator*revised/denominator;
        mixed+=before;
        assert(k[0]>=120 && k[0]<250 && after>=before && before>=0);
        auto& row=bucket[r][j][k[0]];
        #pragma omp atomic update
        row.count++;
        #pragma omp atomic update
        row.old+=before;
        #pragma omp atomic update
        row.now+=after;
        firstonly+=numerator*max(selected,region+terminal_total+first_gain)/denominator;
        // Negative control. This sum of competing methods is never used as a bound.
        wrong+=numerator*(region+terminal_total+max({I(0),line,direct}))/denominator;
        int chosen=selected==region+terminal_total?0:selected==direct?1:2;
        choices0[chosen]++;money0[chosen]+=numerator*selected/denominator;
        control+=numerator*plain/denominator;
        total+=numerator*selected/denominator;
        count++;
    }
    void expand(int r,const Job& job,Tuple &k,int at,int residual){
        assert((r==4||r==5)&& at>=0&&at<r&&at<5);
        int id=job.idx[at],lo=cuts[id],hi=cuts[id+1]-1;
        if(at)lo=max(lo,k[at-1]);
        if(at==r-1){
            for(int x=max(lo,residual-r+1);x<=min(hi,residual-1);x++){
                k[at]=x;add(r,residual-x,k,job.delta);
            }
            return;
        }
        for(int x=lo;x<=hi;x++){
            k[at]=x;expand(r,job,k,at+1,residual-x);
        }
    }
};
int main(int argc,char **argv){
    if(argc!=4)return 2;
    ifstream w(argv[3]);w>>den;
    int t,z;
    while(w>>t>>z){cuts.push_back(t);weights.push_back(z);}
    assert(den==100000&&cuts.front()==120&&cuts.back()==1000);
    weights.pop_back();
    load(argv[1],argv[2]);
    prices();setup();pair_setup();
    for(int r:{4,5}){
        vector<Job> jobs;
        Tuple idx{};
        collect(jobs,r,idx,0,0,0,0);
        assert(jobs.size()==size_t(r==4?29560:45796));
        I c=0,x=0,y=0,z=0,m=0;
        I count[3]={},savings[3]={},wrong=0;
        #pragma omp parallel for schedule(dynamic,10) reduction(+:c,x,y,z,m,wrong,count[:3],savings[:3])
        for(int i=0;i<int(jobs.size());i++){
            Tuple k{};
            Sum a;
            a.expand(r,jobs[i],k,0,1000);
            c+=a.count;x+=a.control;y+=a.total;z+=a.firstonly;m+=a.mixed;
            wrong+=a.wrong;
            for(int b=0;b<3;b++){count[b]+=a.choices0[b];savings[b]+=a.money0[b];}
        }
        cerr<<r<<" "<<c<<" "<<x<<" "<<y<<" "<<z<<" "<<m<<endl;
        assert(x<=y&&y<=z&&z<=m);
        assert(c==count[0]+count[1]+count[2]);
        assert(y==savings[0]+savings[1]+savings[2]);
        cerr<<r;
        for(int b=0;b<3;b++)cerr<<" "<<count[b]<<" "<<savings[b];
        cerr<<" "<<wrong<<"\n";
    }
    for(int r:{4,5})for(int j=1;j<r;j++)for(int i=120;i<250;i++){
        auto row=bucket[r][j][i];
        if(row.count)cout<<r<<" "<<j<<" "<<i<<" "<<row.count<<" "<<row.old<<" "<<row.now<<"\n";
    }
}

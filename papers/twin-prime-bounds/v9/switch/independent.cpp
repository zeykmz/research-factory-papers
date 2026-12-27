// Exact independent calculation of updated switched credits from v4 sector and slot data.
// Compile with -O3 -std=c++17 -fopenmp. Inputs: raw slot file, sector directory, weights.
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
using I=int64_t;
using Z=__int128;
constexpr I IQ=1000000000000LL;
constexpr int nsec=10400;
I parent[nsec],raw[400][nsec],cap;
int used;
alignas(64) int rates[4][400][nsec];
I terminal[1501][50],credit[401];
int lone[200][50];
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
            subtotal+=val;parent[pos]+=val;
        }
        assert(subtotal==head);
        grand+=subtotal;
    }
    assert(grand==34160887102368123LL);
    cap=ceiling(3211533703347000001LL+54116282346118231LL-grand,1000000);
    ifstream in(file,ios::binary);
    in.read((char*)raw,sizeof(raw));
    assert(in);
    for(int i=nsec-1;i>=0;i--){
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
    assert(used==838);int padded=(used+7)/8*8;assert(padded==840);
    cout<<"base savings "<<grand<<" upper cap "<<cap<<" columns "<<padded<<"\n";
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
    I count=0,control=0,total=0;
    void add(int r,int j,const Tuple &k,int delta){
        alignas(64) int best[848]={};
        int guaranteed=36000;
        I line=0;
        for(int mask=(1<<r)-2;mask>=1;--mask){
            int a=0,m=0;
            for(int b=0;b<r;b++)if(mask&(1<<b)){a+=k[b];m++;}
            int low=a+j-min(j,r-m), high=a+min(m,j);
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
        int volume=j==1||j==r-1?1:r==5?11:4;
        Z numerator=Z(delta)*volume*1000000000;
        Z denominator=Z(den)*(r==5?24:6);
        int run=1;
        for(int b=0;b<r;b++){
            if(b&&k[b]==k[b-1])run++;else run=1;
            denominator*=run*(r*k[b]+j);
            numerator*=r;
        }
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
    prices();
    for(int r:{4,5}){
        vector<Job> jobs;
        Tuple idx{};
        collect(jobs,r,idx,0,0,0,0);
        bool original=cuts.at(cuts.size()-2)==280;
        assert(jobs.size()==size_t(original?(r==4?4595:14004):(r==4?29560:45796)));
        I c=0,x=0,y=0;
        #pragma omp parallel for schedule(dynamic,10) reduction(+:c,x,y)
        for(int i=0;i<int(jobs.size());i++){
            Tuple k{};
            Sum a;
            a.expand(r,jobs[i],k,0,1000);
            c+=a.count;x+=a.control;y+=a.total;
        }
        cout<<r<<" "<<c<<" "<<x<<" "<<y<<endl;
    }
}

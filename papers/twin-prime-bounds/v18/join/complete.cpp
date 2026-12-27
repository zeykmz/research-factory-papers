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
namespace later{
    struct Components{long long inc,raw,safe,aux,direct,chord;int d;};
using Z=__int128;
using I=long long;
constexpr I B=1000000000000LL, cap=3231367129212LL, U=10000000000LL;
constexpr int Y=60000, M=100000;
int W[1000];
I ceilq(I x,I y){assert(y>0&&x>=0);return x/y+(x%y!=0);}
struct Cost{
  int price[165];
};
Cost leftSide[1501],upperChild[2][1000],block;
I penalty[50][1501],meanpen[50][1501],basic[50][1501];
int viaT[1000][50];
void prepare(const char* path){
    ifstream in(path);int a,b,c=0,d;
    assert(in>>d&&d==M);
    while(in>>a>>b){
        assert(c<a&&a<=1000&&b>=0&&b<=d);
        while(c<a)W[c++]=d;
        d=b;
    }
    assert(c==1000&&d==0);
    constexpr int mesh=200000;
    static I tab[12*mesh+1],small[12*mesh+1];
    Z x=4*Z(B)*mesh,y=0;
    for(int i=mesh;i<=12*mesh;i++){
        if(i>3*mesh)x+=small[i-mesh]+small[i-mesh-1];
        if(i>2*mesh)y+=tab[i-mesh]+tab[i-mesh-1];
        tab[i]=x/(2*i);small[i]=y/(2*i);
    }
    for(int q=35;q<200;q++){
        auto cost=[&](int h,bool upper)->int{
            if(upper && h<=36000)return 2000000000;
            assert(36000<=h&&h<=37500);
            I amount;
            if(q>=107){
                I den=(h-12000-60*q)*(q+1);
                amount=upper?ceilq(2*U*Y,den):2*U*Y/den;
            }else{
                I num=I(h-12000-60*q)*mesh, den=(q+1)*(q+1);
                int i=upper?num/(60*q):ceilq(num,60*q);
                assert(i>=mesh && i<=12*mesh);
                amount=upper?ceilq((tab[i]+25)*10,den):(tab[i]-25)*10/den;
                amount-=4800000000000LL/den;
            }
            assert(amount>0&&amount<2000000000);
            return (int)amount;
        };
        for(int h=36000;h<=37500;h++)
            leftSide[h-36000].price[q-35]=cost(h,false);
        block.price[q-35]=cost(min(30000+(12000+60*q)/2,Y-3*(12500+60*(q+1))/2),true);
        for(int k=0;k<1000;k++)for(int m=1;m<=2;m++){
            int K=min(Y-60*(k+q+m+1),24000+36*(k+q));
            if(K<36300&&k<209&&K-60*(k+m+q+1)<12500)K=0;
            upperChild[m-1][k].price[q-35]=cost(K,true);
        }
    }
    for(int s=0;s<50;s++){
        int a=12000+10*s,b=a+10;
        for(int k=125;k<200;k++)
            viaT[k][s]=min(Y-60*(k+1)-b,24000+36*k+3*a/5);
        for(int h=36000;h<=37500;h++){
            auto sq=[](I x)->I{return x>0?x*x:0;};
            Z num=Z(B)*Y*(sq(3*b-h)-sq(3*a-h));
            I den=3*I(a)*(h-b)*(36000-2*b);
            meanpen[s][h-36000]=(num+den-1)/den;
            if(h>3*a){
                auto point=[&](int i)->I{
                    return 4*Z(B)*i*max(0,h-3*i)/(I(h-i)*(h-i));
                };
                I end=min(h,3*b);
                basic[s][h-36000]=Z(point(a)+point(b))*30000*(end-3*a)/(end*a);
            }
            if(h<3*b)penalty[s][h-36000]=ceilq(2*U*Y*(3*b-h),I(h-b)*(36000-2*b));
        }
    }
}
void add(I& a,Z x){
    assert(a>=0&&x>=0&&x<=INT64_MAX-a);
    a+=static_cast<I>(x);
}
struct Data{
    I profiles=0,paid=0,active=0,full=0;

};
Data rows[6][5][251];
struct Task{
    int r,j,k[5];
    Components emit(){
        Data& out=rows[r][j][k[0]];
        (void)out;
        int H[50],D=36000,peak=36000;
        bool tail=false;
        I chord=0;
        auto d=[](int x){return min(Y-60*x,24000+36*x);};
        auto saving=[](int h){return cap-ceilq(2*B*Y,h);};
        const Cost* eligible[16];int m=0;
        for(int mask=1;mask<(1<<r)-1;mask++){
            int sum=0,size=0;
            for(int p=0;p<r;p++)if(mask>>p&1){sum+=k[p];++size;}
            int lo=sum+max(0,j-r+size),hi=sum+min(size,j);
            if(size<=2&&lo<=362){assert(m<16&&hi-lo>=1&&hi-lo<=2);eligible[m++]=&upperChild[hi-lo-1][lo];}
            if(size<=2&&lo>=209&&hi<=390)tail=true;
            if(lo>=125&&hi<=400&&lo<=390&&hi>=360){
                I l=saving(d(lo)),h=saving(d(hi)),cm=min(l,h);
                if(cm>=0){
                    I width=(hi-lo)*r,right=(hi-sum)*r-j*size;
                    I price=cm+((l-cm)*right+(h-cm)*(width-right))*(121+j-r)/(121*width);
                    int L=lo<=375&&hi>=375?37500:max(d(lo),d(hi));
                    if(chord<price||(chord==price&&peak>L))chord=price,peak=L;
                }
            }
            if(lo>=125&&hi<=400)D=max(D,min(Y-60*hi,24000+36*lo));
        }
        I whole=max(I(0),saving(D));
        fill(H,H+50,D);
        Cost child=block;
        for(int l=0;l<m;l++){
            const int* u=eligible[l]->price;
            #pragma omp simd
            for(int q=0;q<165;q++)child.price[q]=min(child.price[q],u[q]);
        }
        for(int p=0;p<r;p++){
            int x=k[p];
            if(x<=179||(x>=209&&x<390))tail=true;
            if(x>=125&&x<200)for(int s=0;s<50;s++)H[s]=max(H[s],viaT[x][s]);

        }
        I old=0;
        for(int i=0;i<50;i++){
            H[i]=max(H[i],36000+5*i);
            old+=basic[i][H[i]-36000];
        }
        auto collect=[&](int second){
            int prev=0;
            I low=0,high=0,extra=0,all=0,partial=0;
            for(int i=0;i<50;i++){
                int a=12000+10*i,b=a+10,h=H[i],u=max(h,second);
                if(h<3*b&&!tail)continue;
                if(u!=prev){
                    auto addpart=[&](int l,int r){
                        I total=0;
                        const int* left=leftSide[u-36000].price;
                        #pragma omp simd reduction(+:total)
                        for(int q=l;q<r;q++)total+=max(0,left[q]-child.price[q]);
                        return total;
                    };
                    low=addpart(0,72);high=addpart(72,160);extra=addpart(160,165);
                    prev=u;
                }
                I y=high+(h>=3*b?extra:0);
                I d=19080-10*i-30;
                I e=low+Z(y)*(399LL*19080*19080+d*d)/(399*d*d);
                I g=max(I(0),2000*e/(a+b)-meanpen[i][h-36000]);
                I other=(low+y-penalty[i][h-36000])*1000/b;
                g=max(g,other);
                all+=g;
                if(h>=3*b)partial+=g;
            }
            return pair<I,I>(all,partial);
        };
        auto [surplus,main]=collect(36000);
        I basicGain=surplus,robustGain=surplus; I loss=chord-max(old,whole);
        if(loss>0){
            auto [guard,active]=collect(peak);
            robustGain=guard; surplus=max(guard,surplus-loss);
            main=max(active,main-loss);
        }
        return {surplus,basicGain,robustGain,old,whole,chord,D};
    }
};
}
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
    I count=0,old=0,now=0,increment=0,fused=0,rounding=0,loss=0,absorbed=0;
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
        later::Task z;
        z.j=j; z.r=r;
        for(int m=0;m<r;m++)z.k[m]=k[m];
        auto v=z.emit();
        assert(v.d==guaranteed && max<I>(0,direct)==v.direct && v.chord==line);
        assert(0<=v.safe && v.safe<=v.inc && v.inc<=v.raw);
        I S=region+terminal_total+uplift;
        I H=max({S+extra,v.aux,v.direct});
        I joint=max(H+v.raw,line+v.safe);
        assert(joint>=revised+v.inc && joint<=cap);
        I terminalCredit=numerator*v.inc/denominator;
        I separate=numerator*(revised+v.inc)/denominator;
        I fused=numerator*joint/denominator;
        I rounding=separate-after-terminalCredit;
        I gap=fused-separate;
        I absorbed=extra-(revised-alternative);
        assert(rounding==0||rounding==1);
        assert(gap>=0 && absorbed>=0);
        auto& row=bucket[r][j][k[0]];
        #pragma omp atomic update
        row.count++;
        #pragma omp atomic update
        row.old+=before;
        #pragma omp atomic update
        row.now+=after;
        #pragma omp atomic update
        row.increment+=terminalCredit;
        #pragma omp atomic update
        row.fused+=fused;
        #pragma omp atomic update
        row.rounding+=rounding;
        #pragma omp atomic update
        row.loss+=gap;
        #pragma omp atomic update
        row.absorbed+=(absorbed>0);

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
    load(argv[1],argv[2]);later::prepare(argv[3]);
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
        if(row.count)cout<<r<<" "<<j<<" "<<i<<" "<<row.count<<" "<<row.old<<" "<<row.now<<" "<<row.increment<<" "<<row.fused<<" "<<row.rounding<<" "<<row.loss<<" "<<row.absorbed<<"\n";
    }
}

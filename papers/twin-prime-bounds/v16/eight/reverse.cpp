// Independent eighth-term sum. Complement indices are the set bits.
#include <array>
#include <algorithm>
#include <iostream>
#include <fstream>
#include <cassert>
#include <cstdlib>
#include <cstdint>
#include <string>
#include <vector>
#ifdef NDEBUG
#error use assertions
#endif
using namespace std;
using Big=__int128;
using i64=long long;
constexpr int M=200000, Last=12*M, maxA=208;
constexpr Big one=Big(1)<<68;
constexpr i64 scale=1000000000000LL;
i64 upper[Last+1],lower_ord[Last+1];
int w[maxA],n,mn,cap,card[128];
bool exclude[maxA][maxA][maxA];
struct Complement {int sum,low,high;};
int T(int a){return 4*min(n+a,2*n-3*a);}
int clipped(int a,int b){return min(cap,4*min(n+b,2*n-3*a));}
struct Work{
    int at[7],G;
    Complement list[128]{};
    // list c contains exactly the entries selected as the complement by c.
    Big sum=0;
    i64 paid=0;
    void finish(int s, int P, int before, Big mass, int den){
        const int stop=at[6]-1;
        int val[maxA];
        fill(val+1,val+stop+1,before);
        for(int c=127;c>=0;--c){
            auto z=list[c];
            int room=8*(n-z.high);
            if(room<=P)continue;
            int a=s-z.sum;
            int lo=max(1,(P-4*(n+a))/4+1);
            int base=8*n-12*(a+8-card[c]);
            int hi=min(stop,(base-P-1)/12);
            // The final min filters out an endpoint admitted by truncating signed division.
            for(int t=hi;t>=lo;--t)val[t]=max(val[t],min(room,min(base-12*t,4*(n+a+t))));
        }
        for(int t=stop;t>=1;--t){
            if(val[t]<=P)continue;
            i64 num=i64(P-8*s)*M;
            int left=int((num-1)/(8*t)+1-M);
            assert(left>=M);
            if(left>=Last)break;
            int right=min<i64>(Last,left+i64(val[t]-P)*M/(8*(t+1)));
            i64 q=upper[left]-upper[right]-50;
            if(q<=0)continue;
            Big raw=(mass/den)*(10*n)*q/(t+1)/t;
            assert(raw>=0 && sum<(Big(1)<<125)-raw);
            sum+=raw;
            ++paid;
        }
    }
    // Retain the complement level for each subset once, when its last member is appended.
    template<int J> void rec(int s,int P,int active,int before,Big mass,int ties,int run){
        constexpr int bit=1<<(J-1);
        int high=J<=2?at[J-1]:at[J-2];
        if(J==3)high=min(high,3*n/25-1);
        for(int k=high;k>=(J<=2?high:mn);--k){
            if(8*(s+k+7+(9-J)*mn+2)>=cap)continue;
            if(J%2 && J>=3 && 8*(s+3*k+J+2)>=cap)continue;
            at[J-1]=k;
            if(J==3 && exclude[at[0]][at[1]][k])continue;
            int next=P, height=active, delayed=before;
            if(J==3){
                next=max({clipped(at[0],at[0]+1),clipped(s,s+2),clipped(s+k,s+k+3),min(cap-3*k,8*n-16*at[1])});
                height=max({T(at[0]+1),T(s+2),T(s+k+3),min(cap-3*k-3,8*n-16*at[1]-16)});
            }
            for(int c=bit-1;c>=0 && next<cap-8;--c){
                Complement z=list[c];
                list[c+bit]={z.sum+k,max(z.low,z.sum+2*k),max(z.high,z.sum+card[c]+2*k+2)};
                int a=s+k-z.sum,b=a+J-card[c];
                delayed=max(delayed,min(8*(n-z.high),4*min(n+a,2*n-3*b)));
                if(J<3||c==bit-1||(J==3&&c==0)||(J==4&&(c==3||c==0)))continue;
                if(8*(a+z.low)<T(a))next=max(next,min(clipped(a,b),8*(n-z.low)));
                if(8*(b+z.high)<T(b))height=max(height,T(b));
            }
            if(next>=cap-8)continue;
            if(J>=3 && J%2 && height<=8*(s+3*k+J+2))continue;
            int len=J>1&&k==at[J-2]?run+1:1;
            Big next_mass=(mass*2)/(2*k+1);
            if constexpr(J==7)finish(s+k,next,delayed,next_mass,ties*len);
            else rec<J+1>(s+k,next,height,delayed,next_mass,ties*len,len);
        }
    }
    i64 row(int i,int j){
        at[0]=i;at[1]=j;G=w[i]+w[j]-100000;
        if(G>0)rec<1>(0,0,0,0,one*G,1,0);
        assert((sum>>68)<INT64_MAX);
        return sum>>68;
    }
};
int main(int argc,char** argv){
    assert(argc==4 || argc==8);
    n=atoi(argv[1]);assert(n==200||n==400||n==600||n==800);
    mn=n/50;cap=5*n;
    ifstream inp(argv[2]),sel(argv[3]);assert(inp&&sel);
    int value,k,u;
    inp>>value;assert(value==100000);
    int begin=0;
    while(inp>>k>>u){
        assert(begin<k&&value>=u);
        for(int i=0;i<n/5;++i)if(1000*i>=n*begin&&1000*i<n*k){
            assert(1000*(i+1)<=n*k);
            w[i]=value;
        }
        begin=k;value=u;
    }
    assert(begin==1000&&value==0);
    int a,b,c,count=0;
    while(sel>>a>>b>>c){
        assert(a>=128&&a<160&&b>=80&&b<=a&&c>=28&&c<84);
        for(int i=a*n/800;800*i<(a+1)*n;++i)
            for(int j=b*n/800;800*j<(b+1)*n;++j)
                for(int k=c*n/800;800*k<(c+1)*n;++k)exclude[i][j][k]=true;
        ++count;
    }
    assert(count==3490);
    for(int j=1;j<128;++j)card[j]=card[j/2]+j%2;
    i64 A=4*M*scale,B=0;
    for(int j=M;j<=Last;++j){
        upper[j]=A/(2*j);lower_ord[j]=B/(2*j);
        if(j>=2*M)B+=upper[j-M]+upper[j-M+1];
        if(j>=3*M)A+=lower_ord[j-M]+lower_ord[j-M+1];
    }
    vector<array<int,2>> pairs;
    for(int i=mn;i<n/5;++i)for(int j=mn;j<=i;++j)
        if(argc==4 || (i>=atoi(argv[4]) && i<atoi(argv[5]) && j>=atoi(argv[6]) && j<atoi(argv[7])))pairs.push_back({i,j});
    vector<unsigned char> keep(pairs.size()); vector<i64> amount(pairs.size(),-1),cells(pairs.size());
    #pragma omp parallel for schedule(dynamic,1)
    for(int p=int(pairs.size())-1;p>=0;--p){
        Work obj;
        amount[p]=obj.row(pairs[p][0],pairs[p][1]);
        cells[p]=obj.paid; keep[p]=obj.sum>0;
    }
    i64 total=0,hits=0;
    for(int p=0;p<int(pairs.size());++p){
        assert(amount[p]>=0 && amount[p]<INT64_MAX-total);
        hits+=cells[p];total+=amount[p];
        if(keep[p])cout<<pairs[p][0]<<" "<<pairs[p][1]<<" "<<amount[p]<<"\n";
    }
    cerr<<n<<" "<<pairs.size()<<" "<<hits<<" "<<total<<"\n";
}
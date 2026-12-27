// Independent enumeration at N = 600. Direct lists and full corner search.
#include <array>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <map>
#include <numeric>
#include <tuple>
using namespace std;
using point=array<int,5>;
using Z=__int128_t;
using I=long long;
const int N=600;
int T(int y){return min(4*(N+y),8*N-12*y);}
int third(const point &p){
    int x=p[0],y=p[1],z=p[2];
    int out=max({T(x),T(x+y),T(x+y+z),min(8*N-16*y,5*N-3*z)});
    if(T(x+z)>8*(x+z+2*y))out=max(out,T(x+z));
    if(T(y+z)>8*(y+z+2*x))out=max(out,T(y+z));
    return out;
}
int level(const point &p,int chosen,bool old){
    int sum=0;
    for(int b=0;b<5;b++)if(chosen&(1<<b))sum+=p[b];
    int v=T(sum),prior=0;
    for(int b=0;(1<<b)<=chosen;b++)if(!(chosen&(1<<b))){
        int threshold=prior+2*p[b];
        if(old){if(8*(sum+threshold)>=v)return 0;}
        else v=min(v,8*(N-threshold));
        prior+=p[b];
    }
    return v;
}
int threshold(const point &p){return 8*(accumulate(p.begin(),p.end(),0)+2*p.back());}
I minorant(int v,const point &p){
    I a=v-threshold(p),d=8*p.back(),b=min(4*d,2*d+a);
    Z unit=10000000000000LL;
    if(a<0)return (unit*a-d+1)/d;
    Z z=b-2*d;
    return 4*unit*d*(z*3*b*b+z*z*z)/(Z(3)*b*b*b*b);
}
int weight(int x){
    if(x<75)return 7;
    if(x<93)return 6;
    if(x<108)return 5;
    return 4;
}
map<array<int,3>,I> sums;
I hits=0;
void cell(const point &p,int h){
    int t=threshold(p);
    if(h>t||t>=5*N)return;
    for(int mask=17;mask<32;mask++)if(level(p,mask,true)>t)return;
    int mult=1;
    for(int i=1;i<5;i++)mult*=count(p.begin(),p.begin()+i+1,p[i]);
    I best=0;
    for(int mask=5;mask<32;mask++){
        if(mask==7||mask==8||mask==16)continue;
        if(level(p,mask,false)<=t)continue;
        I s=0;
        for(int i=mult>1?31:0;i<32;i++){
            point q=p;
            for(int j=0;j<5;j++)q[j]+=(i>>j)&1;
            s+=minorant(level(q,mask,false),q);
        }
        best=max(best,s);
    }
    if(!best)return;
    hits++;
    Z den=7*mult;
    for(int x:p)den*=x+1;
    den*=mult>1?p[4]+1:32*p[4];
    Z cost=Z(best)*100000*N*(weight(p[0])+weight(p[1])-7)/den;
    if(cost>0)sums[{p[0]/3,p[1]/3,p[2]/3}]+=I(cost);
}
int main(){
    point p{};
    for(int i=1;i<120;i++)for(int j=1;j<=i;j++)for(int k=1;k<=min(j,74);k++){
        if(i+4*j+5>588)continue;
        p={i,j,k,0,0};
        if(third({i+1,j+1,k+1,0,0})<=8*(i+j+3*k+5))continue;
        int first=third(p);
        for(int l=1;l<=k;l++){
            if(8*(i+j+k+4*l)<first)continue;
            p[3]=l;int h=first;
            for(int mask:{9,10,11,13,14})h=max(h,level(p,mask,true));
            for(int r=1;r<=l;r++){
                p[4]=r;
                cell(p,h);
            }
        }
    }
    I total=0;
    for(auto [p,n]:sums){
        total+=n;
        cout<<p[0]<<" "<<p[1]<<" "<<p[2]<<" "<<n<<'\n';
    }
    cerr<<N<<" "<<hits<<" "<<total<<endl;
}

// Independent, slightly wider enclosure using moments about the section centroid.
#ifdef NDEBUG
#error "Enable assertions"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <string>
using namespace std;
using Z=__int128;
constexpr int D=100000;
constexpr Z L=1000000000000LL,B=10000000000000000LL,P=B*10000000000LL;
constexpr int fac[]={1,1,2,6,24,120};
Z floorDiv(Z x,Z y){assert(y>0);return x/y-(x%y<0);}
Z up(Z x,Z y){return -floorDiv(-x,y);}
string decimal(Z x){
    if(x<0)return "-"+decimal(-x);
    if(x<10)return string(1,'0'+int(x));
    return decimal(x/10)+char('0'+int(x%10));
}
int r,j,weight[1000],idx[5];
long long hits;
Z lo,hi;
struct Moments {int vn,vd,tn,td,volume;} row;
void term(int delta){
    Z x=0,y=0,z=0,den=100*fac[r-1];
    for(int p=0,run=0;p<r;p++){
        int k=idx[p],d=r*k+j;
        run=p&&idx[p-1]==k?run+1:1;
        den*=run*d;
        Z a=L*r/d;
        x+=a;y+=a*a;z+=a*a*a;
    }
    Z X=x+r,Y=y+2*x+r,Z3=z+3*(x+y)+r;
    Z quadLo=row.vn*((2*r-1)*y-X*X);
    Z quadHi=row.vn*((2*r-1)*Y-x*x);
    Z quadDen=Z(2)*(r-1)*row.vd*(L*L/B);
    Z cubicLo=(3*r*(r-2)+2)*z+x*x*x-3*(r-1)*X*Y;
    Z cubicHi=(3*r*(r-2)+2)*Z3+X*X*X-3*(r-1)*x*y;
    if(row.tn<0)swap(cubicLo,cubicHi);
    cubicLo*=row.tn;cubicHi*=row.tn;
    Z cubicDen=Z(3)*(r-1)*(r-2)*row.td*(L*L*L/B);
    Z rem=up(row.vn*Y,Z(7500)*row.vd*(L*L/B));
    Z a=B+floorDiv(quadLo,quadDen)-up(cubicHi,cubicDen);
    Z b=B+up(quadHi,quadDen)-floorDiv(cubicLo,cubicDen)+rem;
    assert(0<a&&a<=b&&b<2*B);
    Z base=P*delta*row.volume;
    for(int p=0;p<r;p++)base*=r;
    lo+=floorDiv((base/den)*a,B);
    hi+=up(up(base,den)*b,B);
    ++hits;
}
void rec(int p,int k,int sum,int deficit){
    assert(0<=p&&p<r&&r<=5);
    int left=r-p;
    if(p&&deficit+left*(D-weight[idx[0]])<=0)return;
    int high=sum/left;
    if(left==1)k=max(k,sum);
    for(;k<=high;k++){
        int d=deficit+weight[k];
        for(int a=0;a<5&&a<p;a++)d-=max(0,weight[k]+weight[idx[a]]-D);
        idx[p]=k;
        if(left==1){
            if(d>0)term(d);
        }else rec(p+1,k,sum-k,d);
    }
}
int main(int argc,char**argv){
    if(argc!=2)return 2;
    ifstream in(argv[1]);int d,k,w;in>>d>>k>>w;
    assert(d==D&&k==120);
    int cut,z;
    while(in>>cut>>z){
        assert(k<cut&&cut<=1000&&0<=w&&w<=D);
        while(k<cut)weight[k++]=w;
        w=z;
    }
    assert(k==1000&&w==0);
    Z totalLo=0,totalHi=0;
    for(r=4;r<=5;r++)for(j=1;j<r;j++){
        int m=min(j,r-j),s=2*j>r?-1:1;
        if(r==4)row=(m==1?Moments{3,80,s,160,1}:Moments{3,40,0,1,4});
        else row=(m==1?Moments{2,75,4*s,875,1}:Moments{58,825,72*s,9625,11});
        hits=0;lo=hi=0;
        rec(0,120,1000-j,-D);
        cout<<r<<' '<<j<<' '<<hits<<' '<<decimal(lo)<<' '<<decimal(hi)<<endl;
        totalLo+=lo;totalHi+=hi;
    }
    cout<<"Mass x 10^26 "<<decimal(totalLo)<<' '<<decimal(totalHi)<<endl;
}

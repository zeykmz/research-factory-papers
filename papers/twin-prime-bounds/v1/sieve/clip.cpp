// Re-evaluate switched prices for the cuts in Mingus, combined/RESULT.md.
// Inputs are integers, columns 1, 6, 7, 9 from prices1.csv (last three scaled).
#include <iostream>
#include <fstream>
#include <iomanip>
#include <algorithm>
#include <array>
#include <cassert>
#include <string>
using namespace std;
using I=long long;
using W=__int128_t;
constexpr int L=100000,B[6]={12313,16300,21000,26231,27420,L},fac[]={1,1,2,6,24,120};
constexpr I U=3237328000000LL, R=3246034000000LL;
struct Price { I upper=R, subtract=0, prime=R; };
Price rows[1000], tab[1000][24];
void read_table(){
    ifstream fi("rows.txt");
    for(int n=80;n<500;++n){
        int j;auto& r=rows[n]; fi>>j>>r.upper>>r.subtract>>r.prime;
        assert(fi&&j==n&&r.upper<=R&&r.upper>3100000000000LL);
        assert(r.subtract>=0&&r.subtract<=25000000000LL&&r.prime>3100000000000LL&&r.prime<=R);
        if((140<=j&&j<275)||(246<=j&&j<280))assert(r.prime<=U);
    }
    int x;assert(!(fi>>x));
    for(int i=0;i<1000;i++){
        auto b=rows[i];
        for(int k=0;k<24&&i+k<1000;k++){
            auto a=rows[i+k];
            b.upper=max(b.upper,a.upper); b.subtract=min(b.subtract,a.subtract);
            b.prime=max(b.prime,a.prime);tab[i][k]=b;
        }
    }
}
int repair(const int* m){
    int a=m[0],b=m[1],c=m[2],d=m[3],k=a+b;
    int u=4+(a==0)-3*k-2*c-d+k*(k-1)/2+a*c+max(0,a-1)+(a>0?b:0);
    return max(0,-u);
}
I ipow(int x,int n){
    assert(n<=4&&x<=800);
    if(x<=0)return 0;
    I t=x;for(int i=1;i<n;i++)t*=x;
    return t;
}
struct Bound{
    int r,dim,step;
    int m[5]={},bands[5]={},lo[5],hi[5];
    I cells=0,partial=0; W plain=0,combo=0;
    void profiles(int j,int first,int a,int b){
        if(j==r){
            if(a<L&&b>L&&repair(m)){
                assert(bands[r-2]<4);
                int den=1;for(int n:m)den*=fac[n];
                boxes(0,0,0,den,1,1);
            }
            return;
        }
        for(int i=first;i<5;i++){
            bands[j]=i; ++m[i];profiles(j+1,i,a+B[i],b+B[i+1]);--m[i];
        }
    }
    void boxes(int j,int a,int b,int den,int rep,int mult){
        if(j==dim){account(a,b,den*rep,mult);return;}
        int i=bands[j];
        bool same=(j>0&&bands[j-1]==i);
        int left=same?lo[j-1]:B[i];
        for(int k=left;k<B[i+1];){
            int u=min(B[i+1],(k/step+1)*step);
            lo[j]=k;hi[j]=u;
            int q=(same&&k==left)?mult+1:1;
            boxes(j+1,a+k,b+u,den,rep*q,q);
            k=u;
        }
    }
    void account(int a,int b,int den,int){
        int k=bands[dim];
        lo[dim]=max(L-b,B[k]);hi[dim]=min(L-a,B[k+1]);
        if(lo[dim]>=hi[dim])return;
        ++cells;
        bool full=(hi[dim]==L-a&&lo[dim]==L-b);
        I vol=fac[dim];
        W prod=1;
        if(full){
            for(int i=0;i<dim;i++)vol*=hi[i]-lo[i];
            for(int i=0;i<r;i++)prod*=lo[i]+hi[i];
        }else{
            ++partial;
            vol=0;
            for(int s=0;s<(1<<dim);s++){
                int t=L-a;
                for(int i=0;i<dim;i++)if((s>>i)&1)t-=hi[i]-lo[i];
                I v=ipow(t-lo[dim],dim)-ipow(t-hi[dim],dim);
                vol+=(__builtin_popcount(s)&1)?-v:v;
            }
            for(int i=0;i<r;i++)prod*=2*hi[i];
        }
        assert(vol>0&&prod>0);
        Price best; best.prime=U;
        for(int s=1;s<(1<<dim);s++){
            int l=0,h=0;
            for(int i=0;i<dim;i++)if((s>>i)&1){l+=lo[i];h+=hi[i];}
            for(int j=0;j<2;j++){
                int i=l/100,z=(h-1)/100;
                assert(0<=i&&z<1000&&i<=z&&z-i<24);
                auto p=tab[i][z-i];
                best.upper=min(best.upper,p.upper);best.subtract=max(best.subtract,p.subtract);
                best.prime=min(best.prime,p.prime);
                int tmp=l;l=L-h;h=L-tmp;
            }
        }
        int perm=1;
        for(int i=0;i<5;i++)perm*=fac[m[i]-(k==i)];
        // vol = dim! times clipped volume in integer coordinates.
        // Scale by 10^18, input prices are scaled by 10^12.
        W numerator=(W)repair(m)*perm*vol*L*(1<<r)*1000000;
        W divisor=(W)den*fac[dim]*prod;
        plain+=numerator*(U-best.prime)/divisor;
        combo+=numerator*(U-min(best.prime,best.upper-best.subtract))/divisor;
    }
    void go(int n,int size){
        r=n;dim=n-1;step=size;
        profiles(0,0,0,0);
        assert(0<plain&&plain<=combo&&combo<(W)1000000000000000000LL);
        cout<<r<<' '<<step<<' '<<cells<<' '<<partial<<' '<<(I)plain<<' '<<(I)combo<<endl;
    }
};
int main(int argc,char**argv){
    read_table();
    int a=argc==3?stoi(argv[1]):50,b=argc==3?stoi(argv[2]):200;
    assert(a>=20&&a<=200&&b>=100&&b<=200);
    Bound p,q;
    p.go(4,a);
    q.go(5,b);
}

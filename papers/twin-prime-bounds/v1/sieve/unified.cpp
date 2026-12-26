// Price the new 7-weight sieve using all proper nonempty subproducts.
// Inputs are integers, columns 1, 6, 7, 9 from prices1.csv (last three scaled).
#include <iostream>
#include <fstream>
#include <iomanip>
#include <algorithm>
#include <array>
#include <vector>
#include <cassert>
#include <string>
using namespace std;
using I=long long;
using W=__int128_t;
constexpr int fac[]={1,1,2,6,24,120};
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
int wt(int i,int N){
    if(200*i<31*N)return 6;
    if(200*i<36*N)return 5;
    if(200*i<40*N)return 4;
    if(200*i<50*N)return 3;
    if(200*i<53*N)return 2;
    if(200*i<55*N)return 1;
    return 0;
}
int K[5],w[5];
const int Euler4[4]={0,1,4,1},Euler5[5]={0,1,11,11,1};
// Sum over cube slices. Recursion enumerates sorted cells, not sorted primes.
W raw=0, plain=0, combo=0;
I hits=0;
void visit(int N,int r,int j,int left,int D,int repeat,int mult){
    if(j<r){
        assert(j>=0 && j<5);
        int lo=j==0?N/8:K[j-1],hi=(left-1)/(r-j);
        if(j+1==r)lo=max(lo,left-r+1);
        for(int i=lo;i<=hi;++i){
            K[j]=i; int e=w[j]=wt(i,N);
            for(int l=0;l<j;++l)e-=max(0,w[l]+w[j]-7);
            int rep=(j&&i==K[j-1])?repeat+1:1;
            visit(N,r,j+1,left-i,D+e,rep,mult*rep);
        }
        return;
    }
    if(D<=0)return;
    assert(left>0&&left<r);
    ++hits;
    W prod=1; int level=3*N;
    for(int i=0;i<r;i++)prod*=r*K[i]+left;
    Price best; best.prime=U;
    int subs[32]={};
    for(int mask=1;mask<(1<<r)-1;mask++){
        int a=subs[mask]=subs[mask&(mask-1)]+K[__builtin_ctz(mask)];
        int count=__builtin_popcount(mask);
        int l=a+max(0,left-(r-count)), h=a+min(count,left);
        level=max(level,min(5*(N-h),2*N+3*l));
        int t=l*1000/N,z=(h*1000-1)/N;
        assert(t<=z && z<1000 && z-t<24);
        auto p=tab[t][z-t];
        best.upper=min(best.upper,p.upper);
        best.subtract=max(best.subtract,p.subtract);
        best.prime=min(best.prime,p.prime);
    }
    int vol=r==4?Euler4[left]:Euler5[left];
    W a=(W)D*N*vol*(r==4?256:3125);
    W b=(W)7*mult*fac[r-1]*prod;
    raw+=a*1000000000000000000LL*10*(level-3*N)/(3*level*b);
    plain+=a*1000000*(U-best.prime)/b;
    combo+=a*1000000*(U-min(best.prime,best.upper-best.subtract))/b;
}
int main(int argc,char**argv){
    read_table();
    int N=argc==2?stoi(argv[1]):600;
    assert(N>=200&&N<=1200&&N%200==0);
    for(int r:{4,5}){
        hits=raw=plain=combo=0;
        visit(N,r,0,N,-7,1,1);
        assert(raw>0 && plain>0 && combo>=plain && max(raw,combo)<(W)1000000000000000000LL);
        cout<<r<<' '<<N<<' '<<hits<<' '<<(I)raw<<' '<<(I)plain<<' '<<(I)combo<<endl;
    }
}

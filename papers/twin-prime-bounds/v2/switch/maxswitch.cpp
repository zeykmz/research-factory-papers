// Reprice W - 2 after five Buchstab steps. Arguments N, K in units 1e-12.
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

constexpr I Q=1000000000000LL;
I cap;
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
W plain=0, combo=0;
I hits=0;
void visit(int N,int r,int j,int left,int deficit,int repeat,int mult){
    if(j<r){
        assert(j>=0 && j<5);
        int lo=j==0?N/8:K[j-1],hi=(left-1)/(r-j);
        if(j+1==r)lo=max(lo,left-r+1);
        for(int i=lo;i<=hi;++i){
            K[j]=i; int e=w[j]=wt(i,N);
            for(int l=0;l<j;++l)e-=max(0,w[l]+w[j]-7);
            int rep=(j&&i==K[j-1])?repeat+1:1;
            visit(N,r,j+1,left-i,deficit+e,rep,mult*rep);
        }
        return;
    }
    if(deficit<=0)return;
    assert(left>0&&left<r);
    ++hits;
    W prod=1;
    for(int i=0;i<r;i++)prod*=r*K[i]+left;

    int subs[32]={};
    I A=100LL*N,D=60LL*N,H=D;
    for(int mask=1;mask<(1<<r)-1;mask++){
        int a=subs[mask]=subs[mask&(mask-1)]+K[__builtin_ctz(mask)];
        int cnt=__builtin_popcount(mask);
        I l=a+max(0,left-(r-cnt)),h=a+min(cnt,left);
        I direct=min(100*(N-h),40*N+60*l);
        I placed=min(75*(N-h),52*N+60*l);
        D=max(D,direct);
        H=max({H,direct,placed});
    }
    assert(8*H<=5*A && H>=D && 5*D>=3*A);
    I s=5*H-3*A,t=5*H-A;
    I bonus=W(2)*A*Q*s*s/(W(H)*t*t);
    I direct=(2*A*Q+D-1)/D;
    I baseline=min(cap,direct), cost=min(cap-bonus,direct);
    assert(3*Q<=cost&&cost<=baseline&&baseline<=cap);
    int vol=r==4?Euler4[left]:Euler5[left];
    W a=(W)deficit*N*vol*(r==4?256:3125);
    W b=(W)7*mult*fac[r-1]*prod;
    plain+=a*1000000*(cap-baseline)/b;
    combo+=a*1000000*(cap-cost)/b;
}
int main(int argc,char**argv){
    assert(argc==3);
    int N=stoi(argv[1]);cap=stoll(argv[2]);
    assert(N>=200&&N<=1200&&N%200==0&&cap>3*Q&&cap<10*Q/3);
    for(int r:{4,5}){
        hits=plain=combo=0;
        visit(N,r,0,N,-7,1,1);
        assert(plain>0 && combo>=plain && combo<(W)1000000000000000000LL);
        cout<<r<<' '<<N<<' '<<cap<<' '<<hits<<' '<<(I)plain<<' '<<(I)combo<<endl;
    }
}

#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
using namespace std;
using I=int64_t;using W=__int128;
constexpr I ONE=1000000000000000000LL;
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
I visit(int N,int r,int j,int left,int D,int repeat,int mult){
    if(j==r){
        if(D<=0)return 0;
        assert(left>0&&left<r);
        int level=3*N;
        I prod=1;
        for(int a=0;a<r;++a){
            prod*=K[a]+1;
            for(int b=0;b<a;++b){
                int x=K[a]+K[b];
                level=max(level,min(5*(N-x-2),2*N+3*x));
            }
        }
        if(level<=3*N)return 0;
        int vol=r==4?Euler4[left]:Euler5[left];
        W num=(W)ONE*10*(level-3*N)*N*D*vol;
        W den=(W)3*level*7*(r==4?6:24)*prod*mult;
        return num/den;
    }
    int lo=j==0?N/8:K[j-1], hi=(left-1)/(r-j);
    if(j+1==r)lo=max(lo,left-r+1);
    I ans=0;
    for(int i=lo;i<=hi;++i){
        K[j]=i;
        int e=w[j]=wt(i,N);
        for(int l=0;l<j;++l)e-=max(0,w[l]+w[j]-7);
        int rep=(j&&i==K[j-1])?repeat+1:1;
        ans+=visit(N,r,j+1,left-i,D+e,rep,mult*rep);
    }
    return ans;
}
int main(int argc,char**argv){
    int N=argc>1?atoi(argv[1]):400;
    assert(N>=200&&N<=1200&&N%200==0);
    I g4=visit(N,4,0,N,-7,1,1),g5=visit(N,5,0,N,-7,1,1);
    cout<<"N = "<<N<<", switch gains x 1e18 >= "<<g4<<" + "<<g5<<" = "<<g4+g5<<endl;
}

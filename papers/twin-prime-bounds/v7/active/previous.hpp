// From v6/third/{moments.cpp,active.cpp,cover.h}, with unused kernels removed.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using I=int64_t;
using W=__int128;
constexpr I M=200000, Q=10000000000000LL, ERR=2000, L=12*M;
constexpr I UNIT=1000000000000000000LL;
vector<I> F(L+1), f(L+1);
void tables(){
    W A=(W)4*Q*M,B=0;
    for(I j=M;j<=L;++j){
        if(j>3*M)A+=f[j-M]+f[j-M-1];
        if(j>2*M)B+=F[j-M]+F[j-M-1];
        F[j]=A/(2*j);f[j]=B/(2*j);
    }
}
int weight(int i,int N){
    if(i*200<25*N)return 7;
    if(i*200<31*N)return 6;
    if(i*200<36*N)return 5;
    if(i*200<40*N)return 4;
    return 3;
}
int T(int i,int N){return min(4*(N+i),8*N-12*i);}
int low(int i,int n,int N){return min(T(i,N),T(i+n,N));}
int high(int i,int n,int N){return min(4*(N+i+n),8*N-12*i);}
// h bounds a parent level. pairSum bounds the sum of the parent levels
// at two centrally reflected points. corner is a lower witness at the
// top corner using candidates valid across the entire box.
struct Bound {
    int h=0,pairSum=0,corner=0;
    void add(int high,int twiceMid,int atTop){
        pairSum=max({pairSum,twiceMid,h+high});
        h=max(h,high);
        corner=max(corner,atTop);
    }
    void subset(int x,int n,int N,int lo=-1,int hi=-1){
        if(lo>=0&&T(x,N)<=8*(x+lo))return;
        int top=T(x+n,N);
        if(hi>=0&&top<=8*(x+n+hi))top=0;
        add(min(5*N,high(x,n,N)),min(8*(N+x)+4*n,16*N-24*x-12*n),top);
    }
};
Bound base(int i,int j,int k,int N){
    Bound b;
    b.subset(i,1,N);
    b.subset(i+j,2,N);
    b.subset(i+j+k,3,N);
    b.subset(i+k,2,N,2*j,2*j+2);
    b.subset(j+k,2,N,2*i,2*i+2);
    int u=5*N-3*k,v=8*N-16*j;
    b.add(min(u,v),min(2*u-3,2*v-16),min(u-3,v-16));
    return b;
}
int full(int i,int j,int k,int N){
    int h=max({T(i,N),T(i+j,N),T(i+j+k,N),min(5*N-3*k,8*N-16*j)});
    if(T(i+k,N)>8*(i+k+2*j))h=max(h,T(i+k,N));
    if(T(j+k,N)>8*(2*i+j+k))h=max(h,T(j+k,N));
    return h;
}
// All lower bounds returned are in units of 1/(8N).
inline int flexible(int i,int j,int k,int N,int stop){
    int cap=min(5*N,8*N-16*(j+1));
    if(cap<=stop)return stop;
    int u=low(j+k,2,N);
    int cross=max(5*N-3*(i+1-j),min(8*(N-i-j-2),8*(7*N+6*j)/13));
    int one=min(u,cross);
    // Sorted subset sums bounded separately at lower and upper corners.
    int x[9]={0,k,j,min(i,j+k),max(i,j+k),i+k,i+j,i+j+k,N};
    int y[9]={0,k+1,j+1,min(i+1,j+k+2),max(i+1,j+k+2),i+k+2,i+j+2,i+j+k+3,N};
    int a=min(i-j+1,k+1);
    int d[8]={k+1,j+1-k,a,max(i+1-j-k,j+k+2-i),a,j+1-k,k+1,N-i-j-k};
    int p[8];
    for(int s=0;s<8;s++)p[s]=5*N-3*d[s];
    int zero=cap;
    for(int r=0;r<8;r++){
        if(p[r]>=zero)continue;
        for(int s=r;s<8;s++){
            if(p[s]>=zero)continue;
            int h=8*(7*N+3*(x[r]+x[s]))/13;
            if(h>=zero)break;
            zero=min(zero,max({p[r],p[s],h,8*(N-y[r+1]-y[s+1])}));
            if(zero<=max(one,stop))return max(stop,min(cap,one));
        }
    }
    return max(stop,min(cap,max(zero,one)));
}

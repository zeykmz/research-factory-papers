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
int Hlo(int i,int j,int k,int N){
    int l=max({4*(N+i),low(i+j,2,N),low(i+j+k,3,N),min(5*N-3*(k+1),8*N-16*(j+1))});
    int s=low(i+k,2,N);
    if(s>8*(i+2*j+k+4))l=max(l,s);
    s=low(j+k,2,N);
    if(s>8*(2*i+j+k+4))l=max(l,s);
    return l;
}
int Hhi(int i,int j,int k,int N){
    int l=max({4*(N+i+1),high(i+j,2,N),high(i+j+k,3,N),min(5*N-3*k,8*N-16*j)});
    int s=high(i+k,2,N);
    if(s>8*(i+2*j+k))l=max(l,s);
    s=high(j+k,2,N);
    if(s>8*(2*i+j+k))l=max(l,s);
    return l;
}
// Direct extension of v1. A mask retains its selected sum and the exact
// maximum of unselected prefix square tests on each pair of box corners.
struct Mask { int sum,n,lo,hi; };
template<int K>
void append(Mask* B,const Mask* A,int s,int t){
    int m=1<<K;
    for(int a=0;a<m;++a){
        const auto p=A[a];
        int prior=s-p.sum;
        B[a]={p.sum,p.n,max(p.lo,prior+2*t),max(p.hi,prior+K-p.n+2*(t+1))};
        B[a+m]={p.sum+t,p.n+1,p.lo,p.hi};
    }
}
template<int K>
void levels(const Mask* A,int t,int N,int& h,int& l){
    int m=1<<K;
    for(int a=1;a<m;++a){
        if constexpr(K==3)if(a==4||a==7)continue;
        auto p=A[a];
        int x=p.sum+t, n=p.n+1;
        int u=high(x,n,N),v=low(x,n,N);
        if(u>8*(x+p.lo))h=max(h,u);
        if(v>8*(x+n+p.hi))l=max(l,v);
    }
}
template<int K>
I gains(const Mask* A,int N,int s,int t,int H,int g,const W denom,int repeat,int cut){
    int B=H-8*s;
    int first=max(cut,B/56);
    int last=t+1;
    if constexpr(K==6)last=min(last,(5*N-8*(s+K))/24);
    if(first>=last)return 0;
    int best[300];
    assert(last<=300);
    fill(best+first,best+last,0);
    for(int a=1;a<(1<<K);++a){
        const auto p=A[a];
        int x=p.sum,n=p.n+1;
        int r0=max(first,H/4-N-x+1);
        int r1=min({last,(8*N-H-1)/12-x-n+1,(5*N-1)/8-x-n-p.hi+1});
        for(int r=r0;r<r1;++r){
            int v=low(x+r,n,N);
            if(v>8*(x+r+n+p.hi))best[r]=max(best[r],v);
        }
    }
    I ans=0;
    for(int r=first;r<last;r++){
        int V=best[r],d=V-H;
        if(d<=0)continue;
        I a=((B-8*r)*M+8*r-1)/(8*r);
        if constexpr(K==6){
            d=min(d,V-8*(s+K+3*(r+1)));
            if(d<=0)continue;
            a=max(a,2*M);
        }
        if(a>=L)continue;
        assert(a>=M);
        I b=min(L,a+d*M/(8*(r+1)));
        I diff=(K==5?F[a]-F[b]:f[b]-f[a])-2*ERR;
        if(diff<=0)continue;
        W den=denom*(r+1)*(r+1)*(t==r?repeat+1:1);
        ans+=(W)(UNIT/Q)*N*diff*g/den;
    }
    return ans;
}
template<int D>
I deep(int N,int cut){
    assert(N>=200&&N<=2000&&N%200==0);
    assert(cut>0&&cut*1000>=N);
    I answer=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:answer)
    for(int i=cut;i<N/4;i++){
        Mask A0[1]{},A1[2],A2[4],A3[8],A4[16],A5[32],A6[64];
        int wi=weight(i,N);
        append<0>(A1,A0,0,i);
        for(int j=cut;j<=i;++j){
            int g=wi+weight(j,N)-7;
            if(g<=0)break;
            append<1>(A2,A1,i,j);
            int rep2=1+(j==i);
            I q2=7LL*(i+1)*(j+1)*rep2;
            for(int k=cut;k<=min(j,N/8-1);++k){
                if(8*(i+j+3*k+5)>=5*N)break;
                int h=Hhi(i,j,k,N),p=Hlo(i,j,k,N);
                if(h>=5*N||p<=8*(i+j+3*k+5))continue;
                append<2>(A3,A2,i+j,k);
                int s=i+j+k;
                int rep3=k==j?rep2+1:1;
                I q3=q2*(k+1)*rep3;
                for(int l=cut;l<=k;++l){
                    int u=h,v=p;
                    levels<3>(A3,l,N,u,v);
                    if(u>=5*N)continue;
                    append<3>(A4,A3,s,l);
                    int rep4=l==k?rep3+1:1;
                    I q4=q3*(l+1)*rep4;
                    for(int z=cut;z<=l;++z){
                        if(8*(s+l+4+3*(z+1))>=5*N)break;
                        int a=u,b=v;
                        levels<4>(A4,z,N,a,b);
                        if(a>=5*N||b<=8*(s+l+4+3*(z+1)))continue;
                        int total=s+l+z;
                        append<4>(A5,A4,s+l,z);
                        int rep5=z==l?rep4+1:1;
                        W q5=(W)q4*(z+1)*rep5;
                        if constexpr(D==6){
                            answer+=gains<5>(A5,N,total,z,a,g,q5,rep5,cut);
                        }else{
                            for(int r=cut;r<=z;r++){
                                if(8*(total+r+6+3*(cut+1))>=5*N)break;
                                int H=a,h0=b;
                                levels<5>(A5,r,N,H,h0);
                                if(H>=5*N)continue;
                                append<5>(A6,A5,total,r);
                                int rep6=r==z?rep5+1:1;
                                W q6=q5*(r+1)*rep6;
                                answer+=gains<6>(A6,N,total+r,r,H,g,q6,rep6,cut);
                            }
                        }
                    }
                }
            }
        }
    }
    return answer;
}
int main(int argc,char**argv){
    tables();
    int D=argc>1?atoi(argv[1]):6;
    int N=argc>2?atoi(argv[2]):400;
    int cut=argc>3?atoi(argv[3]):N/50;
    assert(D==6||D==7);
    I gain=D==6?deep<6>(N,cut):deep<7>(N,cut);
    cout<<"depth "<<D<<" grid "<<N<<" min "<<cut<<" gain * 10^18 >= "<<gain<<endl;
}

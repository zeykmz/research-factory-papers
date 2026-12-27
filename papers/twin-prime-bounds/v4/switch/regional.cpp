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
template<int K>
void levels(const Mask* A,int t,int N,Bound& b){
    for(int a=1;a<(1<<K);++a){
        if constexpr(K==3)if(a==4||a==7)continue;
        const auto p=A[a];
        b.subset(p.sum+t,p.n+1,N,p.lo,p.hi);
    }
}
template<int K>
I gains(const Mask* A,int N,int s,int t,const Bound& parent,int g,const W denom,int repeat,int cut,bool distinct){
    int H=parent.h, H2=distinct?parent.pairSum:2*H;
    int B=H-8*s;
    int first=max(cut,B/56);
    int last=t+1;
    if constexpr(K%2==0)last=min(last,(5*N-8*(s+K))/24);
    if(first>=last)return 0;
    int best[820],pairBest[820];
    assert(last<=820);
    fill(best+first,best+last,0);
    fill(pairBest+first,pairBest+last,0);
    for(int a=1;a<(1<<K);++a){
        if constexpr(K==3)if(a==4||a==7)continue;
        const auto p=A[a];
        int x=p.sum,n=p.n+1;
        int r0=max(first,(H2-4*n)/8-N-x+1);
        int r1=min({last,(16*N-H2-12*n-1)/24-x+1,(5*N-1)/8-x-n-p.hi+1});
        for(int r=r0;r<r1;++r){
            int end=T(x+r+n,N);
            if(end<=8*(x+r+n+p.hi))continue;
            int beg=T(x+r,N);
            best[r]=max(best[r],min(beg,end));
            pairBest[r]=max(pairBest[r],beg+end);
        }
    }
    I ans=0;
    for(int r=first;r<last;r++){
        int e=H,P=H2;
        if constexpr(K%2==0){
            int u=8*(s+K+3*(r+1));
            P=max({P,H+u,u+8*(s+3*r)});
            e=max(e,u);
        }
        int d=max(0,best[r]-e);
        int d2=distinct&&t>r?max(d,pairBest[r]-P-d):d;
        if(d2<=0)continue;
        I a=((B-8*r)*M+8*r-1)/(8*r);
        if constexpr(K%2==0)a=max(a,2*M);
        if(a>=L)continue;
        assert(a>=M);
        auto lower=[a,r](int v){
            if(v<=0)return I(0);
            I b=min(L,a+v*M/(8*(r+1)));
            return max(I(0),(K%2==1?F[a]-F[b]:f[b]-f[a])-2*ERR);
        };
        I diff=lower(d)+lower(d2);
        // Uniform in earlier exponents and in the reciprocal last exponent.
        I alt=0;
        if(distinct&&t>r&&pairBest[r]>0){
            const I bot=32LL*r*(r+1);
            auto parentSum=[&](I v){
                I p=H2-16*s-8*K;
                if constexpr(K%2==0)p=max({p,H-8*s+24*v,48*v});
                return p;
            };
            I mid=(parentSum(r)*(r+1)+parentSum(r+1)*r);
            I pp=(mid*M+bot-1)/bot-M;
            I mm=((I(pairBest[r])-16*s-8*K)*(2*r+1)-4)*M/bot-M;
            const I floorIndex=(K%2==1?M:2*M);
            I low0=best[r], high0=min(5*N,best[r]+12*(K+1));
            I lo=max(floorIndex,(low0-8*(s+K))*M/(8*(r+1))-M);
            I hi=max(floorIndex,((high0-8*s)*M+8*r-1)/(8*r)-M);
            mm=max(mm,lo);
            assert(pp>=floorIndex&&hi>=mm);
            if(pp<mm&&hi<=L){
                auto function=[](I x){return K%2==1?-F[x]:f[x];};
                I mean=function(lo);
                if(hi>lo)mean+=(W)(function(hi)-function(lo))*(mm-lo)/(hi-lo);
                alt=max(I(0),mean-function(pp)-2*ERR-1);
            }
        }
        W den=denom*(r+1)*(r+1)*(t==r?repeat+1:1);
        I num=max(diff*r,2*alt*(r+1));
        if(num>0)ans+=(W)(UNIT/Q)*N*num*g/(2*r*den);
    }
    return ans;
}
I totals[2][20][20][13];
#include <omp.h>
template<int D>
I deep(int N,int cut){
    assert(N>=200&&N<=(D==4?6400:D==5?3000:D==6?1600:1000)&&N%200==0);
    assert(cut>0&&cut*1000>=N);
    I answer=0;
    assert(omp_get_max_threads()<=2 && N%100==0);
    #pragma omp parallel for schedule(dynamic) reduction(+:answer)
    for(int i=cut;i<N/5;i++){
        Mask A0[1]{},A1[2],A2[4],A3[8],A4[16],A5[32],A6[64];
        
        append<0>(A1,A0,0,i);
        for(int j=cut;j<=i;++j){
            int g=7;
            if(g<=0)break;
            append<1>(A2,A1,i,j);
            int rep2=1+(j==i);
            I q2=7LL*(i+1)*(j+1)*rep2;
            for(int k=cut;k<=min(j,N/8-1);++k){
                if(8*(i+j+3*k+5)>=5*N)break;
                auto h=base(i,j,k,N);int p=h.corner;
                if(h.pairSum>=10*N||p<=8*(i+j+3*k+5))continue;
                I& section=totals[omp_get_thread_num()][100*i/N][100*j/N][100*k/N];
                append<2>(A3,A2,i+j,k);
                int s=i+j+k;
                int rep3=k==j?rep2+1:1;
                I q3=q2*(k+1)*rep3;
                if constexpr(D==4){
                    {I v=gains<3>(A3,N,s,k,h,g,q3,rep3,cut,i!=j&&j!=k); section+=v;answer+=v;}
                    continue;
                }
                for(int l=cut;l<=k;++l){
                    auto u=h;
                    levels<3>(A3,l,N,u);
                    if(u.pairSum>=10*N)continue;
                    append<3>(A4,A3,s,l);
                    int rep4=l==k?rep3+1:1;
                    I q4=q3*(l+1)*rep4;
                    if constexpr(D==5){
                        {I v=gains<4>(A4,N,s+l,l,u,g,q4,rep4,cut,i!=j&&j!=k&&k!=l); section+=v;answer+=v;}
                        continue;
                    }
                    for(int z=cut;z<=l;++z){
                        if(8*(s+l+4+3*(z+1))>=5*N)break;
                        auto a=u;
                        levels<4>(A4,z,N,a);
                        if(a.pairSum>=10*N||a.corner<=8*(s+l+4+3*(z+1)))continue;
                        int total=s+l+z;
                        append<4>(A5,A4,s+l,z);
                        int rep5=z==l?rep4+1:1;
                        W q5=(W)q4*(z+1)*rep5;
                        if constexpr(D==6){
                            {I v=gains<5>(A5,N,total,z,a,g,q5,rep5,cut, q5==(W)7*(i+1)*(j+1)*(k+1)*(l+1)*(z+1)); section+=v;answer+=v;}
                        }else{
                            for(int r=cut;r<=z;r++){
                                if(8*(total+r+6+3*(cut+1))>=5*N)break;
                                auto H=a;
                                levels<5>(A5,r,N,H);
                                if(H.pairSum>=10*N)continue;
                                append<5>(A6,A5,total,r);
                                int rep6=r==z?rep5+1:1;
                                W q6=q5*(r+1)*rep6;
                                {I v=gains<6>(A6,N,total+r,r,H,g,q6,rep6,cut, q6==(W)7*(i+1)*(j+1)*(k+1)*(l+1)*(z+1)*(r+1)); section+=v;answer+=v;}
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
    assert(D>=4&&D<=7);
    I gain=D==4?deep<4>(N,cut):D==5?deep<5>(N,cut):D==6?deep<6>(N,cut):deep<7>(N,cut);
    cout<<D<<" "<<N<<" "<<gain<<endl;
    I total=0;
    for(int i=0;i<20;++i) for(int j=0;j<=i;++j) for(int k=0;k<=j&&k<13;++k){
        I val=totals[0][i][j][k]+totals[1][i][j][k]; if(!val) continue;
        cout<<i<<" "<<j<<" "<<k<<" "<<val<<"\n";
        total+=val;
    }
    assert(total==gain);
    return 0;
}

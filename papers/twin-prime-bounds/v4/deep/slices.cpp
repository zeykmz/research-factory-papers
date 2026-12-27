// Input: D N B k0. Output ends with the lower numerator in units of 10^-18.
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
int T(int x,int C){return min(4*(C+x),8*C-12*x);}
constexpr I A8[]={1,247,4293,15619,15619,4293,247,1};
constexpr I A9[]={1,502,14608,88234,156190,88234,14608,502,1};
constexpr I scale=I(1)<<60;
template<int D>
struct Block{
    int N,C,B,k,v,k0,lim;
    vector<W> buckets;
    vector<int> a0,a1;
    Block(int n,int b,int kk,int cut):N(n),C(n*b),B(b),k(kk),k0(cut),lim(n*17/40+1),
        buckets(lim*lim),a0(lim,lim),a1(lim,-1){}
    // K is the middle position being inserted. Indices are upper endpoints.
    template<int K>
    void collect(int S,int x,int rep,I w,int peak,int ev){
        int top=min(x,lim-1-S-(D-1-K+(D==10?2:1))*v);
        if constexpr(K==D-1)top=min(top,v);
        if constexpr(K&1)top=min(top,(lim-1-S)/3);
        top=min(top,(lim-1-S-(D==10?v:0))/2);
        for(int t=v;t<=top;++t){
            int b=K%2?max(peak,S+3*t):peak;
            int e=(K%2||K==10)?ev:max(ev,S+2*t);
            int rp=t==x?rep+1:1;
            I ww=w/(t*rp);
            if constexpr(K==D-1){
                int s=S+t;
                int last=v;
                if constexpr(D==11)last=v-1;
                b=max(b,e+last);
                if(b>=lim)continue;
                buckets[s*lim+b]+=ww;
                a0[s]=min(a0[s],b);a1[s]=max(a1[s],b);
            }else collect<K+1>(S+t,t,rp,ww,b,e);
        }
    }
    static constexpr int m=D-2;
    static constexpr I prob=100000;
    I weights[m];
    // Eulerian slice probability times the conditional reciprocal-density bound.
    void set_weights(int S){
        for(int l=0;l<m;l++){
            I n=m-l-1;
            I ratio=2*S*S+2*m*n*S+m*(m+1)*n*n;
            weights[l]=prob*(D==10?A8[l]:A9[l])*ratio/(2*S*S*(D==10?40320LL:362880LL));
        }
    }
    // Each row supplies q for an entire group with fixed i,k,v,S.
    I row(int i,int H,int S){
        int u0=i+B*(S-m);
        int last=min(B*(v-1),(8*C-H-1)/12-i-1);
        if constexpr(D==11)last=min(last,(5*C-8*(u0+B+1)-1)/24);
        int first=max(B*k0,(H-4*C)/4-i+1);
        first=max(first,(H-8*(u0+B*(m-1)))/104+1);
        I ret=0;
        for(int r=first;r<last;++r){
            int level=min(T(i+r,C),T(i+r+2,C));
            if(level<=H)continue;
            I total=0;
            for(int l=0;l<m;l++){
                int u=u0+B*l,high=u+B+1;
                int E=H;
                if constexpr(D==11)E=max(E,8*(high+3*(r+1)));
                if constexpr(D==11)if(level<=8*(high+B*v+r+1))continue;
                if(level<=E)continue;
                I a=(M*(H-8*u-8*r)+8*r-1)/(8*r);
                if constexpr(D==11)a=max(a,2*M);
                if(a>=L)continue;
                assert(a>=M);
                I b=min(L,a+M*(level-E)/(8*(r+1)));
                I diff=max(I(0),(D==11?f[b]-f[a]:F[a]-F[b])-2*ERR);
                total+=weights[l]*diff;
            }
            ret+=total/(r*(r+1));
        }
        return W(ret)*2*C/(7*(2*i+1));
    }
    I run(){
        I ans=0;
        for(v=k0+2;v<=k&&(D-2+2)*v<lim;++v){
            for(int j=k;j<=36*N/200;j++){
                int g=j<=N/8?3:(j<=31*N/200?2:1);
                int peak=j+3*k;
                if(peak>=lim)break;
                int rp=1+(j==k);
                collect<4>(j+k,k,rp,(scale*g)/(j*k*rp),peak,2*j);
            }
            // Sum the masses z of all admitted middle tuples by threshold b.
            for(int s=0;s<lim;s++){
                if(a1[s]<a0[s])continue;
                set_weights(s);
                W* p=&buckets[s*lim];
                for(int b=a0[s]+1;b<=a1[s];b++)p[b]+=p[b-1];
                for(int i=max(C/5,C/4-B*(v-1)+1);i<C/4-1;i++){
                    int L0=max(4*(C+i+1),5*C-3*B*k);
                    int cap=(L0-8*(i+1)-1)/(8*B);
                    if(cap<a0[s])break;
                    int H=max({4*(C+i+1),5*C-3*B*(k-1),8*C-12*(i+B*(v-1))});
                    I credit=row(i,H,s);
                    W w=p[min(cap,a1[s])];
                    assert(w>=0&&w<=W(20)*scale);
                    ans+=W(credit)*w/scale;
                }
                fill(p+a0[s],p+a1[s]+1,W(0));
                a0[s]=lim;a1[s]=-1;
            }
        }
        return ans;
    }
};
int main(int argc,char **argv){
    assert(argc==5);tables();
    int D=atoi(argv[1]),N=atoi(argv[2]),B=atoi(argv[3]),cut=atoi(argv[4]),C=N*B;
    assert((D==10||D==11)&&N%200==0&&N>=200&&N<=(D==10?800:600)&&1<=B&&B<=30&&C<=6000&&cut>=3&&cut<=N/8&&cut*B>=6);
    I ans=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:ans)
    for(int k=cut+2;k<=N/8;++k)ans+=D==10?Block<10>(N,B,k,cut).run():Block<11>(N,B,k,cut).run();
    cout<<D<<" "<<N<<" "<<B<<" "<<cut<<" "<<ans<<endl;
}

// Input: D N B k0 weights_file. Output ends with the lower numerator in units of 10^-18.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <fstream>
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
constexpr I A6[]={1,57,302,302,57,1};
constexpr I R6[]={5142,4285,3428,2571,1714,857};
constexpr I A7[]={1,120,1191,2416,1191,120,1};
constexpr I R7[]={6125,5250,4375,3500,2625,1750,875};
constexpr I scale=I(1)<<60;

// For t < .25 each bin has width .005. Left endpoints for both coordinates.
I den, least, bins[50];
void load(const char *file){
    ifstream in(file);
    in>>den;
    assert(in && den>0 && den<=1000000000000LL);
    fill(bins,bins+50,den);
    int cut,prev=0;
    I val;
    while(in>>cut>>val){
        assert(prev<cut && cut<=1000 && 0<=val && val<=den);
        assert((prev || (cut==120||cut==125)) && (cut>=250 || cut%5==0));
        if(cut<250)fill(bins+cut/5,bins+50,val);
        prev=cut;
    }
    assert(in.eof() && prev==1000 && val==0);
    least=*min_element(bins+40,bins+50);
}
template<class T> struct Mass{
    T first=0,second=0;
    Mass<I> operator/(int y)const{return {I(first/y),I(second/y)};}
    template<class U> void operator+=(Mass<U> other){
        first+=other.first; second+=other.second;
    }
};
Mass<I> seed(int j,int N,int k,int rp){
    I b=bins[(j-1)/(N/200)]+least-den;
    if(b<0)return {};
    int d=j*k*rp;
    return {7*scale/d,I(W(7*scale)*b/den/d)};
}
W combined(Mass<W> &z,int i,int C){
    I a=bins[i/(C/200)]-least;
    assert(a>=0 && z.first>=0 && z.first<=W(30)*scale);
    W result=z.second+z.first*a/den;
    assert(result>=0 && result<=W(30)*scale);
    return result;
}
// Applying both affine branches of V to each odd-depth test.
int last_odd(int last,int i,int high,int C,int z){
    return min({last,(5*C-8*high-1)/24,
                C+i-2*(high+z+1),(2*C-3*i-2*high-2*z-8+4)/5,
                (C+i-2*high-6+4)/5,(2*C-3*i-2*high-12+8)/9});
}
template<int D>
struct Short{
    int N,C,B,k,v,k0,lim;
    vector<Mass<W>> buckets;
    vector<int> a0,a1;
    Short(int n,int b,int vv,int cut):N(n),C(n*b),B(b),v(vv),k0(cut),lim(n*17/40+1),
        buckets(lim*lim),a0(lim,lim),a1(lim,-1){}
    template<int K>
    void collect(int S,int x,int rep,Mass<I> w,int peak){
        int top=min(x,lim-1-S-(D-1-K+2-D%2)*v);
        if constexpr(K==D-1)top=min(top,v);
        if constexpr(K&1)top=min(top,(lim-1-S)/3);
        if constexpr(K%2||K<D-1)top=min(top,(lim-1-S-min(v-1,N/50))/2);
        for(int t=v;t<=top;++t){
            int b=(! (K%2) && K==D-1)?peak:max(peak,S+2*t+(K%2?t:min(v-1,N/50)));
            int rp=t==x?rep+1:1;
            auto ww=w/(t*rp);
            if constexpr(K==D-1){
                int s=S+t;
                buckets[s*lim+b]+=ww;
                a0[s]=min(a0[s],b);a1[s]=max(a1[s],b);
            }else collect<K+1>(S+t,t,rp,ww,b);
        }
    }
    static constexpr int m=D-2;
    static constexpr I prob=100000;
    I weights[m];
    // Eulerian slice probability times the conditional reciprocal-density bound.
    void set_weights(int S){
        for(int l=0;l<m;l++){
            constexpr int factorial[]={1,1,2,6,24,120};
            constexpr int A[6][5]={{},{},{1,1},{1,4,1},{1,11,11,1},{1,26,66,26,1}};
            I n=m*(m-l), h=S*(m+1);
            I ratio=2*h*h+2*m*n*h+m*(m+1)*n*n;
            weights[l]=prob*A[m][l]*ratio/(2*h*h*factorial[m]);
        }
    }
    // The response depends on the combined index S+l, plus i,k,v.
    I row(int i,int H,int u){
        int high=u+B+1;
        int last=min(min(C/50,B*(v-1)),(8*C-H-1)/12-i-1);
        if constexpr(D%2)last=last_odd(last,i,high,C,B*v);
        int first=max(B*k0,(H-4*C)/4-i+1);
        first=max(first,(H-8*u)/104+1);
        I ret=0;
        for(int r=first;r<last;++r){
            int level=min(T(i+r,C),T(i+r+2,C));
            int E=H;
            if constexpr(D%2){
                E=max(E,8*(high+3*(r+1)));
                if(level<=8*(high+B*v+r+1))continue;
            }
            if(level<=E)continue;
            I a=(M*(H-8*u-8*r)+8*r-1)/(8*r);
            if constexpr(D%2)a=max(a,2*M);
            if(a>=L)continue;
            assert(a>=M);
            I b=min(L,a+M*(level-E)/(8*(r+1)));
            I diff=max(I(0),(D%2?f[b]-f[a]:F[a]-F[b])-2*ERR);
            ret+=prob*diff/(r*(r+1));
        }
        return W(ret)*2*C/(7*(2*i+1));
    }
    W run(){
        W ans=0;
        const int cols=(C/4-C/5+1);
        vector<I> memo((lim+m)*cols);
        vector<int> stamp((lim+m)*cols);
        for(k=v;k<=(D==4?v:N/8);++k){
            for(int j=k;j<=36*N/200;j++){
                int peak=max(2*j+min(v-1,N/50),j+3*k);
                if(peak>=lim)break;
                int rp=1+(j==k);
                if constexpr(D==4){
                    if(v!=k)continue;
                    int S=j+k;
                    buckets[S*lim+peak]+=seed(j,N,k,rp);
                    a0[S]=min(a0[S],peak);
                    a1[S]=max(a1[S],peak);
                }else collect<4>(j+k,k,rp,seed(j,N,k,rp),peak);
            }
            for(int s=0;s<lim;s++){
                if(a1[s]<a0[s])continue;
                set_weights(s);
                auto* p=&buckets[s*lim];
                for(int b=a0[s]+1;b<=a1[s];b++)p[b]+=p[b-1];
                for(int i=max(C/5,C/4-B*(v-1)+1);i<C/4;i++){
                    int L0=max(4*(C+i+1),5*C-3*B*k);
                    int cap=(L0-8*(i+1)-1)/(8*B);
                    if(cap<a0[s])break;
                    int H=max({4*(C+i+1),5*C-3*B*(k-1),8*C-12*(i+B*(v-1))});
                    W raw=0;
                    for(int l=0;l<m;l++){
                        int pos=(s+l)*cols+(i-C/5),key=H;
                        if(stamp[pos]!=key){
                            stamp[pos]=key;
                            memo[pos]=row(i,H,i+B*(s+l-m));
                        }
                        raw+=W(weights[l])*memo[pos];
                    }
                    I credit=raw/prob;
                    if(credit==0) continue;
                    W w=combined(p[min(cap,a1[s])],i,C);
                    ans+=W(credit)*w/scale;
                }
                fill(p+a0[s],p+a1[s]+1,Mass<W>{});
                a0[s]=lim;a1[s]=-1;
            }
        }
        return ans;
    }
};
template<int D>
struct Long{
    int N,C,B,k,v,k0,lim;
    vector<Mass<W>> buckets;
    vector<int> a0,a1;
    Long(int n,int b,int vv,int cut):N(n),C(n*b),B(b),v(vv),k0(cut),lim(n*17/40+1),
        buckets(lim*lim),a0(lim,lim),a1(lim,-1){}
    // K is the middle position being inserted. Indices are upper endpoints.
    template<int K>
    void collect(int S,int x,int rep,Mass<I> w,int peak,int ev){
        int top=min(x,lim-1-S-(D-1-K+(D==8?2:1))*v);
        if constexpr(K==D-1)top=min(top,v);
        if constexpr(K&1)top=min(top,(lim-1-S)/3);
        top=min(top,(lim-1-S-(D==8?v:0))/2);
        for(int t=v;t<=top;++t){
            int b=K%2?max(peak,S+3*t):peak;
            int e=(K%2||K==8)?ev:max(ev,S+2*t);
            int rp=t==x?rep+1:1;
            auto ww=w/(t*rp);
            if constexpr(K==D-1){
                int s=S+t;
                int last=v;
                if constexpr(D==9)last=v-1;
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
            I n=(D==8?R6[l]:R7[l]);
            I Y=1000LL*S;
            I gain=1000000000;
            for(int t=0;t<m;t++)gain=gain*Y/(Y-n);
            weights[l]=gain*(D==8?A6[l]:A7[l])/((D==8?720LL:5040LL)*10000);
        }
    }
    struct Entry{int id=-1;I value=0;};
    vector<Entry> memo;
    // The slice-dependent argument uses n=S-m+ell, independent of other indices.
    I component(int i,int H,int n){
        int u=i+B*n,high=u+B+1;
        int last=min(B*(v-1),(8*C-H-1)/12-i-1);
        if constexpr(D==9)last=last_odd(last,i,high,C,B*v);
        int first=max(B*k0,(H-4*C)/4-i+1);
        first=max(first,(H-8*u)/104+1);
        I ret=0;
        for(int r=first;r<last;++r){
            int level=min(T(i+r,C),T(i+r+2,C));
            int E=H;
            if constexpr(D==9)E=max(E,8*(high+3*(r+1)));
            if constexpr(D==9)if(level<=8*(high+B*v+r+1))continue;
            if(level<=E)continue;
            I a=(M*(H-8*u-8*r)+8*r-1)/(8*r);
            if constexpr(D==9)a=max(a,2*M);
            if(a>=L)continue;
            assert(a>=M);
            I b=min(L,a+M*(level-E)/(8*(r+1)));
            I diff=max(I(0),(D==9?f[b]-f[a]:F[a]-F[b])-2*ERR);
            ret+=prob*diff/(r*(r+1));
        }
        return ret;
    }
    I row(int i,int H,int S){
        W ret=0;
        for(int l=0;l<m;l++){
            int n=S-m+l;
            auto &e=memo[(i-C/5)+n*(C/4-C/5+1)];
            if(e.id!=H){ e.id=H;e.value=component(i,H,n); }
            ret+=W(weights[l])*e.value;
        }
        return ret*2*C/(prob*7*(2*i+1));
    }
    W run(){
        W ans=0;
        memo.assign((C/4-C/5+1)*(lim+m),Entry{});
        for(k=v;k<=N/8;++k){
            for(int j=k;j<=36*N/200;j++){
                int peak=j+3*k;
                if(peak>=lim)break;
                int rp=1+(j==k);
                collect<4>(j+k,k,rp,seed(j,N,k,rp),peak,2*j);
            }
            // Sum the masses z of all admitted middle tuples by threshold b.
            for(int s=0;s<lim;s++){
                if(a1[s]<a0[s])continue;
                set_weights(s);
                auto* p=&buckets[s*lim];
                for(int b=a0[s]+1;b<=a1[s];b++)p[b]+=p[b-1];
                for(int i=max(C/5,C/4-B*(v-1)+1);i<C/4-1;i++){
                    int L0=max(4*(C+i+1),5*C-3*B*k);
                    int cap=(L0-8*(i+1)-1)/(8*B);
                    if(cap<a0[s])break;
                    int H=max({4*(C+i+1),5*C-3*B*(k-1),8*C-12*(i+B*(v-1))});
                    I credit=row(i,H,s);
                    if(credit==0) continue;
                    W w=combined(p[min(cap,a1[s])],i,C);
                    ans+=W(credit)*w/scale;
                }
                fill(p+a0[s],p+a1[s]+1,Mass<W>{});
                a0[s]=lim;a1[s]=-1;
            }
        }
        return ans;
    }
};

int main(int argc,char **argv){
    if(argc!=6) return 1;
    load(argv[5]);
    tables();
    int D=atoi(argv[1]),N=atoi(argv[2]),B=atoi(argv[3]),cut=atoi(argv[4]),C=N*B;
    assert(D>=4 && D<=9 && N%200==0 && N>=200 && cut<=N/8 && B>=1);
    if(D<=7) assert(N<=3200 && B<=10 && C<=16000 && cut*1000>=N && cut*B>=2);
    else assert(N<=(D==8?2400:1800) && B<=30 && C<=12000 && cut>=3 && cut*B>=6);
    W ans=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:ans)
    for(int vv=cut+2;vv<=min(N/8,17*N/(40*D));++vv){
        if(D==4)ans+=Short<4>(N,B,vv,cut).run();
        if(D==5)ans+=Short<5>(N,B,vv,cut).run();
        if(D==6)ans+=Short<6>(N,B,vv,cut).run();
        if(D==7)ans+=Short<7>(N,B,vv,cut).run();
        if(D==8)ans+=Long<8>(N,B,vv,cut).run();
        if(D==9)ans+=Long<9>(N,B,vv,cut).run();
    }
    assert(ans>=0 && ans<UNIT);
    cout<<D<<" "<<N<<" "<<B<<" "<<cut<<" "<<I(ans)<<endl;
}

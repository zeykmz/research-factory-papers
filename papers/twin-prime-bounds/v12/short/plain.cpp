// Independent pointwise computation from v10/moment/reflect.cpp.
// Only D=4,5 use this check. All compared values use the signed table.
#ifdef NDEBUG
#error Assertions are required
#endif
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <omp.h>

using std::min;
using std::max;
using I=std::int64_t;
using Z=__int128;
constexpr int mesh=200000, top=12*mesh;
constexpr I Q=1000000000000LL;
I positive[top+1],negative[top+1];
void prepare(){
    // The signed tables hold f and -F. Use individual endpoints and
    // twice the strict interior, instead of updating by consecutive pairs.
    Z a=Z(4)*Q*mesh, b=2*Q;
    for(int k=mesh;k<=top;k++){
        int p=k-mesh;
        Z head=k>3*mesh?positive[p]:0;
        negative[k]=-((a+head)/(2*k));
        a+=2*head;
        if(k>2*mesh){
            Z end=-negative[p];
            positive[k]=(b+end)/(2*k);
            b+=2*end;
        }
    }
    assert(negative[mesh]==-2*Q && positive[2*mesh]==0);
}
int weight[1000];
struct Levels {
    // Losses from the cusp 5*N in units 1/(8*N).
    int a=1000000,b=1000000,middle=1000000,corner=1000000;
    void add(int single,int center2,int high){
        b=min(b,max(a,single));a=min(a,single);
        middle=min(middle,center2);corner=min(corner,high);
    }
    int reflected(){return min(a+b,middle);}
};
struct Subset {
    int x,n,lower,upper; // left sum, size, complementary square maxima
};
struct List {
    int size=0;
    Subset states[64];
};
struct Interval {
    int lo,hi,x,y;
};
struct Pair {int single,both;};

inline int loss(int distance){
    return max(4*distance,-12*distance);
}
inline I ceildiv(I x,I d){
    return (x+d-1)/d;
}

template<int D> struct Grid {
    static constexpr bool odd=D%2;
    static constexpr int K=D-1;
    int N,cusp,cap,cut,klo,khi;
    int g;
    I count0=0;
    I *function=odd?positive:negative;
    // Last admissible selected sum X for a complementary square maximum m.
    // T(X)>8(X+m) iff X+2*m<N and 5*X+2*m<2*N.
    int bound[16000];
    Grid(int n,int lo,int hi):N(n),cusp(N/4),cap(5*N),cut(N/50),klo(lo),khi(hi){
        assert(200<=N&&N%200==0&&N<=(D==4?4800:D==5?2000:D==6?1000:800));
        assert(cut<=klo&&klo<khi&&khi<=N/8);
        for(int m=0;m<16000;m++)bound[m]=min(N-2*m-1,(2*N-2*m-1)/5);
    }
    void add(Levels& s,int x,int n,bool end=true){
        int h=cusp-x;
        s.add(max({0,4*(h-n),-12*h}),loss(2*h-n),end?loss(h-n):1000000);
    }
    I payment(int z,int s,int a,int p,int u,int v,bool distinct,Z factor){
        const int baseline=odd?min(a,cap-8*(s+K+3*(z+1))):a;
        const int amount=baseline-u;
        if(amount<=0)return 0;
        I start=max<I>((1+int(odd))*mesh,ceildiv(I(cap-a-8*s)*mesh,8*z)-mesh);
        if(start>=top)return 0;
        I finish=min<I>(top,start+I(amount)*mesh/(8*(z+1)));
        I increment=function[finish]-function[start]-50;
        if(increment<=0)return 0;
        count0++;
        return (Z(increment)*10*g*N)/(factor*(z+1)*(z+1));
    }
    I terminal(const List& list,int sum,int last,Levels old,Z factor,int run,bool distinct){
        int h=cap-old.a-8*sum;
        int lo=max(cut,h/104), hi=last;
        if constexpr(odd)hi=min(hi,(cap-8*(sum+K))/24-1);
        if(lo>hi)return 0;
        int p=2*old.a;
        if(!p)return 0;
        // For a selected old sum x with n-1 old entries, let
        // x+z be the left endpoint. Its doubled midpoint loss is
        // loss(2*(cusp-x-z)-n).  Strictly less than p is necessary
        // to improve a reflected pair, and is the masks criterion
        // used in the inherited moment estimator.
        const int back=(p-1)/12,front=(p-1)/4;
        Interval todo[64];int count=0;
        int first=hi+1,end=lo-1;
        for(int i=0;i<list.size;i++){
            auto e=list.states[i];
            if(!e.n)continue;
            int x=cusp-e.x,n=e.n+1;
            int stop=min(min(hi,bound[e.upper]-e.x-n),x+((back-n)>>1));
            int begin=max(lo,x-((front+n)>>1));
            if(stop<begin)continue;
            todo[count++]={begin,stop,x,x-n};
            first=min(first,begin);
            end=max(end,stop);
        }
        if(!count)return 0;
        Pair envelope[600];
        assert(0<=first&&end<600);
        for(int j=first;j<=end;j++)envelope[j]={cap,2*cap};
        for(int m=0;m<count;m++){
            auto t=todo[m];
            for(int j=t.lo;j<=t.hi;j++){
                int l=loss(t.x-j),r=loss(t.y-j);
                envelope[j].single=min(envelope[j].single,max(l,r));
                envelope[j].both=min(envelope[j].both,l+r);
            }
        }
        I amount=0;
        for(int j=end;j>=first;j--){
            auto q=envelope[j];
            if(q.both>=p)continue;
            amount+=payment(j,sum,old.a,p,q.single,q.both,distinct&&j<last,
                            j<last?factor:factor*(run+1));
        }
        return amount;
    }
    template<int R>
    I descend(const List& input,int sum,int previous,Levels old,Z denominator,int run,bool distinct){
        if constexpr(R==K){
            return terminal(input,sum,previous,old,denominator,run,distinct);
        }else{
            int zmax=previous;
            if constexpr(R==4)zmax=min(zmax,(cap-8*(sum+R)-1)/24-1);
            if constexpr(R==5)zmax=min(zmax,(cap-1)/8-sum-6-3*(cut+1));
            I result=0;
            for(int z=zmax;z>=cut;z--){
                Levels now=old;
                List output;
                for(int w=0;w<input.size;w++){
                    auto e=input.states[w];
                    int t=e.x+z;
                    if(t<=bound[e.lower]){
                        bool take=e.n>0;
                        if constexpr(R==3)take=take&&w!=4&&w!=7;
                        if(take)add(now,t,e.n+1,t+e.n+1<=bound[e.upper]);
                        if(t+cut<=bound[e.lower])
                            output.states[output.size++]={t,e.n+1,e.lower,e.upper};
                    }
                    int c=sum-e.x+2*z;
                    int m=max(c,e.lower);
                    if(e.x+cut<=bound[m]){
                        int v=max(c+R-e.n+2,e.upper);
                        output.states[output.size++]={e.x,e.n,m,v};
                    }
                }
                if(!output.size||now.reflected()==0)continue;
                if constexpr(R==4)if(now.corner>=cap-8*(sum+R+3*(z+1)))continue;
                int rep=z==previous?run+1:1;
                result+=descend<R+1>(output,sum+z,z,now,denominator*(z+1)*rep,rep,distinct&&rep==1);
            }
            return result;
        }
    }
    I triple(int t,int u,int v){
        int total=t+u+v;
        Levels root;
        int x=3*v,y=16*u-3*N;
        root.add(max(x,y),max(2*x+3,2*y+16),max(x+3,y+16));
        add(root,t,1);
        add(root,t+u,2);
        add(root,total,3);
        if(t+v<=bound[2*u])add(root,t+v,2,t+v+2<=bound[2*u+2]);
        if(u+v<=bound[2*t])add(root,u+v,2,u+v+2<=bound[2*t+2]);
        if(!root.reflected()||root.corner>=cap-8*(total+2*v+5))return 0;
        List states;
        // Each row is an explicit selection among t,u,v. The only
        // complement maxima of size two are max(2a,a+2b).
        states.size=8;
        states.states[0]={0,0,max({2*t,t+2*u,t+u+2*v}),max({2*t+2,t+2*u+3,t+u+2*v+4})};
        states.states[1]={t,1,max(2*u,u+2*v),max(2*u+2,u+2*v+3)};
        states.states[2]={u,1,max(2*t,t+2*v),max(2*t+2,t+2*v+3)};
        states.states[3]={t+u,2,2*v,2*v+2};
        states.states[4]={v,1,max(2*t,t+2*u),max(2*t+2,t+2*u+3)};
        states.states[5]={t+v,2,2*u,2*u+2};
        states.states[6]={u+v,2,2*t,2*t+2};
        states.states[7]={total,3,0,0};
        if constexpr(K==3){
            states.states[4].n=0;
            states.states[7].n=0;
        }
        int run=u!=v?1:t==u?3:2;
        I denom=I(1)*(t+1)*(u+1)*(v+1)*(1+(t==u))*run;
        return descend<3>(states,total,v,root,denom,run,t!=u&&u!=v);
    }
    void run(){
        I total=0;
        for(int u=cut;u<N/5;u++){
            for(int t=min(cusp-1,N-4*u-1);t>=u;t--){
                g=weight[t*1000/N]+weight[u*1000/N]-100000;
                if(g<=0)continue;
                int last=min({khi-1,u,((cap-1)/8-t-u-5)/3});
                for(int v=last;v>=klo;v--)total+=triple(t,u,v);
            }
        }
        printf("%d %d %lld %lld\n",D,N,(long long)count0,(long long)total);
    }
};
int main(int argc,char**argv){
    assert(argc==3);
    int d=std::atoi(argv[1]),n=std::atoi(argv[2]);
    int h,k,w,start=0;
    assert(scanf("%d",&h)==1&&h==100000);
    while(scanf("%d%d",&k,&w)==2){
        assert(start<k && k<=1000);
        std::fill(weight+start,weight+k,h);
        h=w; start=k;
    }
    assert(start==1000 && h==0);
    prepare();
    int lo=n/50,hi=3*n/25;
    switch(d){
        case 4:Grid<4>(n,lo,hi).run();break;
        case 5:Grid<5>(n,lo,hi).run();break;
        default:return 1;
    }
}

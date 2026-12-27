// Reconstruct the two sums by middle coordinate, explicit masks and terminal ranges.
// Use C++17, OpenMP and signed 128-bit arithmetic. Enable assertions.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <map>
using std::min;
using std::max;
using I=std::int64_t;
using Z=__int128;
constexpr I Q=1000000000000LL;
constexpr int M=200000,L=12*M;
constexpr I B=I(1)<<30;
I neg[L+1],pos[L+1];
int weight[50];
// Compute -F and f from the two endpoints and twice the interior,
// instead of updating a sum of consecutive trapezoids.
void init(const char* path){
    Z a=Z(4)*M*Q,b=2*Q;
    for(int j=M;j<=L;j++){
        int i=j-M;
        I y=(j<=3*M)?0:pos[i];
        neg[j]=-I((a+y)/(2*j));
        a+=2*y;
        if(j>2*M){
            I x=-neg[i];
            pos[j]=I((b+x)/(2*j));
            b+=2*x;
        }
    }
    assert(neg[M]==-2*Q&&pos[2*M]==0);
    std::ifstream in(path);
    int k,v;
    assert(in>>v&&v==100000);
    std::map<int,int> pieces={{0,v}};
    while(in>>k>>v){
        assert(k>pieces.rbegin()->first&&v>=0&&v<=pieces.rbegin()->second);
        pieces.emplace(k,v);
    }
    assert(in.eof()&&pieces.at(1000)==0);
    for(int i=0;i<50;i++){
        auto last=std::prev(pieces.upper_bound(5*i));
        assert(std::next(last)->first>=5*(i+1));
        weight[i]=last->second;
    }
}
struct Selection {
    int x=0,n=0,skip=0,other=0,lo=0,hi=0;
    void take(int k){x+=k;n++;}
    void leave(int k){
        lo=max(lo,skip+2*k);
        hi=max(hi,skip+other+2*(k+1));
        skip+=k;other++;
    }
};
// Evaluate levels via losses from the cusp 5N.
struct Levels {
    int P=0,A=0,V=0;
    void observe(Selection choice,int N,bool original){
        const int a=choice.x,b=a+choice.n;
        auto peak=[=](int z){
            int h=N-4*z;
            return 5*N-(h>=0?h:-3*h);
        };
        int low=peak(a),high=peak(b);
        V=max(V,min({low,high,8*(N-choice.hi)}));
        // The only conditional original choices have two selected indices
        // and one skipped index at length three.
        bool conditional=choice.n==2&&choice.other==1;
        if(!original&&!conditional)return;
        int top=peak(std::clamp(N/4,a,b));
        if(!conditional){
            P=max(P,top);A=max(A,high);
        }else{
            auto allowed=[=](int x,int m){return x+2*m<N && 5*x+2*m<2*N;};
            if(allowed(a,choice.lo))P=max(P,min(top,8*(N-choice.lo)));
            if(allowed(b,choice.hi))A=max(A,high);
        }
    }
};
struct Record { Z a=0,b=0; };
Record ledger[50][50];
constexpr Z LIMIT=Z(1)<<121;
I improvement(int start,int rise,int z,const I* table){
    assert(start>=M&&start<L&&rise>0);
    I stop=min<I>(L,start+I(M/8)*rise/(z+1));
    return max<I>(0,table[stop]-table[start]-50);
}
void compute(int N){
    assert(N%200==0&&200<=N&&N<=8000);
    const int step=N/200;
    int fourCap=3*N/25;
    #pragma omp parallel for schedule(dynamic,1)
    for(int u=N/4-1;u>=step;u--){
        int j=u/step;
        Record local[50];
        for(int t=N/4-1;t>=u;t--){
            const int i=t/step;
            I g=weight[i]-(100000-weight[j]);
            if(g<=0)continue;
            // Prefix positions t,u. Retain each selection at the position of its last take.
            Selection pair[4];
            Levels root;
            for(int mask=0;mask<4;mask++){
                Selection &q=pair[mask];
                if(mask&1){
                    q.take(t);
                    if(mask==1)root.observe(q,N,true);
                }else q.leave(t);
                if(mask&2){
                    q.take(u);root.observe(q,N,mask==3);
                }else q.leave(u);
            }
            I pre=I(2*u+1)*(2*t+1)*(u==t?2:1);
            Z factor=Z(40)*B*N*g;
            for(int v=min(fourCap-1,u);v>=step;v--){
                int s=t+u+v;
                Levels lv=root;
                int special=max(3*v,16*u-3*N);
                lv.P=max(lv.P,5*N-special);
                lv.A=max(lv.A,5*N-max(3*v+3,16*u+16-3*N));
                Selection triples[8];
                for(int a=0;a<4;a++){
                    triples[a]=pair[a];triples[a].leave(v);
                    triples[a+4]=pair[a];triples[a+4].take(v);
                    lv.observe(triples[a+4],N,a==3);
                }
                const int lower=8*(s+2*v),upper=lower+40;
                assert(lv.A<=lv.P&&lv.P<=5*N);
                if(lv.P<=lower){
                    if(v<u&&lv.V>upper){
                        auto q=improvement(2*M,lv.V-upper,v,pos);
                        local[i].b+=factor*q/(I(v)*(v+1)*pre);
                    }
                    continue;
                }
                if(lv.A<=upper||lv.P==5*N||v==step)continue;
                // For each earlier selection, scan only terminal indices where
                // both arms and the complement test can beat the incumbent.
                int bottom=max(step,1+(lv.P-8*s)/104);
                if(bottom>=v)continue;
                int floorLevel=max(lv.P,lv.V);
                int value[960];
                assert(v<=960);
                std::fill(value+bottom,value+v,floorLevel);
                int begin=lv.V>lv.P?bottom:v,end=lv.V>lv.P?v:bottom;
                int first=floorLevel/4-N+1,last=(8*N-floorLevel-1)/12;
                for(auto a:triples){
                    int cap=8*(N-a.hi);
                    if(cap<=floorLevel)continue;
                    int from=max(bottom,first-a.x),to=min(v,last-a.x-a.n);
                    if(from>=to)continue;
                    begin=min(begin,from);end=max(end,to);
                    int line=4*(N+a.x),back=8*N-12*(a.x+a.n+1);
                    #pragma omp simd
                    for(int k=from;k<to;k++)value[k]=max(value[k],min(cap,min(line+4*k,back-12*k)));
                }
                I den=pre*(2*v+1)*(u==v?(t==v?3:2):1);
                I znum=I(M/8)*(lv.P-8*s);
                for(int k=end-1;k>=begin;--k)if(value[k]>lv.P){
                    int start=int((znum-1)/k+1)-M;
                    assert(start>M);
                    if(start>=L)continue;
                    I q=improvement(start,value[k]-lv.P,k,neg);
                    local[i].a+=2*factor*q/(I(k)*(k+1)*den);
                }
            }
        }
        #pragma omp critical
        for(int i=j;i<50;i++){
            ledger[i][j].a+=local[i].a;
            ledger[i][j].b+=local[i].b;
            assert(ledger[i][j].a<LIMIT&&ledger[i][j].b<LIMIT);
        }
    }
    Z a=0,b=0;
    for(int i=0;i<50;i++)for(int j=0;j<=i;j++){
        auto v=ledger[i][j];
        assert(v.a>=0&&v.b>=0&&v.a/B<INT64_MAX&&v.b/B<INT64_MAX);
        a+=v.a/B;b+=v.b/B;
        if(v.a/B||v.b/B)std::printf("%d %d %lld %lld\n",i,j,(long long)(v.a/B),(long long)(v.b/B));
    }
    assert(a+b<INT64_MAX);
    std::fprintf(stderr,"%d %lld %lld %lld\n",N,(long long)a,(long long)b,(long long)(a+b));
}
int main(int argc,char**argv){
    assert(argc==3);
    init(argv[1]);
    compute(std::atoi(argv[2]));
}

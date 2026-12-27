// Independent evaluation of the continuous definitions at rational points.
#include <array>
static int sampled=0,omissions=0,strict_fail=0;
static bool have_earlier=false;
static long long exclusion_tests=0;
using std::array;
struct Oracle {
    int n;
    array<int,8> y;
    int t(int a) const {return min(4*(n+a),8*n-12*a);}
    // Record the selected sum and the complement maximum before the last selected slot.
    array<int,2> split(int mask) const {
        int last=31-__builtin_clz((unsigned)mask);
        int selected=0,others=0,test=0;
        for(int a=0;a<=last;++a){
            if((mask>>a)&1)selected+=y[a];
            else {test=max(test,others+2*y[a]);others+=y[a];}
        }
        return {selected,test};
    }
    array<int,4> shape() const {
        array<int,4> h={0,0,0,0};
        int current=min(5*n-3*y[2],8*n-16*y[1]);
        int prefix=0;
        for(int a=0;a<8;++a){
            prefix+=y[a];
            if(a<2)continue;
            // All selected sets over the current prefix, grouped by last selected position.
            for(int mask=1<<a;mask<(2<<a);mask++){
                auto [A,mc]=split(mask);
                if(a==7)continue;
                if(a==2 && mask==7)current=max(current,t(A));
                if(__builtin_popcount((unsigned)mask)<2)continue;
                if(a==3&&(mask==12||mask==15))continue;
                if(8*(A+mc)<t(A))current=max(current,t(A));
            }
            if(a==2)current=max({current,t(y[0]),t(y[0]+y[1])});
            if(a<7&&a%2==0){
                assert(current>8*(prefix+2*y[a]));
                h[(a-2)/2]=current;
            }
        }
        for(int mask=1;mask<256;mask++){
            auto [A,mc]=split(mask);
            current=max(current,min(t(A),8*(n-mc)));
        }
        h[3]=current;
        return h;
    }
};
static void examine(int z,int P,int child,int inherited,int p,int score_start,int score_end){
    bool omit=inherited>P;
    if(hit>4 && (hit%12347)!=0 && (!omit || have_earlier))return;
    ++sampled;
    int base=0,div=1;
    for(int a=1;a<=7;a++){
        int equal=1;
        for(int b=1;b<a;b++)equal+=(x[a]==x[b]);
        div*=equal;
        base+=x[a];
    }
    assert(div==p);
    // No selected v6 cube can have a positive-width intersection with this projection.
    for(int a=128;a<160;a++)for(int b=80;b<=a;b++)for(int c=28;c<84;c++)if(cut[a][b][c]){
        int q[]={a,b,c}; bool disjoint=false;
        for(int l=0;l<3;l++){
            disjoint|=(800*(x[l+1]+1)<=q[l]*N || (q[l]+1)*N<=x[l+1]*800);
        }
        assert(disjoint);
        ++exclusion_tests;
    }
    Oracle lo{N,{}},hi{N,{}};
    for(int j=0;j<8;j++){
        lo.y[j]=j<7?x[j+1]:z;
        hi.y[j]=lo.y[j]+1;
    }
    int parent=max({4*(N+x[1]+1),min(5*N-3*x[3],8*N-16*x[2])});
    int full=0,shorter=0,oldchild=0;
    for(int m=1;m<256;m++){
        auto [a,c]=lo.split(m);
        auto [b,d]=hi.split(m);
        int v=min({lo.t(a),lo.t(b),8*(N-d)});
        full=max(full,v);
        if(m<128)shorter=max(shorter,v);
        if(m>128 && 8*(b+d)<lo.t(b))oldchild=max(oldchild,min(lo.t(a),lo.t(b)));
        if(m>=128 || m==12 || m==15 || __builtin_popcount((unsigned)m)<2)continue;
        int high=max(lo.t(a),lo.t(b));
        if(4*a<=N&&4*b>=N)high=5*N;
        if(m==3||m==7)parent=max(parent,high);
        else if(8*(a+c)<lo.t(a))parent=max(parent,min(8*(N-c),high));
    }
    assert(P==parent && child==full && inherited==shorter);
    // Every point in a 2^8 grid of cell endpoints that respects the weak order.
    for(int pattern=0;pattern<256;pattern++){
        Oracle at=lo;
        bool ok=true;
        int s=0;
        for(int j=0;j<8;j++){
            at.y[j]+=(pattern>>j)&1;
            if(j>0&&at.y[j]>at.y[j-1])ok=false;
            s+=at.y[j];
        }
        if(!ok)continue;
        auto h=at.shape();
        assert(h[2]<=P && h[3]>=child);
        assert((I(h[2])-8*s)*M<=I(score_start)*8*at.y[7]);
        assert(I(h[3]-h[2])*M>=I(score_end-score_start)*8*at.y[7]);
    }
    if(omit&&!have_earlier){
        have_earlier=true;
        fprintf(stderr,"Earlier-selection witness %d",N);
        for(int k=1;k<=7;++k)fprintf(stderr," %d",x[k]);
        fprintf(stderr," %d | P=%d old-terminal=%d prior-only=%d child=%d\n",z,P,oldchild,inherited,child);
    }
    omissions+=omit;
    strict_fail+=oldchild<=P;
}

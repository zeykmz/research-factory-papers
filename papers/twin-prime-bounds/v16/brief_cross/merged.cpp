// Independent ordered-section calculation, C++17. Input is the step-weight file.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <limits>
#include <utility>
#include <vector>
using namespace std;
using L=int64_t;
using W=__int128_t;
constexpr int M=200000, endidx=12*M,den=100000;
constexpr L Q=1000000000000LL, base=3333333333333LL;
constexpr int fac[]={1,1,2,6,24,120};
int weight[1000],g[1000][1000];
L F[endidx+1],f[endidx+1];
// H is in 1/60000 units and all endpoints below are multiples of six.
L table[209][6251-5200];
L ceiling(L a,L b){assert(a>=0&&b>0);return (a+b-1)/b;}
L endpoint(int H,int s,bool upper){
    const L a=L(H)*M,b=60*s;
    if(upper){
        L z=F[min<L>(endidx,a/b)]+25;
        return ceiling(1000*z,s);
    }else{
        const L k=ceiling(a,b);
        L z=(k>endidx?f[endidx]:F[k])-25;
        assert(z>0);
        return 1000*z/s;
    }
}
void init(){
    int unit,x=0,t,h,y=den;
    cin>>unit;assert(unit==den);
    while(cin>>t>>h){
        assert(x<t&&t<=1000&&0<=h&&h<=y);
        while(x<t)weight[x++]=y;
        y=h;
    }
    assert(x==1000&&y==0&&weight[120]>0);
    for(int i=120;i<1000;i++)for(int j=120;j<1000;j++)
        g[i][j]=max(0,weight[i]+weight[j]-den);
    // Integrated trapezoid recurrences. The old values at the left
    // endpoints 3 and 2 are exactly the elementary branches.
    W fu=W(4)*Q*M,fl=0;
    for(int i=M;i<=endidx;i++){
        if(i>3*M)fu+=f[i-M]+f[i-M-1];
        if(i>2*M)fl+=F[i-M]+F[i-M-1];
        F[i]=fu/(2*i);f[i]=fl/(2*i);
        assert(F[i]>=0&&F[i]<=2*Q&&f[i]>=0&&f[i]<=2*Q);
    }
    for(int s=40;s<=208;s++)for(int H=31200;H<=37500;H+=6)
        table[s][H/6-5200]=max<L>(0,endpoint(H,s,false)-endpoint(H,s+1,true));
    cerr<<"F12 f12 "<<F[endidx]<<' '<<f[endidx]<<'\n';
}

struct Row{
    L all=0,positive=0;
    W first=0,direct=0,best=0;
    void add(const Row& a){
        all+=a.all;positive+=a.positive;
        first+=a.first;direct+=a.direct;best+=a.best;
    }
    void check()const{
        assert(positive>=0&&positive<=all&&first>=0&&direct>=0);
        assert(best>=first&&best>=direct&&best<=first+direct);
        assert(best<=numeric_limits<L>::max());
    }
    void print(ostream& out)const{
        check();
        out<<all<<' '<<positive<<' '<<L(first)<<' '<<L(direct)<<' '<<L(best)<<'\n';
    }
};
template<int R>
struct Enumerator{
    int k[R],j;
    L visited=0,checked=0;
    Row current;
    L brute_force(const vector<pair<int,int>>& values,int D){
        L cost=25*(F[endidx]+25);
        for(int s=40;s<=208;s++){
            int h=30000+30*s;
            if(D>36000)h=max(h,D);
            for(auto [a,b]:values)h=max(h,min(60000-60*(b+s+1),24000+36*(a+s)));
            assert(h>=31200&&h<=37500&&h%6==0);
            cost-=max<L>(0,endpoint(h,s,false)-endpoint(h,s+1,true));
        }
        return cost;
    }
    void credit(int z){
        ++visited;
        constexpr int full=(1<<R)-1;
        int sums[full]={},sizes[full]={};
        pair<int,int> lines[full-1];
        int D=36000;
        for(int m=1;m<full;m++){
            const int prior=m&(m-1);
            sums[m]=sums[prior]+k[__builtin_ctz(unsigned(m))];
            sizes[m]=sizes[prior]+1;
            const int l=sums[m]+max(0,j-R+sizes[m]);
            const int h=sums[m]+min(j,sizes[m]);
            assert(l>=120&&h<=1000&&(h==l+1||h==l+2));
            D=max(D,min(60000-60*h,24000+36*l));
            lines[m-1]={l,h};
        }
        sort(lines,lines+full-1);
        const int fixed=D>36000?D/6:0;
        assert(D%6==0&&D<=37500);
        // At l+s=373 both widths are on the rising arm. At 374
        // both widths are on the falling arm. Sorting l also orders
        // h, since widths are one or two and ties use increasing h.
        int p=0,rise=0,fall=0;
        L bill=25*(F[endidx]+25);
        for(int s=208;s>=40;){
            while(p<full-1&&lines[p].first+s<=373)++p;
            rise=(p==0?0:4000+6*lines[p-1].first);
            fall=(p==full-1?0:9990-10*lines[p].second);
            int stop=(p==full-1?40:max(40,374-lines[p].first));
            for(;s>=stop;s--){
                int top=max(max(fixed,5000+5*s),max(rise+6*s,fall-10*s));
                assert(top>=5200&&top<=6250);
                bill-=table[s][top-5200];
            }
        }
        if(visited<=10||visited%1259==0){
            assert(brute_force({lines,lines+full-1},D)==bill);
            ++checked;
        }
        assert(bill>0);
        L a=max<L>(0,base-bill);
        L b=max<L>(0,base-ceiling(2*Q*60000,D));
        const int V=j==1||j==R-1?1:R==4?4:11;
        W num=W(z)*1000000000*V,bot=W(den)*fac[R-1];
        int tie=0;
        for(int i=0;i<R;i++){
            tie=i>0&&k[i]==k[i-1]?tie+1:1;
            num*=R;
            bot*=tie*(R*k[i]+j);
        }
        W A=(a*num)/bot,B=(b*num)/bot;
        current.all++;
        current.positive+=(a||b);
        current.first+=A;current.direct+=B;current.best+=max(A,B);
    }
    template<int I>
    void append(int remaining,int z){
        const int lower=I==R-1?remaining:k[I-1];
        const int upper=remaining/(R-I);
        for(int a=lower;a<=upper;a++){
            assert(a>=k[I-1]&&a<=640);
            int v=z+weight[a];
            for(int u=0;u<I;u++)v-=g[a][k[u]];
            k[I]=a;
            if constexpr(I==R-1){if(v>0)credit(v);}
            else append<I+1>(remaining-a,v);
        }
    }
    void run(){
        Row total;
        for(j=1;j<R;j++){
            for(k[0]=120;R*k[0]<=1000-j;k[0]++){
                current={};
                append<1>(1000-j-k[0],weight[k[0]]-den);
                if(!current.all)continue;
                total.add(current);
                cout<<R<<' '<<j<<' '<<k[0]<<' ';
                current.print(cout);
            }
        }
        cerr<<"r "<<R<<" checked "<<checked<<" totals ";total.print(cerr);
    }
};
int main(){
    init();
    Enumerator<4>{}.run();
    Enumerator<5>{}.run();
}

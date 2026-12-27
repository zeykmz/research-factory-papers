// Independent profile enumeration and switched terminal quadrature.
// Invocation: ./independent path/to/v9/weights.txt [pilot|full]
#ifdef NDEBUG
#error Assertions must be enabled
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

using std::min;
using std::max;
using Int=std::int64_t;
using Wide=__int128;
constexpr Int ordinate=1000000000000LL;
constexpr Int band=10000000000LL;
constexpr int units=100000;
constexpr int mesh=200000;
constexpr int bottom=36000, peak=37500;
constexpr int last_direct=int((Wide(2)*ordinate*60000-1)/3231367129212LL);
static_assert(last_direct==37135);
constexpr Int initial=3231367129212LL;
std::array<Int,401> vertex;
constexpr int reject=1500000000;

static Int up(Int x,Int y){
    assert(x>0 && y>0);
    return 1+(x-1)/y;
}

struct Sieve {
    std::vector<Int> F;
    void build(){
        F.resize(12*mesh+1);
        std::vector<Int> f(F.size());
        Wide a=Wide(4)*ordinate*mesh;
        Wide b=2*ordinate;
        for(int i=mesh;i<=12*mesh;i++){
            Int end=i<=3*mesh?0:f[i-mesh];
            F[i]=(a+end)/(2*i);
            a+=2*end;
            if(i>2*mesh){
                Int right=F[i-mesh];
                f[i]=(b+right)/(2*i);
                b+=2*right;
            }
            if(i>mesh)assert(F[i-1]>=F[i] && f[i-1]<=f[i]);
        }
        assert(F[mesh]==2*ordinate && F.back()==f.back());
    }
    // A lower value at J or an upper value at K.
    Int endpoint(Int q,Int L,bool lower)const{
        Int rem=L-12000-60*q;
        if(q<107){
            Int arg=lower?up(rem*mesh,60*q):rem*mesh/(60*q);
            assert(mesh<=arg && arg<=12*mesh);
            Int scaled=10*(F[arg]+(lower?-25:25));
            Int den=(q+1)*(q+1);
            return lower?scaled/den:up(scaled,den);
        }
        Int den=rem*(q+1);
        return lower?120000*band/den:up(120000*band,den);
    }
};

static std::array<int,1000> weights;
void read_weights(const char* path){
    std::ifstream f(path);
    int den;
    assert(f>>den && den==units);
    int low=0,end,next;
    while(f>>end>>next){
        assert(low<end && end<=1000 && next>=0 && next<=den);
        std::fill(weights.begin()+low,weights.begin()+end,den);
        low=end;
        den=next;
    }
    assert(f.eof() && low==1000 && den==0 && weights[282]==0);
}

struct Result{
    Int profiles=0,positive=0,active=0,total=0;
    void report(int n,int j,int a)const{
        if(profiles)std::cout<<n<<" "<<j<<" "<<a<<" "<<profiles<<" "<<positive<<" "<<active<<" "<<total<<"\n";
    }
};

template<bool Extended> struct Estimate {
    static constexpr int qmin=Extended?35:107, qmax=Extended?199:194;
    static constexpr int n=qmax-qmin+1;
    using Row=std::array<int,n>;
    std::array<Row,peak-bottom+1> lower;
    std::array<std::array<Row,2>,363> options;
    std::array<std::array<Int,50>,peak-bottom+1> fallback;
    std::array<std::array<Int,50>,peak-bottom+1> terminal{};
    Row joined;
    Estimate(){
        for(int i=125;i<=400;i++){
            Int v=min(60000-60*i,24000+36*i);
            vertex[i]=initial-up(120000*ordinate,v);
        }
        Sieve table;
        if constexpr(Extended)table.build();
        for(int j=0;j<n;j++){
            int q=qmin+j;
            // Center both endpoints by exactly the same integer.
            Int bias=table.endpoint(q,peak,true);
            for(int L=bottom;L<=peak;L++){
                Int x=table.endpoint(q,L,true)-bias;
                assert(x>=0 && x<reject);
                lower[L-bottom][j]=int(x);
            }
            auto candidate=[&](int L){
                if(L<=bottom)return reject;
                assert(L<=peak);
                Int x=table.endpoint(q,L,false)-bias;
                assert(x>=0 && x<reject);
                return int(x);
            };
            for(int t=120;t<363;t++)for(int w=1;w<=2;w++){
                int lo=t+q;
                int high=lo+w+1;
                int K=min(24000+36*lo,60*(1000-high));
                bool place=t>=209 || K>=60*high+12500;
                options[t][w-1][j]=place?candidate(K):reject;
            }
            joined[j]=Extended?candidate(min(36000+30*q,41160-90*q)):reject;
        }
        for(int L=bottom;L<=peak;L++)for(int s=0;s<50;s++){
            Int b=12010+10*s;
            Int a=b-10;
            if(L>3*a){
                auto point=[&](Int t)->Int{
                    if(L<=3*t)return 0;
                    return Int(Wide(4)*ordinate*t*(L-3*t)/((L-t)*(L-t)));
                };
                Int u=min<Int>(3*b,L);
                terminal[L-bottom][s]=Int(Wide(30000)*(point(a)+point(b))*(u-3*a)/(a*u));
            }
            Int gap=max<Int>(0,3*b-L);
            fallback[L-bottom][s]=gap?up(120000*band*gap,(L-b)*(bottom-2*b)):0;
        }
    }
    struct Section{
        int D=bottom;
        bool second_label=false;
        Int chord=0;
        int highest=peak;
        std::array<const Row*,15> extra{};
        int count=0;
        void offer(const Estimate& e,int m,int l,int h,int j,int r){
            if(m==2 && l>=209 && h<=390)second_label=true;
            if(l>=125 && h<=400){
                int bound=min(60*(1000-h),24000+36*l);
                D=max(D,bound);
                if(h>=360 && l<=390 && min(vertex[l],vertex[h])>=0){
                    int right=j*m-r*max(0,j-(r-m)), span=(h-l)*r;
                    assert(0<=right && right<=span);
                    Int low=min(vertex[l],vertex[h]);
                    Int excess=(span-right)*(vertex[l]-low)+right*(vertex[h]-low);
                    Int price=low+excess*(121+j-r)/(121*span);
                    int bound=max(min(24000+36*l,60000-60*l),min(24000+36*h,60000-60*h));
                    if(l<=375 && 375<=h)bound=peak;
                    if(price>chord || (price==chord && bound<highest)){
                        chord=price;
                        highest=bound;
                    }
                }
            }
            if((m==1 || (Extended && m==2)) && l<363){
                assert(l>=120 && h>l && h<=l+2 && count<15);
                extra[count++]=&e.options[l][h-l-1];
            }
        }
    };
    template<int R> void price(const std::array<int,R>& k,int j,int deficit,Result& result)const{
        result.profiles++;
        Section state;
        // A subproduct of four or more labels cannot have high <= 400.
        for(int a=0;a<R;a++){
            state.offer(*this,1,k[a],k[a]+1,j,R);
            for(int b=0;b<a;b++){
                int sum=k[a]+k[b];
                state.offer(*this,2,sum+max(0,j-(R-2)),sum+min(j,2),j,R);
                for(int c=0;c<b;c++){
                    int sum3=sum+k[c];
                    state.offer(*this,3,sum3+max(0,j-(R-3)),sum3+min(j,3),j,R);
                }
            }

        }
#ifdef STRICT_GATE
        if(state.D>last_direct)return;
#endif
        Row best=joined;
        for(int m=0;m<state.count;m++){
            const auto& next=*state.extra[m];
            for(int y=0;y<n;y++)best[y]=min(best[y],next[y]);
        }
        bool cover=state.second_label;
        std::array<int,50> level;
        for(int i=0;i<50;i++)level[i]=max(state.D,36000+5*i);
        for(int v:k){
            if(v<180 || (v>208 && v<390))cover=true;
            if(v<125 || v>=200)continue;
            int u=31200+36*v, t=47930-60*v;
            for(int i=0;i<50;i++)level[i]=max(level[i],min(u+6*i,t-10*i));
        }
        Int direct=max<Int>(0,initial-up(120000*ordinate,state.D));
        Int T=0;
        if(state.chord>direct){
            for(int i=0;i<50;i++)T+=terminal[level[i]-bottom][i];
        }
        Int deduction=max<Int>(0,state.chord-max(T,direct));
        if(state.D<=last_direct)assert(deduction==0);
        Int common=0,extension=0,protected_main=0,protected_rest=0;
        // J>=3b is a prefix because J increases by at most six per band.
        int live=0;
        while(live<50 && level[live]>=36030+30*live)live++;
        int limit=cover?50:live;
        for(int i=0;i<limit;){
            int stop=i+1, L=level[i];
            assert(bottom<=L && L<=peak);
            bool active=i<live;
            while(stop<(active?live:limit) && level[stop]==L)stop++;
            const Row& before=lower[L-bottom];
            int include=(Extended && !active)?n-5:n;
            auto totals=[&](const Row& price){
                Int small=0,large=0;
                constexpr int split=107-qmin;
                for(int y=0;y<split;y++)small+=max(0,price[y]-best[y]);
                for(int y=split;y<include;y++)large+=max(0,price[y]-best[y]);
                return std::array<Int,2>{small,large};
            };
            auto x=totals(before);
            bool other=deduction && state.highest>L;
            auto y=other?totals(lower[state.highest-bottom]):x;
            for(;i<stop;i++){
                Int a=12000+10*i,b=a+10;
                Int width=19080-10*i-30;
                Int div=399*width*width;
                Int mul=399LL*19080*19080+width*width;
                Int below=max<Int>(0,3*a-L),above=max<Int>(0,3*b-L);
                Wide num=Wide(ordinate)*60000*(above*above-below*below);
                Int den=3*a*(L-b)*(bottom-2*b);
                Int spent=Int((num+den-1)/den);
                auto credit=[&](std::array<Int,2> t){
                    Int net=max<Int>(0,t[0]+t[1]-fallback[L-bottom][i]);
                    Int scaled=net*100/(1201+i);
                    Int improved=t[0]+Int(Wide(t[1])*mul/div);
                    Int earned=2000*improved/(a+b);
                    return max(scaled,earned-spent);
                };
                Int scaled=credit(x),safe=other?credit(y):scaled;
                assert(safe<=scaled);
                if(active){common+=scaled;protected_main+=safe;}
                else {extension+=scaled;protected_rest+=safe;}
            }
        }
        Int whole=max(common+extension-deduction,protected_main+protected_rest);
        Int part=max(common-deduction,protected_main);
        if(whole<=0)return;
        result.positive++;
        Int coeff=(j==1 || j==R-1)?1:(R==4?4:11);
        Wide den=Int(units)*(R==4?6:24);
        Wide numer=Wide(deficit)*coeff*1000000000;
        for(int i=0;i<R;i++){
            int multiplicity=1;
            for(int a=0;a<i;a++)multiplicity+=(k[a]==k[i]);
            den*=multiplicity*(R*k[i]+j);
            numer*=R;
        }
        result.total+=Int(numer*whole/den);
        result.active+=Int(numer*part/den);
    }
    template<int R> void collect(int j,int a,Result& row)const{
        // Explicit ordered loops. The last coordinate is always the remainder.
        // A nonpositive increment after adding the penultimate label cannot
        // by itself justify pruning, so evaluate the full deficit at leaves.
        std::array<int,R> k{};
        k[0]=a;
        auto last_two=[&](int low,int sum,int subtotal){
            for(int x=low;x<=sum/2;x++){
                int y=sum-x;
                int z=subtotal+weights[x]+weights[y]-max(0,weights[x]+weights[y]-units);
                for(int p=0;p<R-2;p++){
                    z-=max(0,weights[k[p]]+weights[x]-units);
                    z-=max(0,weights[k[p]]+weights[y]-units);
                }
                if(z<=0)continue;
                k[R-2]=x;
                k[R-1]=y;
                price<R>(k,j,z,row);
            }
        };
        for(int b=a;b<=(1000-j-a)/(R-1);b++){
            k[1]=b;
            int rest=1000-j-a-b;
            int partial=min(0,weights[a]+weights[b]-units);
            if constexpr(R==4){
                last_two(b,rest,partial);
            }else{
                for(int c=b;c<=rest/3;c++){
                    k[2]=c;
                    int z=partial+weights[c]-max(0,weights[a]+weights[c]-units)
                                             -max(0,weights[b]+weights[c]-units);
                    last_two(c,rest-c,z);
                }
            }
        }
    }
    template<int R> void run()const{
        std::array<std::array<Result,250>,R> rows{};
        for(int j=1;j<R;j++)for(int a=120;a*R<=1000-j;a++)collect<R>(j,a,rows[j][a]);
        Result sum;
        for(int j=1;j<R;j++)for(int a=120;a<250;a++){
            const auto& node=rows[j][a];
            node.report(R,j,a);
            sum.profiles+=node.profiles;
            sum.positive+=node.positive;
            sum.total+=node.total;
            sum.active+=node.active;
        }
        std::cerr<<R<<" "<<sum.profiles<<" "<<sum.positive<<" "<<sum.active<<" "<<sum.total<<"\n";
        assert(sum.profiles==(R==4?1567829:7083081));
    }
};

template<bool extended>void compute(){
    static const Estimate<extended> calc;
    calc.template run<4>();
    calc.template run<5>();
}
int main(int argc,char**argv){
    assert(argc==3);
    read_weights(argv[1]);
    std::string mode=argv[2];
    if(mode=="pilot")compute<false>();
    else if(mode=="full")compute<true>();
    else return 1;
    return 0;
}

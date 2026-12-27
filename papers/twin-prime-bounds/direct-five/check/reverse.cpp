// Alternative fifth-depth calculation using the losses from level 5/8.
// Invocation: ./reverse N path/to/weights.txt [optional-positive-cells.tsv]
#ifdef NDEBUG
#error Compile with assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>

using std::min;
using std::max;
using Integer=std::int64_t;
using Wide=__int128;
constexpr Integer UNIT=1000000000000LL;
constexpr int M=100000;
constexpr int level=100000;
constexpr int bins=50;
Integer row[bins][bins]{};
Integer upper[2*M+1]{},lower[2*M+1]{};
std::array<int,bins> weight{};
std::ofstream trace;

void init(const char* path){
    std::ifstream src(path);
    int value;
    assert(src>>value && value==level);
    int start=0,stop,next;
    while(src>>stop>>next){
        assert(stop>start && stop<=1000 && next>=0 && next<=value);
        for(int i=0;i<bins;i++){
            if(start<=5*i && 5*i<stop){
                assert(stop>=5*(i+1));
                weight[i]=value;
            }
        }
        start=stop;
        value=next;
    }
    assert(src.eof() && start==1000 && value==0);
    for(int i=0;i<bins;i++){
        for(int j=0;j<=i;j++){
            if(weight[i]+weight[j]>level)assert((i+1)+4*(j+1)<=200);
        }
    }
    // The two directed sums differ only by their outer summands
    // and one unit on each added upper panel.
    Integer total=0;
    for(int i=1;i<=2*M;i++){
        Integer x=UNIT/(M+i);
        total+=x;
        Integer high=total+UNIT/M-x+i;
        lower[i]=2*Integer(M)*total/(2*M+i);
        upper[i]=2*Integer(M)*high/(2*M+i)+1;
        assert(upper[i]>=lower[i] && lower[i]>=0);
    }
}

struct Partial {
    int selected,count,missing,test;
};
struct Sweep{
    int n,h,c,cut,bin;
    Integer hits=0;
    explicit Sweep(int N) : n(N), h(5*N), c(N/4), cut(N/50), bin(N/200){
        assert(N>=200 && N<=2400 && N%200==0);
    }
    int loss(int x)const{return max(4*(c-x),12*(x-c));}
    // A low-corner failure rules out the conditional pair throughout.
    bool subset(int x,int v)const{
        return x+4*v<n && 5*x+4*v<2*n;
    }
    // Single candidate. Record both a ceiling for H3 and a high
    // corner witness, each via its distance from the cusp.
    bool third(int t,int u,int v,int& floor)const{
        int a=min({loss(t+1),loss(t+u+2),loss(t+u+v+3),
                   max(3*(v+1),16*(u+1)-3*n)});
        floor=max(3*v,16*u-3*n);
        auto best=[&](int x,int width){
            floor=min(floor,loss(max(x,min(c,x+width))));
        };
        best(t,1);
        best(t+u,2);
        best(t+u+v,3);
        auto possible=[&](int x,int omitted){
            if(subset(x,omitted))best(x,2);
            if(subset(x+2,omitted+1))a=min(a,loss(x+2));
        };
        possible(t+v,u);
        possible(u+v,t);
        return a+8*(t+1+u+1+3*(v+1))<h && floor>0;
    }
    // Process each of the first three positions once. An omitted
    // position changes the complement data only for future selections.
    int build(Partial* states,const std::array<int,3>& data,int floor)const{
        int fixed=floor,used=1;
        states[0]={0,0,0,0};
        for(int k:data){
            for(int i=0;i<used;i++){
                Partial p=states[i];
                int x=p.selected+k;
                int count=p.count+1;
                fixed=min(fixed,max({loss(x),loss(x+count),8*p.test-3*n}));
                states[i+used]={x,count,p.missing,p.test};
                states[i].test=max(p.test,p.missing+2*(k+1));
                states[i].missing=p.missing+k+1;
            }
            used*=2;
        }
        return fixed;
    }
    // Mark an entire terminal range by a ramp on either side of the
    // peak. Every z is visited, without a per-mask price cutoff.
    void mark(int* out,int end,int x,int count,int test)const{
        int left=4*(c-x),right=12*(x+count-c),bound=8*test-3*n;
        for(int z=cut;z<=end;z++)
            out[z]=min(out[z],max(bound,max(left-4*z,right+12*z)));
    }
    void prefix(int t,int u,int v,int floor){
        const int a=t/bin,b=u/bin;
        int g=weight[a]+weight[b]-level;
        if(g<=0)return;
        Partial states[8];
        int fixed=build(states,{t,u,v},floor);
        int s=t+u+v;
        int run=(u==v?2+(t==u):1);
        Integer multiplicity=run*(1+(t==u));
        Integer prefix=Integer(t+1)*(u+1)*(v+1)*multiplicity;
        alignas(64) int price[300];
        for(int k=v;k>=cut;k--){
            int bottom=8*(s+k+4+3);
            int end=min(k,(h-1-bottom)/24);
            if(end<cut || 40*end<=h-floor-8*(s+k))continue;
            assert(end<300);
            int standard=fixed;
            // With k as last selected position.
            for(const auto& p:states){
                int x=p.selected+k;
                standard=min(standard,max({loss(x),loss(x+p.count+1),8*p.test-3*n}));
            }
            std::fill(price+cut,price+end+1,standard);
            // With z selected, split by whether k is selected as well.
            for(const auto& p:states){
                mark(price,end,p.selected+k,p.count+2,p.test);
                if(p.count)mark(price,end,p.selected,p.count+1,max(p.test,p.missing+2*(k+1)));
            }
            const int repeated=k==v?run+1:1;
            Integer den=prefix*(k+1)*repeated;
            const Integer start_num=h-floor-8*(s+k);
            for(int z=end;z>=cut;z--){
                int gap=min(floor,h-bottom-24*z)-price[z];
                if(gap<=0)continue;
                Integer excess=max<Integer>(0,start_num-24*z);
                Integer x=(excess*M+8*z-1)/(8*z);
                if(x>=2*M)continue;
                Integer y=min<Integer>(2*M,x+Integer(gap)*M/(8*z+8));
                Integer payable=lower[y]-upper[x];
                if(payable<=0)continue;
                Wide numerator=Wide(payable)*g*n*10;
                Wide denominator=Wide(den)*(z+1)*(z+1);
                if(k==z)denominator*=repeated+1;
                Integer award=numerator/denominator;
                if(award<=0)continue;
                assert(row[a][b]<=std::numeric_limits<Integer>::max()-award);
                row[a][b]+=award;
                hits++;
                if(trace.is_open()){
                    trace<<t<<' '<<u<<' '<<v<<' '<<k<<' '<<z<<' '<<h-floor<<' '
                         <<h-price[z]<<' '<<x<<' '<<y<<' '<<g<<' '<<award<<'\n';
                }
            }
        }
    }
    void run(){
        for(int v=3*n/25-1;v>=cut;v--){
            for(int u=v;u<c;u++){
                for(int t=u;t<c;t++){
                    if(weight[t/bin]+weight[u/bin]<=level)break;
                    int floor;
                    if(third(t,u,v,floor))prefix(t,u,v,floor);
                }
            }
        }
        Wide sum=0;
        for(int a=0;a<bins;a++)for(int b=0;b<=a;b++){
            if(row[a][b]<=0)continue;
            std::cout<<a<<" "<<b<<" "<<row[a][b]<<"\n";
            sum+=row[a][b];
        }
        assert(sum>0 && sum<1000000000000000000LL);
        std::cerr<<n<<" "<<Integer(sum)<<" "<<hits<<"\n";
    }
};
int main(int argc,char** argv){
    assert(argc==3 || argc==4);
    int n=std::atoi(argv[1]);
    init(argv[2]);
    if(argc==4){
        assert(n==200);
        trace.open(argv[3]);
        assert(trace.good());
    }
    Sweep(n).run();
}

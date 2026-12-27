// Second traversal for the chord continuation trials. The input is v9/weights.txt.
// Choose unchanged placements (0), or relaxed placements (1).
#ifdef NDEBUG
#error enable assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
using std::max;
using std::min;
using I=std::int64_t;
using Z=__int128;
using Levels=std::array<std::uint16_t,165>;
constexpr I S=1000000000000LL, M=200000;
constexpr I Cap=3231367129212LL;
constexpr int N=60000;
constexpr int U=100000;

int weight[1000]{};
I F[12*M+1]{},f[12*M+1]{};
struct Rates{
    I low[165],high[165];
};
Rates rates[1501];
Levels children[2][401],both;
I fee[1501][50],charge[1501][50],terminal[1501][50];
I vertex[401];

I up(Z x,I y){
    return static_cast<I>((x+y-1)/y);
}
I price(int n){
    return Cap-up(2*S*N,n);
}
int d(int k){
    return min(60*(1000-k),24000+36*k);
}

void setup(){
    int last=0,v,at,newvalue;
    assert(std::scanf("%d",&v)==1 && v==U);
    while(std::scanf("%d %d",&at,&newvalue)==2){
        assert(last<at && at<=1000 && 0<=newvalue && newvalue<=v);
        for(int i=last;i<at;i++)weight[i]=v;
        last=at;
        v=newvalue;
    }
    assert(last==1000 && v==0);
    for(int i=0;i<=400;i++)vertex[i]=price(d(i));
    Z a=4*Z(S)*M,b=0;
    for(int j=M;j<=12*M;j++){
        if(j>3*M)a+=f[j-M-1]+f[j-M];
        if(j>2*M)b+=F[j-M-1]+F[j-M];
        F[j]=a/(2*j);
        f[j]=b/(2*j);
    }
    for(int idx=0;idx<=1500;idx++){
        int H=36000+idx;
        for(int y=0;y<165;y++){
            I q=y+35;
            I rem=H-60*(q+200);
            if(q>=107){
                I den=rem*(q+1);
                rates[idx].low[y]=1200*S/den;
                rates[idx].high[y]=up(1200*S,den);
            }else{
                I x=rem*M/(60*q), z=up(rem*M,60*q);
                assert(x>=M && z<=12*M);
                rates[idx].low[y]=(10*F[z]-250)/((q+1)*(q+1));
                rates[idx].high[y]=up(10*F[x]+250,(q+1)*(q+1));
            }
        }
        for(int s=0;s<50;s++){
            I left=12000+10*s,right=left+10;
            I l=max<I>(0,3*left-H),r=max<I>(0,3*right-H);
            I x=(H-right)*(36000-2*right);
            fee[idx][s]=up(Z(1200)*S*r,x);
            charge[idx][s]=up(Z(S)*N*(r-l)*(r+l),3*left*x);
            if(H>3*left){
                auto value=[&](I t){
                    return Z(S)*4*t*max<I>(H-3*t,0)/((H-t)*(H-t));
                };
                I end=min<I>(H,3*right);
                auto g=value(left)+value(right);
                terminal[idx][s]=g*(end-3*left)*N/(2*left*end);
            }
        }
    }
}

template<bool Relaxed> void fill_options(){
    for(int y=0;y<165;y++){
        int q=35+y;
        int level=min(30000+(12000+60*q)/2,60000-3*(12500+60*(q+1))/2);
        both[y]=(Relaxed?level>36000:level>=36300)?level:0;
        for(int u=120;u<=400;u++)for(int w=1;w<=2;w++){
            int a=u+q,b=a+w+1;
            int h=min(d(a),d(b));
            bool fit=h>=36300;
            if constexpr(Relaxed)fit=h>36000 && max(60*u,h-60*b)>=12500;
            children[w-1][u][y]=fit?h:0;
        }
    }
}

I eulerian(int n,int j){
    I result=0,sign=1;
    for(int i=0;i<j;i++){
        I x=1;
        for(int k=1;k<n;k++)x*=j-i;
        result+=sign*x;
        sign=-sign*(n-i)/(i+1);
    }
    return result;
}
I factorial(int n){
    I value=1;
    while(n>0)value*=n--;
    return value;
}
struct Record{
    I all=0,used=0,part=0,whole=0;
};
struct Bid{
    I old=0;
    int top=37500;
    void consider(int a,int width,int r,int j,int m,int sum){
        int b=a+width;
        I start=vertex[a],end=vertex[b];
        I c=min(start,end);
        if(a>390 || b<360 || c<0)return;
        I right=m*j+r*(sum-a),length=r*width;
        I w=121-r+j;
        I linear=start*(length-right)+end*right;
        I value=(linear*w+c*length*(121-w))/(121*length);
        int summit=d(a);
        for(int t=a+1;t<=b;t++)summit=max(summit,d(t));
        if(value>old || (value==old && summit<top)){
            top=summit;
            old=value;
        }
    }
};
struct Improvement{
    I first=0,rest=0;
    void add(bool full,I val){
        if(full)first+=val;
        else rest+=val;
    }
};
struct Charges{
    I small,large,tail;
    I price(int i,int root,bool yes)const{
        int at=root-36000;
        I x=large+(yes?tail:0);
        I A=12000+10*i;
        I legacy=max<I>(0,(small+x-fee[at][i])*1000/(A+10));
        Z initial=19080,shifted=initial-30-10*i;
        Z raw=x*(initial*initial*399+shifted*shifted);
        I g=small+I(raw/(399*shifted*shifted));
        return max(legacy,1000*g/(A+5)-charge[at][i]);
    }
};
Charges evaluate(const I* child,int level){
    auto val=rates[level-36000].low;
    I x=0,y=0,z=0;
    for(int k=0;k<72;k++)x+=max<I>(val[k]-child[k],0);
    for(int k=72;k<160;k++)y+=max<I>(val[k]-child[k],0);
    for(int k=160;k<165;k++)z+=max<I>(val[k]-child[k],0);
    return {x,y,z};
}
template<int R,bool Relaxed>
void tuple(const std::array<int,R>& k,int j,Record& out){
    int deficit=-U;
    for(int i=0;i<R;i++){
        deficit+=weight[k[i]];
        for(int a=0;a<i;a++)deficit-=max(0,weight[k[a]]+weight[k[i]]-U);
    }
    if(deficit<=0)return;
    out.all++;
    int direct=36000;
    bool permit=false;
    Levels availability=both;
    Bid line;
    int sums[1<<R]{};
    for(int m=1;m<(1<<R)-1;m++){
        int bits=__builtin_popcount(unsigned(m));
        int pos=__builtin_ctz(unsigned(m));
        sums[m]=sums[m&(m-1)]+k[pos];
        int a=sums[m]+j-min(R-bits,j),b=sums[m]+min(bits,j);
        if(a>=125 && b<=400){
            direct=max(direct,min(d(a),d(b)));
            line.consider(a,b-a,R,j,bits,sums[m]);
        }
        if(bits==1 || (Relaxed && bits==2))
            permit|=(b<=180 || (a>=209 && b<=390));
        if(bits<=2 && a<=400){
            const auto& child=children[b-a-1][a];
            for(int i=0;i<165;i++)availability[i]=max(availability[i],child[i]);
        }
    }
    I cost[165];
    for(int i=0;i<165;i++){
        int h=availability[i];
        cost[i]=h?rates[h-36000].high[i]:100*S;
    }
    int start=-1,end=-1;
    Charges main{},safe{};
    Improvement basic{},paired{};
    I guaranteed=max<I>(0,price(direct)),tally=0;
    for(int i=0;i<50;i++){
        int l=12000+10*i;
        int h=max(direct,(N+l)/2);
        for(int x:k)if(x>=125 && x<=199){
            int value=min(60000-60*(x+1)-(l+10),24000+36*x+3*l/5);
            h=max(h,value);
        }
        tally+=terminal[h-36000][i];
        bool full=h>=3*l+30;
        if(!full && !permit)continue;
        if(start!=h){
            main=evaluate(cost,h);
            start=h;
        }
        I gain=main.price(i,h,full);
        basic.add(full,gain);
        if(guaranteed>=line.old || h>=line.top)paired.add(full,gain);
        else{
            if(end!=line.top){
                end=line.top;
                safe=evaluate(cost,end);
            }
            paired.add(full,safe.price(i,h,full));
        }
    }
    auto increase=[&](I a,I b){
        assert(a>=b);
        I same=max(tally,guaranteed);
        return max(same+a,line.old+b)-max(same,line.old);
    };
    I gross=increase(basic.first+basic.rest,paired.first+paired.rest);
    I part=increase(basic.first,paired.first);
    if(!gross)return;
    ++out.used;
    Z numerator=Z(1000000000)*deficit*eulerian(R,j);
    Z denominator=U*factorial(R-1);
    for(int x:k){
        numerator*=R;
        denominator*=R*x+j;
    }
    for(int i=0;i<R;){
        int a=i++;
        while(i<R && k[i]==k[a])i++;
        denominator*=factorial(i-a);
    }
    out.whole+=numerator*gross/denominator;
    out.part+=numerator*part/denominator;
}

template<int R,bool Relaxed>
void length(){
    Record rows[R][250]{};
    for(int j=1;j<R;j++){
        int sum=1000-j;
        for(int n=sum-120*(R-1);n*R>=sum;n--){
            int left=sum-n;
            for(int p=min(n,left-120*(R-2));p*(R-1)>=left;p--){
                int rem=left-p;
                if constexpr(R==4){
                    for(int q=min(p,rem-120);2*q>=rem;q--){
                        int a=rem-q;
                        tuple<R,Relaxed>({n,p,q,a},j,rows[j][a]);
                    }
                }else{
                    for(int q=min(p,rem-240);3*q>=rem;q--){
                        int pair=rem-q;
                        for(int u=min(q,pair-120);2*u>=pair;u--){
                            int a=pair-u;
                            tuple<R,Relaxed>({n,p,q,u,a},j,rows[j][a]);
                        }
                    }
                }
            }
        }
        for(int i=120;i<250;i++){
            auto x=rows[j][i];
            if(x.all)std::printf("%d %d %d %lld %lld %lld %lld\n",R,j,i,
                (long long)x.all,(long long)x.used,(long long)x.part,(long long)x.whole);
        }
    }
}
template<bool Relaxed> void check(){
    fill_options<Relaxed>();
    length<4,Relaxed>();
    length<5,Relaxed>();
}
int main(int argc,char** argv){
    assert(argc==2);
    setup();
    if(std::atoi(argv[1]))check<true>();
    else check<false>();
}

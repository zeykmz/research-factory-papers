// Independent direct traversal of the v16 ordinary and short domains.
// Compare the previous v15 paid integer with the larger paired-density one.
// Store the eligible increase separately for use in the joint ledger.
// Usage: ordered D N < selected.txt  (C++17, OpenMP, assertions enabled).
// SHORT_FINAL keeps all preceding bins at or above .020 but moves
// the final bin below .020. INDEPENDENT omits the earlier exclusion.
#ifdef SHORT_FINAL
constexpr bool short_final=true;
#else
constexpr bool short_final=false;
#endif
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
#include <cmath>

using std::min;
using std::max;
using I=std::int64_t;
using Z=__int128;
constexpr int mesh=200000, top=12*mesh;
constexpr I Q=10000000000000LL;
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
    assert(-negative[25*mesh/8]+2000==6423067406694LL);
    assert(negative[top]+positive[top]==0);
}

constexpr I baseMass=100000000;
struct Amount{
    I prior=0,now=0;
    Amount& operator+=(const Amount& b){prior+=b.prior;now+=b.now;return *this;}
};
struct Total{
    I prior=0,now=0,gain=0;
};
bool selected[200][200][100]={};
bool marked[50][50]={};
void selection(){
    int i,j,k,count=0,seen=0;
    while(scanf("%d %d %d",&i,&j,&k)==3){
        assert(128<=i && i<160 && 80<=j && j<=i && 28<=k && k<=83 && k<=j);
        assert(!selected[i][j][k]);
        selected[i][j][k]=true;
        if(!marked[i/4][j/4])seen++;
        marked[i/4][j/4]=true;
        ++count;
    }
    assert(feof(stdin)&&count==3490&&seen==63);
}
bool clear_cell(int t,int u,int v,int N){
    if(!marked[200*t/N][200*u/N])return true;
    for(int i=800*t/N;i<=(800*t+799)/N;i++)
        for(int j=800*u/N;j<=(800*u+799)/N;j++)
            for(int k=800*v/N;k<=(800*v+799)/N;k++)
                if(selected[i][j][k])return false;
    return true;
}
// (k+1)*(2/d+2/(3*d^3)) = 1+(3*d^2+d+1)/(3*d^3).
inline I lift(I m,int k){
    I a=2*k+1;
    return m+m*(3*a*a+a+1)/(3*a*a*a);
}
struct Levels {
    // Losses from the cusp 5*N in units 1/(8*N).
    int a=1000000,b=1000000,middle=1000000,corner=1000000,worst=1000000;
    void add(int single,int center2,int high,int far){
        b=min(b,max(a,single));a=min(a,single);
        middle=min(middle,center2);corner=min(corner,high);worst=min(worst,far);
    }
    int reflected()const{return min(a+b,middle);}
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
struct Pair {int single,both,score,n,distance;};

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
    I *function=odd?positive:negative;
    // Last admissible selected sum X for a complementary square maximum m.
    // T(X)>8(X+m) iff X+2*m<N and 5*X+2*m<2*N.
    int bound[16000];
    Grid(int n,int lo,int hi):N(n),cusp(N/4),cap(5*N),cut(N/50),klo(lo),khi(hi){
        assert(200<=N&&N%200==0&&N<=(D==4?4800:D==5?2000:D==6?1000:800));
        assert(cut<=klo&&klo<khi&&khi<=N/8);
        for(int m=0;m<16000;m++)bound[m]=min(N-2*m-1,(2*N-2*m-1)/5);
    }
    void add(Levels& s,int x,int n,bool end=true)const{
        int h=cusp-x;
        s.add(max({0,4*(h-n),-12*h}),loss(2*h-n),end?loss(h-n):1000000,
              end?max(loss(h),loss(h-n)):1000000);
    }

    using Indices=std::array<int,K>;
    static constexpr I fixed=I(1)<<32;
    static constexpr I factorial=K==3?24:K==4?120:K==5?720:5040;
    static constexpr I mult=factorial<<(6*K);
    static constexpr I power(I x){
        I y=x*x;
        if constexpr(K==3)return y*x;
        if constexpr(K==4)return y*y;
        if constexpr(K==5)return y*y*x;
        return y*y*y;
    }
    // A_j, the monomial cost before the coefficient is applied.
    static constexpr auto costs(){
        std::array<I,97> t{};
        for(I i=1;i<=96;i++)t[i]=i*power(i*K);
        return t;
    }
    static constexpr auto price=costs();
    static int trial(I m,I val){
        Z budget=Z(m)*mult;
        int lo=0,hi=96;
        while(lo<hi){
            int j=(lo+hi)/2;
            if(Z(val)*(price[j+1]-price[j])>budget)hi=j;
            else lo=j+1;
        }
        return lo;
    }
    static I charge(int j,I m,I val,I d){
        Z value=Z(m)*mult*j-Z(val)*price[j];
        return value<=0?0:I(value*K*K/(Z(mult)*d));
    }
    // Fixed-point power with every multiplication directed down.
    template<int shift> static I unit_power(I x){
        I t=x;
        for(int j=0;j<K;j++)t=(Z(t)*x)>>shift;
        return t;
    }
    static I coefficient(I cap,I ratio){
        return ((Z(cap)*ratio-1)>>32)+1;
    }
    static I nonlinear(I h,I penalty,int s,int k0){
        if(h==0)return 0;
        const I d=64*(s+K);
        const int best=trial(h,penalty);
        const I a=best*K*K*(k0+1);
        I compressed=penalty;
        if(a>d){
            // Reduce only the linear penalty by the translated orthant.
            const I frac=(I(1)<<24)-ceildiv(d<<24,a);
            const I drop=unit_power<24>(frac);
            compressed=((Z(penalty)*((I(1)<<24)-drop)-1)>>24)+1;
        }
        const I e=charge(best,h,compressed,d);
        assert(0<=10*e && 10*e<=K*h);
        // Jensen at the linear bound. Evaluate the whole ratio rather
        // than adding the fractional part to the previous iterate.
        constexpr I unit=I(1)<<60;
        I base=(Z(K*h)<<60)/(K*h-e),product=base;
        for(int i=1;i<K;i++)product=(Z(product)*base)>>60;
        I answer=max(I((Z(product)*h)>>60)-h,e+I((Z(e)*e*(K+1))/(2*K*h)));

        const I z=2*k0+1;
        const I logUpper=(6*z*z-4)*d;
        const I logBase=3*z*(z-1)*(z+1);
        for(int j=max(best,1);j<=min(96,best+2);j++){
            const I n=K*K*j;
            // lambda=n/d. An upward geometric ratio and the original
            // penalty are required before subtracting the log wall.
            I tax=fixed+ceildiv(n<<32,(K+2)*d-n);
            if(n*logBase>logUpper){
                I missing=((Z(logUpper)<<32)-1)/(n*logBase)+1;
                tax-=unit_power<32>(fixed-missing);
            }
            I cost=coefficient(tax,penalty);
            I x=(n<<32)/d;
            I x2=Z(x)*x>>32;
            I x3=Z(x)*x2>>32;
            I weight=h+I((Z(h)*(x/2+x2/6+x3/24))>>32);
            answer=max(answer,charge(j,weight,cost,d));
        }
        assert(answer<h);
        return answer;
    }
    static I upward_root(I n){
        I v=I(std::sqrt(double(n)))+1;
        while((v-1)*(v-1)>=n)v--;
        while(v*v<n)v++;
        return v;
    }
    static I min_product(const Indices& index){
        I product=baseMass,var=0,curvature=0;
        for(int k:index){
            I d=2*k+1;
            product=product*(d+1)/d;
            var+=ceildiv(baseMass*baseMass,4*d*d);
            curvature+=baseMass/(6*d*(d+1));
        }
        // The older lower bound uses a larger root and has no
        // nonnegative cubic correction, so it cannot win here.
        I g=upward_root(var)-curvature;
        assert(g>=0 && g<=baseMass);
        I poly=baseMass-g+(Z(g)*g*(3*baseMass-g))/(6*baseMass*baseMass);
        return max(baseMass,(poly*product)/baseMass);
    }
    Amount payment(const Levels& level,I density,int z,int s,int a,int p,const Pair& q,bool distinct,
                   int run,Z factor,const Indices& index,I& paired,I& ratio)const{
        bool tied=run>1;

        // Lift the parent by the argument floor when the depth is odd.
        int u=q.single,v=q.both;
        int e=a, reflected=p;
        if constexpr(odd){
            int lower=cap-8*(s+3*z), upper=lower-8*(K+3);
            e=min(a,upper);
            reflected=min(p,upper+min(a,lower));
        }
        int left=max(0,e-u);
        int right=distinct?max(left,reflected-v-left):left;
        if(!right)return {};
        constexpr I floorIndex=mesh*(1+int(odd));
        I h=cap-a-8*s;
        int start=max(floorIndex,ceildiv(h*mesh,8*z)-mesh);
        if(start>=top)return {};
        auto gain=[&](int amount){
            int x=min<I>(top,start+I(mesh)*amount/(8*(z+1)));
            return max<I>(0,function[x]-function[start]-4000);
        };
        I first=gain(left);
        I pair=first+(left==right?first:gain(right));
        I average=0, aligned=0;
        if(distinct){
            // Evaluate the reciprocal-coordinate secant at the harmonic
            // midpoint. Start from the unclipped reflected parent bound.
            I den=32*z*(z+1);
            I p2=2*cap-p-16*s-8*K;
            auto clipped=[&](int t)->I{
                if constexpr(!odd)return p2;
                return max({p2,h+24*t,I(48)*t});
            };
            I parent=ceildiv(((z+1)*clipped(z)+z*clipped(z+1))*mesh,den)-mesh;
            if(parent<=top){
                // Minimum of the two actual affine levels. Align all preceding
                // offsets at y/2 and interpolate in reciprocal terminal position.
                auto node=[&](int offset,int y)->I{
                    int w=z+offset;
                    int distance2=2*(q.distance-offset)-(q.n-1)*y;
                    I raw=2*cap-loss(distance2)-16*s-8*K*y;
                    I num=raw*mesh;
                    I j=(num-(num<0?16*w-1:0))/(16*w)-mesh;
                    if(j<floorIndex)return function[floorIndex]+(2*Q/mesh)*(j-floorIndex);
                    return function[min<I>(j,top)];
                };
                I total=0;
                for(int y=0;y<3;y++)
                    total+=(1+(y==1))*(node(0,y)+node(1,y));
                aligned=max<I>(0,(total-(total<0?7:0))/8-function[parent]-4001);
            }
            I c2=2*cap-v-16*s-8*K;
            I mid=((c2*(2*z+1)-4)*mesh)/den-mesh;
            I low=max(floorIndex,(cap-u-8*(s+K))*I(mesh)/(8*z+8)-mesh);
            I high=max(floorIndex,ceildiv((cap-max(0,u-12*D)-8*s)*I(mesh),8*z)-mesh);
            mid=max(low,mid);
            assert(parent>=floorIndex&&mid<=high);
            if(parent<mid&&high<=top){
                I mean=function[low];
                if(low<high){
                    // At production sizes high-low is below 450000.
                    // Keep a wide fallback for much coarser tests.
                    if(high-low<=450000){
                        I x=function[low]*(high-mid)+function[high]*(mid-low);
                        mean=(x-(x<0?high-low-1:0))/(high-low);
                    }else{
                        Z x=Z(function[low])*(high-mid)+Z(function[high])*(mid-low);
                        mean=(x-(x<0?high-low-1:0))/(high-low);
                    }
                }
                average=max<I>(0,mean-function[parent]-4001);
            }
        }
        // Choose the better lower integral before the single downward rounding.
        I best=max(z*pair,2*(z+1)*average);
        Z denominator=factor*2*z*(z+1)*(z+1);
        Z scale=100000*N;
        I old=Z(best)*scale/denominator;
        // Integrate the universal first increment against the missing
        // density. When the last bin ties, symmetrize all single powers.
        int den=tied?2*(s+z)+D:2*s+K;
        Z revised;
        if(tied){
            revised=Z(best)*(den+D*D);
        }else{
            I core=max(z*pair+2*first,2*(z+1)*max(average,aligned));
            revised=Z(core)*den+Z(2)*first*(z+1)*K*K;
        }
        I current=revised*scale/(denominator*den);
        assert(current>=old);
        if(!first&&!distinct)return {current,current};
        I extraRatio=tied?lift(density,z):density;
        assert(extraRatio>=baseMass&&extraRatio<230000000);
        Z cost;
        if(tied)cost=Z(best)*extraRatio;
        else cost=Z(max(z*pair+2*first,2*(z+1)*max(average,aligned)))*baseMass
                 +Z(2)*first*(z+1)*(extraRatio-baseMass);
        I candidate=cost*scale/(denominator*baseMass);

        I prior=max(current,candidate);
        if(tied){
            // Accounting for the smallest member of the tied final run.
            I tilted=extraRatio*((run+1)*(z+1))/((run+1)*z+1);
            I next=Z(best)*tilted*scale/(denominator*baseMass);
            return {prior,max(prior,next)};
        }
        I ordinary=z*(pair-2*first);
        I surplus=max(ordinary,2*(z+1)*(max(average,aligned)-first));
        if(!distinct || surplus<=0)return {prior,prior};

        // Inputs are losses from 5N. The masks eligible at the upper
        // corner each give a lower bound throughout the entire box.
        auto upper=[&](int spread){
            assert(spread>0);
            I lower=max<I>(floorIndex,((cap-spread-8*(s+K))*I(mesh))/(8*(z+1))-mesh);
            I higher=lower+ceildiv(I(spread)*mesh,8*z);
            I ceiling=min<I>(Q*2,ceildiv(I(spread)*Q*(odd?1:2),8*z));
            if(higher<=top)ceiling=min<I>(ceiling,function[higher]-function[lower]+4000);
            return 2*(z+1)*(ceiling-first);
        };
        assert(level.worst<=level.corner+4*K);
        I parent_bound=upper(level.corner+4*K);
        I new_bound=min(parent_bound,upper(level.worst));
        assert(surplus<=new_bound && ordinary>=0);
        if(!ratio){
            I diag=power(s+K);
            Z geom=(factor/7)*power(K);
            assert(factor%7==0 && geom<=diag);
            ratio=((geom<<32)-1)/diag+1;
        }
        I penalty=coefficient(parent_bound,ratio);
        int j=trial(surplus,penalty);
        I simple=charge(j,surplus,penalty,64*(s+K));
        I old15=max(prior,I((cost+Z(simple)*baseMass)*scale/(denominator*baseMass)));

        I reserved=Z(ordinary)*(2*z+2)/(2*z+1);
        I mass=max(reserved,surplus);
        assert(mass<=new_bound);
        I price_cap=coefficient(new_bound,ratio);
        I one=nonlinear(mass,price_cap,s,index[0]);
        Z bonus=Z(one)*baseMass;
        if(reserved>0){
            if(!paired)paired=min_product(index);
            I other=nonlinear(mass-reserved,price_cap,s,index[0]);
            bonus=max(bonus,Z(other)*baseMass+Z(reserved)*(paired-baseMass));
        }
        // cost already contains the original surplus.
        Z improved=cost+Z(mass-surplus)*baseMass+bonus;
        I revised16=improved*scale/(denominator*baseMass);
        return {old15,max(old15,revised16)};
    }
    Amount terminal(const Indices& index,I density,const List& list,int sum,int last,Levels old,Z factor,int run,bool distinct)const{
        int h=cap-old.a-8*sum;
        int lo=max(short_final?2:cut,h/56), hi=short_final?cut-1:last;
        if constexpr(odd)hi=min(hi,(cap-8*(sum+K))/24-1);
        if(lo>hi)return {};
        int p=distinct?old.reflected():2*old.a;
        if(!p)return {};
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
        if(!count)return {};
        Pair envelope[600];
        assert(0<=first&&end<600);
        for(int j=first;j<=end;j++)envelope[j]={cap,2*cap,1000000,0,0};
        for(int m=0;m<count;m++){
            auto t=todo[m];
            for(int j=t.lo;j<=t.hi;j++){
                int l=loss(t.x-j),r=loss(t.y-j);
                envelope[j].single=min(envelope[j].single,max(l,r));
                envelope[j].both=min(envelope[j].both,l+r);
                int dist=t.x-j,n=t.x-t.y,score=l+r+loss(2*dist-n);
                auto& best=envelope[j];
                if(score<best.score || (score==best.score &&
                    (n<best.n || (n==best.n && dist>best.distance)))){
                    best.score=score;
                    best.n=n;
                    best.distance=dist;
                }
            }
        }
        Amount amount;
        I paired=0,ratio=0;
        for(int j=end;j>=first;j--){
            auto q=envelope[j];
            if(q.both>=p)continue;
            amount+=payment(old,density,j,sum,old.a,p,q,distinct&&j<last,j==last?run+1:1,
                            j<last?factor:factor*(run+1),index,paired,ratio);
        }
        return amount;
    }
    template<int R>
    Amount descend(Indices& index,I density,const List& input,int sum,int previous,Levels old,Z denominator,int run,bool distinct)const{
        if constexpr(R==K){
            return terminal(index,density,input,sum,previous,old,denominator,run,distinct);
        }else{
            int zmax=previous;
            const int next_min=short_final?2:cut;
            if constexpr(R==4)zmax=min(zmax,(cap-8*(sum+R)-1)/24-1);
            if constexpr(R==5)zmax=min(zmax,(cap-1)/8-sum-6-3*(next_min+1));
            Amount result;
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
                        if(t+next_min<=bound[e.lower])
                            output.states[output.size++]={t,e.n+1,e.lower,e.upper};
                    }
                    int c=sum-e.x+2*z;
                    int m=max(c,e.lower);
                    if(e.x+next_min<=bound[m]){
                        int v=max(c+R-e.n+2,e.upper);
                        output.states[output.size++]={e.x,e.n,m,v};
                    }
                }
                if(!output.size||now.reflected()==0)continue;
                if constexpr(R==4)if(now.corner>=cap-8*(sum+R+3*(z+1)))continue;
                int rep=z==previous?run+1:1;
                index[R]=z;
                result+=descend<R+1>(index,lift(density,z),output,sum+z,z,now,denominator*(z+1)*rep,rep,distinct&&rep==1);
            }
            return result;
        }
    }
    Amount triple(int t,int u,int v)const{
        int total=t+u+v;
        Levels root;
        int x=3*v,y=16*u-3*N;
        root.add(max(x,y),max(2*x+3,2*y+16),max(x+3,y+16),max(x+3,y+16));
        add(root,t,1);
        add(root,t+u,2);
        add(root,total,3);
        if(t+v<=bound[2*u])add(root,t+v,2,t+v+2<=bound[2*u+2]);
        if(u+v<=bound[2*t])add(root,u+v,2,u+v+2<=bound[2*t+2]);
        if(!root.reflected()||root.corner>=cap-8*(total+2*v+5))return {};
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
        I denom=I(7)*(t+1)*(u+1)*(v+1)*(1+(t==u))*run;
        Indices index{t,u,v};
        return descend<3>(index,lift(lift(lift(baseMass,t),u),v),states,total,v,root,denom,run,t!=u&&u!=v);
    }
    void run()const{
        Total bins[50][50]={};
        #pragma omp parallel for schedule(dynamic,1)
        for(int u=cut;u<N/5;u++){
            Total rows[50]={};
            for(int t=short_final?N/5-1:min(cusp-1,N-4*u-1);t>=u;t--){
                int last=min({khi-1,u,((cap-1)/8-t-u-5)/3});
                auto& pay=rows[t/(N/200)];
                for(int v=last;v>=klo;v--){
                    if(short_final&&!clear_cell(t,u,v,N))continue;
                    auto m=triple(t,u,v);
                    pay.prior+=m.prior;pay.now+=m.now;
                    if(m.now>m.prior && clear_cell(t,u,v,N))pay.gain+=m.now-m.prior;
                }
            }
            #pragma omp critical
            for(int i=0;i<50;i++){
                auto& b=bins[i][u/(N/200)];
                b.prior+=rows[i].prior;b.now+=rows[i].now;b.gain+=rows[i].gain;
            }
        }
        Total all;
        for(int t=0;t<50;t++)for(int u=0;u<50;u++){
            auto a=bins[t][u];
            assert(a.now>=a.prior+a.gain && a.prior>=0 && a.gain>=0);
            if(!a.now)continue;
            printf("%d %d %lld %lld %lld\n",t,u,(long long)a.prior,(long long)a.now,(long long)a.gain);
            all.prior+=a.prior;all.now+=a.now;all.gain+=a.gain;
        }
        printf("%d %d %d %lld %lld %lld\n",D,N,cut,(long long)all.prior,(long long)all.now,(long long)all.gain);
    }
};
int main(int argc,char**argv){
    assert(argc>=3&&argc<=5);
    int d=std::atoi(argv[1]),n=std::atoi(argv[2]);
    int lo=argc>3?std::atoi(argv[3]):n/50,hi=argc>4?std::atoi(argv[4]):3*n/25;
#ifndef INDEPENDENT
    selection();
#endif
    if(short_final)assert(n<=2000);
    prepare();
    switch(d){
        case 4:Grid<4>(n,lo,hi).run();break;
        case 5:Grid<5>(n,lo,hi).run();break;
        case 6:Grid<6>(n,lo,hi).run();break;
        case 7:Grid<7>(n,lo,hi).run();break;
        default:return 1;
    }
}

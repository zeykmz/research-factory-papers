// v16 computation. Ordinary v15 full cell floors, improved floors and
// the increment on cells disjoint from every selected v6 cube.
// Build with -DSHORT_FINAL for the earlier exponents >= .020 and the
// last exponent < .020. Both columns then exclude all intersecting cells.
#ifdef SHORT_FINAL
constexpr bool short_final=true;
#else
constexpr bool short_final=false;
#endif
#ifdef NDEBUG
#error Require assertions
#endif
#include <algorithm>
#include <cmath>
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
int T(int i,int N){return min(4*(N+i),8*N-12*i);}
int low(int i,int n,int N){return min(T(i,N),T(i+n,N));}
int high(int i,int n,int N){return min(4*(N+i+n),8*N-12*i);}
struct Mask { int sum,n,lo,hi; };
template<int K>
void append(Mask* B,const Mask* A,int s,int t){
    int m=1<<K;
    for(int a=0;a<m;++a){
        const auto p=A[a];
        int prior=s-p.sum;
        B[a]={p.sum,p.n,max(p.lo,prior+2*t),max(p.hi,prior+K-p.n+2*(t+1))};
        B[a+m]={p.sum+t,p.n+1,p.lo,p.hi};
    }
}
// h bounds a parent level. pairSum bounds the sum of the parent levels
// at two centrally reflected points. corner is a lower witness at the
// top corner using candidates valid across the entire box.
struct Bound {
    int h=0,pairSum=0,corner=0,minimum=0;
    void add(int high,int twiceMid,int atTop){
        pairSum=max({pairSum,twiceMid,h+high});
        h=max(h,high);
        corner=max(corner,atTop);
    }
    void subset(int x,int n,int N,int lo=-1,int hi=-1){
        if(lo>=0&&T(x,N)<=8*(x+lo))return;
        int top=T(x+n,N);
        if(hi>=0&&top<=8*(x+n+hi))top=0;
        minimum=max(minimum,min(T(x,N),top));
        add(min(5*N,high(x,n,N)),min(8*(N+x)+4*n,16*N-24*x-12*n),top);
    }
};
Bound base(int i,int j,int k,int N){
    Bound b;
    b.subset(i,1,N);
    b.subset(i+j,2,N);
    b.subset(i+j+k,3,N);
    b.subset(i+k,2,N,2*j,2*j+2);
    b.subset(j+k,2,N,2*i,2*i+2);
    int u=5*N-3*k,v=8*N-16*j;
    b.minimum=max(b.minimum,min(u-3,v-16));
    b.add(min(u,v),min(2*u-3,2*v-16),min(u-3,v-16));
    return b;
}
template<int K>
void levels(const Mask* A,int t,int N,Bound& b){
    for(int a=1;a<(1<<K);++a){
        if constexpr(K==3)if(a==4||a==7)continue;
        const auto p=A[a];
        b.subset(p.sum+t,p.n+1,N,p.lo,p.hi);
    }
}
constexpr I R0=100000000;
struct Ratio { I add, den; } factor[1200];
void init_ratio(){
    for(I k=4;k<1200;++k){
        I x=2*k+1;
        // (x+1)(3x^2+1)/(3x^3) = 1+(3x^2+x+1)/(3x^3).
        factor[k]={3*x*x+x+1,3*x*x*x};
    }
}
inline I step(I R,int k){
    return R+R*factor[k].add/factor[k].den;
}
struct Pair {
    I paid=0, next=0;
    Pair& operator+=(const Pair& v){
        paid+=v.paid;next+=v.next;return *this;
    }
};
// For fixed K and lambda = j*K^2/(64*(s+K)), this table stores
// the common denominator and the integer penalty j*(j*K)^K.
constexpr I C0=I(1)<<32;
template<int K>
struct Penalty {
    I den=1, cost[97]={};
    Penalty(){
        for(int h=1;h<=K;h++)den*=64*(h+1);
        for(I j=1;j<=96;++j){
            I x=j;
            for(int h=0;h<K;++h)x*=j*K;
            cost[j]=x;
        }
    }
};
// Integer lower bound for h*((1-e/(Kh))^-K - 1).
template<int K>
I lift_jensen(I h,I e){
    constexpr I D=I(1)<<60;
    assert(e>=0 && 10*e<=K*h);
    I u=(W(e)*D)/(K*h-e);
    I c=D;
    for(int j=0;j<K;j++)c+=I((W(c)*u)>>60);
    I a=(W(h)*(c-D))>>60;
    I quadratic=e+(W(K+1)*e*e)/(2*K*h);
    return max(a,quadratic);
}
// Integrate against the logarithmic coordinates, keeping the first upper wall.
template<int K>
I log_gain(I h,I v,int s,int k0,int j,const Penalty<K>& a){
    if(j==0)return 0;
    const I p=j*K*K,d=64*(s+K);
    constexpr I D=I(1)<<32;
    I u=p*D/d;
    I u2=(W(u)*u)>>32, u3=(W(u2)*u)>>32;
    I lo=D+u/2+u2/6+u3/24;
    I weight=(W(h)*lo)>>32;
    I den=(K+2)*d-p;
    I hi=(D*(K+2)*d+den-1)/den;
    I z=2*k0+1;
    I r=p*(3*z*(z*z-1)), t=d*(6*z*z-4);
    if(r>t){
        I frac=W(r-t)*D/r, correction=D;
        for(int n=0;n<=K;n++)correction=I((W(correction)*frac)>>32);
        hi-=correction;
    }
    I cost=(W(v)*hi+D-1)>>32;
    W raw=W(weight)*j*a.den-W(cost)*a.cost[j];
    if(raw<=0)return 0;
    return I(raw*K*K/(W(d)*a.den));
}
template<int K>
I increment(I m,I y,int s,I rho,int k0=0){
    static const Penalty<K> a;
    assert(m>0 && m<=y);
    I v=(W(y)*rho+C0-1)>>32;
    W base=W(m)*a.den;
    int l=0,u=97;
    while(u-l>1){
        int w=(u+l)/2;
        if(base>=W(v)*(a.cost[w]-a.cost[w-1]))l=w;
        else u=w;
    }
    I v0=v;
    if(k0 && l>0) {
        // Keep the half-space belonging to the largest prefix index.
        I p=l*K*K*(k0+1),q=64*(s+K);
        if(p>q){
            constexpr I B=1<<24;
            I val=B, h=(p-q)*B/p;
            for(int it=0;it<=K;it++)val=val*h/B;
            v-=I((W(v)*val)>>24);
        }
    }
    W nom=base*l-W(v)*a.cost[l];
    assert(nom>=0);
    I e=nom*K*K/(W(64)*(s+K)*a.den);
    if(k0==0)return e;
    I jensen=lift_jensen<K>(m,e);
    I result=jensen;
#ifndef ONLY_JENSEN
    // Trial lambda is free. Retain the best whole lower price.
    for(int j=l;j<=min(96,l+2);++j)
        result=max(result,log_gain<K>(m,v0,s,k0,j,a));
#endif
#ifdef REPORT_TEST
    cerr<<"M "<<K<<" "<<m<<" "<<y<<" "<<s<<" "<<rho<<" "<<k0<<" "<<l<<" "<<e<<" "<<jensen<<" "<<result<<"\n";
#endif
    return result;
}
template<int K>
I fraction(W denom,int s){
    I a=1,b=1;
    for(int h=0;h<K;h++){a*=K;b*=s+K;}
    assert(denom%7==0);
    W x=(denom/7)*a;
    assert(x<=b);
    return (C0*x+b-1)/b;
}
template<int K>
I upper(int N,int s,int r,int corner) {
    constexpr I base=(K%2?M:2*M);
    I gamma=5*N-corner+4*K;
    assert(gamma>0);
    I lower=max(base,(corner-4*K-8*(s+K))*M/(8*(r+1))-M);
    I upper=lower+(gamma*M+8*r-1)/(8*r);
    I J=min(2*Q,(Q*gamma+(K%2?4:8)*r-1)/((K%2?4:8)*r));
    if(upper<=L)J=min(J,(K%2?F[lower]-F[upper]:f[upper]-f[lower])+2*ERR);
    return J;
}
template<int K>
I pair_mass(const Mask* list){
    I v=0,B=R0,w=0,jplus=0;
    for(int a=0;a<K;a++){
        I d=2*list[1<<a].sum+1;
        B+=B/d;
        v+=(R0*R0+3*d*d-1)/(3*d*d);
        w+=(R0*R0+4*d*d-1)/(4*d*d);
        jplus+=R0/(6*d*(d+1));
    }
    I h=sqrt(double(v));
    while(h*h<v)++h;
    while(h>0 && (h-1)*(h-1)>=v)--h;
    I val=max(R0,B*(R0-h)/R0);
#if !defined(ONLY_JENSEN) && !defined(NO_PAIR_LIFT)
    I b=sqrt(double(w));
    while(b*b<w)++b;
    while(b>0 && (b-1)*(b-1)>=w)--b;
    I g=b-jplus;
    assert(g>=0 && g<=R0);
    I factor=R0-g+I(W(g)*g*(3*R0-g)/(6*R0*R0));
    val=max(val,B*factor/R0);
#endif
#ifdef REPORT_TEST
    cerr<<"T "<<K<<" "<<val;
    for(int i=0;i<K;i++)cerr<<" "<<list[1<<i].sum;
    cerr<<"\n";
#endif
    return val;
}
template<int K>
Pair gains(const Mask* A,int N,int s,int t,const Bound& parent,I R,const W denom,int repeat,int cut,bool distinct){
    int H=parent.h, H2=distinct?parent.pairSum:2*H;
    int B=H-8*s;
    int first=max(short_final?2:cut,B/56);
    int last=short_final?cut:t+1;
    if constexpr(K%2==0)last=min(last,(5*N-8*(s+K))/24);
    if(first>=last)return {};
    int best[820],pairBest[820];
    uint64_t rank[820];
    if(distinct)fill(rank+first,rank+last,uint64_t(0));
    assert(last<=820);
    fill(best+first,best+last,0);
    fill(pairBest+first,pairBest+last,0);
    for(int a=1;a<(1<<K);++a){
        if constexpr(K==3)if(a==4||a==7)continue;
        const auto p=A[a];
        int x=p.sum,n=p.n+1;
        int r0=max(first,(H2-4*n)/8-N-x+1);
        int r1=min({last,(16*N-H2-12*n-1)/24-x+1,(5*N-1)/8-x-n-p.hi+1});
        for(int r=r0;r<r1;++r){
            int end=T(x+r+n,N);
            if(end<=8*(x+r+n+p.hi))continue;
            int beg=T(x+r,N);
            best[r]=max(best[r],min(beg,end));
            pairBest[r]=max(pairBest[r],beg+end);
            if(distinct){
                // Lexicographic maximum of (score,-cardinality,-sum).
                int twiceMid=T(2*(x+r)+n,2*N);
                assert(twiceMid>H2 && x+r<4096 && n<=7);
                uint64_t score=beg+end+twiceMid;
                uint64_t key=(score<<15)+((7-n)<<12)+(4095-x-r);
                rank[r]=max(rank[r],key);
            }
        }
    }
    I k0=A[1].sum; I mass=0;const Mask* states=A;
    I rho=distinct?fraction<K>(denom,s):0;
    Pair ans;
    for(int r=first;r<last;r++){
        int e=H,P=H2;
        if constexpr(K%2==0){
            int u=8*(s+K+3*(r+1));
            P=max({P,H+u,u+8*(s+3*r)});
            e=max(e,u);
        }
        int d=max(0,best[r]-e);
        int d2=distinct&&t>r?max(d,pairBest[r]-P-d):d;
        if(d2<=0)continue;
        I a=((B-8*r)*M+8*r-1)/(8*r);
        if constexpr(K%2==0)a=max(a,2*M);
        if(a>=L)continue;
        assert(a>=M);
        auto lower=[a,r](int v){
            if(v<=0)return I(0);
            I b=min(L,a+v*M/(8*(r+1)));
            return max(I(0),(K%2==1?F[a]-F[b]:f[b]-f[a])-2*ERR);
        };
        I basic=lower(d),diff=basic+(d==d2?basic:lower(d2));
        // Uniform in earlier exponents and in the reciprocal last exponent.
        I alt=0,alt2=0;
        if(distinct&&t>r&&pairBest[r]>0){
            const I bot=32LL*r*(r+1);
            auto parentSum=[&](I v){
                I p=H2-16*s-8*K;
                if constexpr(K%2==0)p=max({p,H-8*s+24*v,48*v});
                return p;
            };
            I mid=(parentSum(r)*(r+1)+parentSum(r+1)*r);
            I pp=(mid*M+bot-1)/bot-M;
            I mm=((I(pairBest[r])-16*s-8*K)*(2*r+1)-4)*M/bot-M;
            const I floorIndex=(K%2==1?M:2*M);
            I low0=best[r], high0=min(5*N,best[r]+12*(K+1));
            I lo=max(floorIndex,(low0-8*(s+K))*M/(8*(r+1))-M);
            I hi=max(floorIndex,((high0-8*s)*M+8*r-1)/(8*r)-M);
            mm=max(mm,lo);
            assert(pp>=floorIndex&&hi>=mm);
            if(pp<mm&&hi<=L){
                auto function=[](I x){return K%2==1?-F[x]:f[x];};
                I mean=function(lo);
                if(hi>lo)mean+=(W)(function(hi)-function(lo))*(mm-lo)/(hi-lo);
                alt=max(I(0),mean-function(pp)-2*ERR-1);
            }
            if(pp<=L){
                assert(rank[r]);
                int n=7-int((rank[r]>>12)&7);
                int left=4095-int(rank[r]&4095);
                auto phi=[&](I j){
                    I v=min(L,max(j,floorIndex));
                    I y=(K%2==1?-F[v]:f[v]);
                    if(j<floorIndex)y+=(2*Q/M)*(j-floorIndex);
                    return y;
                };
                auto endpoint=[&](int side){
                    // All sums below are doubled to represent half offsets.
                    int w=r+side;
                    const int offset=2*(left+side);
                    I val=0;
                    for(int z=0;z<3;z++){
                        int level=T(offset+(n-1)*z,2*N);
                        int numerator=level-8*(2*s+K*z);
                        I a=numerator*M;
                        I j=(a-(a<0?16*w-1:0))/(16*w)-M;
                        val+=(z==1?2:1)*phi(j);
                    }
                    return val;
                };
                I raw=endpoint(0)+endpoint(1);
                I mean2=(raw-(raw<0?7:0))/8;
                alt2=max(I(0),mean2-phi(pp)-2*ERR-1);
            }
        }
        W den=denom*(r+1)*(r+1)*(t==r?repeat+1:1);
        I num=max(diff*r,2*alt*(r+1));
        int divisor=2*s+K;
        W combined, refined;
        if(t==r){
            divisor+=2*r+1;
            combined=W(num)*(divisor+(K+1)*(K+1));
            refined=W(num)*step(R,r);
        }else{
            I direct=max(diff*r+2*basic,2*(r+1)*max(alt,alt2));
            combined=W(direct)*divisor+W(2)*basic*(r+1)*K*K;
            refined=W(direct)*R0+W(2)*basic*(r+1)*(R-R0);
        }
        W scale=(UNIT/Q)*N;
        W bottom=2*r*den;
        W paid=scale*combined/(bottom*divisor);
        W next=max(paid,scale*refined/(bottom*R0));
        assert(next>=paid && paid>=0 && next<UNIT);
        W opt=next;
        if(t!=r&&distinct){
            I A=2*basic*(r+1),core=max(diff*r+2*basic,2*(r+1)*max(alt,alt2));
            I m=core-A;
            if(m>0){
                I J=upper<K>(N,s,r,parent.corner);
                I y=2*(r+1)*(J-basic);
                I extra=increment<K>(m,y,s,rho);
                W new15=scale*(refined+W(extra)*R0)/(bottom*R0);
                next=max(next,new15);
                assert(parent.minimum>=parent.corner-4*K);
                I cap=upper<K>(N,s,r,parent.minimum+4*K);

                I y2=2*(r+1)*(min(J,cap)-basic);
                I reflected=max<I>(0,(diff-2*basic)*r);
                reflected+=reflected/(2*r+1);
                I surplus=max(m,reflected);
                W gain=W(increment<K>(surplus,y2,s,rho,k0))*R0;
                if(reflected>0){
                    if(!mass) mass=pair_mass<K>(states);
                    I other=surplus-reflected;
                    gain=max(gain,W(reflected)*(mass-R0)+(other?W(increment<K>(other,y2,s,rho,k0))*R0:0));
                }
                opt=max(opt,scale*(W(A)*R+W(surplus)*R0+gain)/(bottom*R0));
#ifdef TRACE_ADVANCED
                cerr<<K<<" "<<s<<" "<<r<<" "<<I(denom/7)<<" "<<m<<" "<<y<<" "<<rho<<" "<<extra<<"\n";
#endif
            }
        }
        if(t==r){
            I g=repeat+1;
            I v=step(R,r);
            I vb=v+v*g/((g+1)*r+1);
            opt=max(opt,scale*num*vb/(bottom*R0));
        }
        ans.paid+=I(next);
        ans.next+=I(max(opt,next));
    }
    return ans;
}
#include <map>
#include <set>
#include <tuple>
static std::map<std::pair<int,int>,std::vector<int>> make_runs(int N) {
    std::map<std::pair<int,int>,std::vector<int>> rows;
    std::set<std::tuple<int,int,int>> seen;
    int a,b,c;
    while(cin>>a>>b>>c){
        assert(128<=a&&a<160&&80<=b&&b<=a&&28<=c&&c<=83&&c<=b);
        bool fresh=seen.emplace(a,b,c).second;
        assert(fresh);
        // Positive overlap requires 800*i < N*(a+1) and 800*(i+1) > N*a.
        for(int i=N*a/800;i*800<N*(a+1);++i)
            for(int j=N*b/800;j*800<N*(b+1);++j)
                for(int k=N*c/800;k*800<N*(c+1);++k)
                    if(i>=j&&j>=k)rows[{i,j}].push_back(k);
    }
#ifdef INDEPENDENT
    assert(cin.eof()&&seen.empty());
#else
    assert(cin.eof()&&seen.size()==3490);
#endif
    size_t before=0,after=0;
    for(auto& entry:rows){
        auto& v=entry.second;
        before+=v.size();
        sort(v.begin(),v.end());
        v.erase(unique(v.begin(),v.end()),v.end());
        after+=v.size();
    }
    cerr<<N<<" "<<rows.size()<<" "<<before<<" "<<after<<endl;
    return rows;
}
struct Totals {
    I paid=0, next=0, extra=0;
    void add(const Pair& v,bool keep){
        paid+=v.paid;next+=v.next;if(keep)extra+=v.next-v.paid;
    }
};
template<int D>
void deep(int N,int cut){
    assert(N>=200&&N<=(D==4?4800:D==5?2000:D==6?1000:800)&&N%200==0);
    assert(cut==N/50);
    if(short_final)assert(N<=2000);
    Totals bin[50][50]={};
    const auto excluded=make_runs(N);
    #pragma omp parallel for schedule(dynamic)
    for(int i=cut;i<(short_final?N/5:N/4);i++){
        Mask A0[1]{},A1[2],A2[4],A3[8],A4[16],A5[32],A6[64];

        append<0>(A1,A0,0,i);
        const I r1=step(R0,i);
        for(int j=cut;j<=i;++j){
            if(i+4*j>=N)break;
            Totals answer;
            const I r2=step(r1,j);
            auto hit=excluded.find({i,j});
            append<1>(A2,A1,i,j);
            int rep2=1+(j==i);
            I q2=7LL*(i+1)*(j+1)*rep2;
            for(int k=cut;k<=min(j,3*N/25-1);++k){
                if(8*(i+j+3*k+5)>=5*N)break;
                auto h=base(i,j,k,N);int p=h.corner;
                if(h.pairSum>=10*N||p<=8*(i+j+3*k+5))continue;
                const bool keep=hit==excluded.end()||!binary_search(hit->second.begin(),hit->second.end(),k);
                if(short_final&&!keep)continue;
                Pair partial;
                I r3=step(r2,k);
                append<2>(A3,A2,i+j,k);
                int s=i+j+k;
                int rep3=k==j?rep2+1:1;
                I q3=q2*(k+1)*rep3;
                if constexpr(D==4){
                    partial+=gains<3>(A3,N,s,k,h,r3,q3,rep3,cut,i!=j&&j!=k);
                    answer.add(partial,keep);
                    continue;
                }
                for(int l=cut;l<=k;++l){
                    auto u=h;
                    levels<3>(A3,l,N,u);
                    if(u.pairSum>=10*N)continue;
                    I r4=step(r3,l);
                    append<3>(A4,A3,s,l);
                    int rep4=l==k?rep3+1:1;
                    I q4=q3*(l+1)*rep4;
                    if constexpr(D==5){
                        partial+=gains<4>(A4,N,s+l,l,u,r4,q4,rep4,cut,i!=j&&j!=k&&k!=l);
                        continue;
                    }
                    for(int z=cut;z<=l;++z){
                        if(8*(s+l+4+3*(z+1))>=5*N)break;
                        auto a=u;
                        levels<4>(A4,z,N,a);
                        if(a.pairSum>=10*N||a.corner<=8*(s+l+4+3*(z+1)))continue;
                        int total=s+l+z;
                        I r5=step(r4,z);
                        append<4>(A5,A4,s+l,z);
                        int rep5=z==l?rep4+1:1;
                        W q5=(W)q4*(z+1)*rep5;
                        if constexpr(D==6){
                            partial+=gains<5>(A5,N,total,z,a,r5,q5,rep5,cut, q5==(W)7*(i+1)*(j+1)*(k+1)*(l+1)*(z+1));
                        }else{
                            for(int r=cut;r<=z;r++){
                                if(8*(total+r+6+3*(short_final?3:cut+1))>=5*N)break;
                                auto H=a;
                                levels<5>(A5,r,N,H);
                                if(H.pairSum>=10*N)continue;
                                I r6=step(r5,r);
                                append<5>(A6,A5,total,r);
                                int rep6=r==z?rep5+1:1;
                                W q6=q5*(r+1)*rep6;
                                partial+=gains<6>(A6,N,total+r,r,H,r6,q6,rep6,cut, q6==(W)7*(i+1)*(j+1)*(k+1)*(l+1)*(z+1)*(r+1));
                            }
                        }
                    }
                }
                answer.add(partial,keep);
            }
            auto& row=bin[i*200/N][j*200/N];
            #pragma omp atomic
            row.paid+=answer.paid;
            #pragma omp atomic
            row.next+=answer.next;
            #pragma omp atomic
            row.extra+=answer.extra;
        }
    }
    W P=0,V=0,E=0;
    for(int a=0;a<50;a++)for(int b=0;b<=a;b++){
        const auto& x=bin[a][b];
        assert(x.paid>=0 && x.next>=x.paid && x.extra>=0 && x.extra<=x.next-x.paid);
        if(x.next)cout<<a<<" "<<b<<" "<<x.paid<<" "<<x.next<<" "<<x.extra<<"\n";
        P+=x.paid;V+=x.next;E+=x.extra;
    }
    assert(V<((W)1<<63));
    cout<<D<<" "<<N<<" "<<cut<<" "<<I(P)<<" "<<I(V)<<" "<<I(E)<<endl;
}
int main(int argc,char**argv){
    assert(argc==3);
    tables();init_ratio();
    int D=atoi(argv[1]),N=atoi(argv[2]);
    assert(D>=4&&D<=7);
    switch(D){
        case 4:deep<4>(N,N/50);break;
        case 5:deep<5>(N,N/50);break;
        case 6:deep<6>(N,N/50);break;
        case 7:deep<7>(N,N/50);break;
    }
}

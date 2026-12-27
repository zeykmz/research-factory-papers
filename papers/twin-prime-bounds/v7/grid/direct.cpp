// Independent replay of the reflected integral algorithm at grid 200, using rational arithmetic for the moments.
// Rebuilds all parent levels by explicit sublists, without incremental masks.
// Access the terminal slice by ordinary nested recursion. No mask-range pruning.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using W=__int128;
using I=int64_t;
constexpr int N=200,Qstep=200000,Tail=12*Qstep;
constexpr I Q=10000000000000LL;
vector<I> F(Tail+1),f(Tail+1);
void table(){
    W y=0,x=W(4)*Q*Qstep;
    for(int k=Qstep;k<=Tail;k++){
        if(k>2*Qstep)y+=F[k-Qstep-1]+F[k-Qstep];
        if(k>3*Qstep)x+=f[k-Qstep-1]+f[k-Qstep];
        f[k]=y/(2*k);
        F[k]=x/(2*k);
    }
}

int a[7];
int sum(int n){
    int t=0;for(int i=0;i<n;i++)t+=a[i];return t;
}
struct Candidate{
    int upper,center2,first,last;
    bool permitted;
};
int T(int u){return min(4*(N+u),8*N-12*u);}
vector<Candidate> choices(int depth){
    vector<Candidate> out;
    if(depth==3){
        int u=5*N-3*a[2],v=8*N-16*a[1];
        out.push_back({min(u,v),min(2*u-3,2*v-16),min(u,v),min(u-3,v-16),true});
    }
    for(int m=1;m<(1<<depth);m++){
        if(depth==3&&(m==2||m==4))continue;
        if(depth>3&&m<=(1<<(depth-1)))continue;
        if(depth==4&&(m==12||m==15))continue;
        int lo=0,hi=0;vector<int> rem;
        for(int i=0;i<depth;i++){
            if(m>>i&1){lo+=a[i];hi+=a[i]+1;}
            else rem.push_back(a[i]);
        }
        bool eligible[2]={true,true};
        if(depth>3||m==5||m==6){
            for(int c=0;c<2;c++){
                int s=c?hi:lo,level=T(s);
                for(int i:rem){
                    eligible[c]&=8*(s+2*(i+c))<level;
                    s+=i+c;
                }
            }
        }
        if(!eligible[0])continue;
        int top=(4*lo<=N&&4*hi>=N)?5*N:max(T(lo),T(hi));
        out.push_back({top,min(8*N+4*(lo+hi),16*N-12*(lo+hi)),T(lo),T(hi),eligible[1]});
    }
    return out;
}
I totals[8][50][50]={};
struct Rat{
    W n,d;
    Rat(W a,W b=1):n(a),d(b){assert(b>0);}
    Rat operator+(Rat x)const{return {n*x.d+x.n*d,d*x.d};}
    Rat operator-(Rat x)const{return {n*x.d-x.n*d,d*x.d};}
    Rat operator/(Rat x)const{return {n*x.d,d*x.n};}
    Rat operator*(Rat x)const{return {n*x.n,d*x.d};}
    bool operator<(Rat x)const{return n*x.d<x.n*d;}
    I floor()const{return (n*Qstep-(n<0?d-1:0))/d;}
    I ceil()const{return (n*Qstep+(n>=0?d-1:0))/d;}
};
void terminal(int depth, const vector<Candidate>& old,int h,int mult){
    int z=a[depth-1],s=sum(depth-1);
    if(z<(h-8*s)/56)return;
    if((depth&1)&&z>=(5*N-8*(s+depth-1))/24)return;
    auto parent=old;
    if(depth&1){
        int b=8*(s+3*z),c=b+8*(depth+2);
        parent.push_back({c,b+c,b,c,true});
    }
    int e=0,p=0;
    for(const auto& i:parent){
        e=max(e,i.upper);
        for(const auto& j:parent)p=max(p,&i==&j?i.center2:i.upper+j.upper);
    }
    int d=0,pair=0;
    for(auto v:choices(depth))if(v.permitted){
        d=max(d,min(v.first,v.last)-e);
        pair=max(pair,v.first+v.last-p);
    }
    int d2=mult==1?max(d,pair-d):d;
    if(!d2)return;
    I r=((I)Qstep*(h-8*s-8*z)+8*z-1)/(8*z);
    if(depth&1)r=max(r,I(2)*Qstep);
    if(r>=Tail)return;
    I val=0;
    for(int b:{d,d2}){
        I i=min(I(Tail),r+I(Qstep)*b/(8*z+8));
        val+=max(I(0),((depth&1)?f[i]-f[r]:F[r]-F[i])-4000);
    }
    I val2=0;
    if(mult==1){
        // Obtain a bound for both parent values before clipping per scale.
        int bound=0;
        for(size_t i=0;i<old.size();++i)for(size_t j=0;j<old.size();++j)
            bound=max(bound,i==j?old[i].center2:old[i].upper+old[j].upper);
        auto pairMean=[&](int w){
            Rat two=Rat(bound-8*(2*s+depth-1),8*w)-Rat(2);
            if(depth&1){
                two=max(two,Rat(h-8*s,8*w)+Rat(1));
                two=max(two,Rat(4));
            }
            return two/Rat(2);
        };
        I index=((pairMean(z)+pairMean(z+1))/Rat(2)).ceil();
        I low=0,both=0;
        for(auto c:choices(depth))if(c.permitted&&c.center2>bound){
            low=max<I>(low,min(c.first,c.last));
            both=max<I>(both,c.first+c.last);
        }
        Rat mid=Rat(2*z+1,2);
        Rat hat=Rat(2)/(Rat(1,z)+Rat(1,z+1));
        Rat gua=Rat(both,2)-Rat(4)*(mid-hat);
        Rat minarg=Rat(1+(depth&1));
        Rat mu=(gua/Rat(8)-Rat(s)-Rat(depth-1,2))/hat-Rat(1);
        Rat left=(Rat(low,8)-Rat(s+depth-1))/Rat(z+1)-Rat(1);
        Rat right=(Rat(min<I>(low+12*depth,5*N),8)-Rat(s))/Rat(z)-Rat(1);
        I x=max(minarg,left).floor(),y=max(minarg,right).ceil(),m=max(x,mu.floor());
        if(index<m&&y<=Tail){
            auto g=[&](I arg){return (depth%2)?f[arg]:-F[arg];};
            I num=g(x);
            if(x<y)num=(W(g(x))*(y-m)+W(g(y))*(m-x)-((depth%2)?0:y-x-1))/(y-x);
            val2=max(I(0),num-g(index)-4001);
        }
    }
    W den=7*mult;
    for(int i=0;i<depth;i++)den*=a[i]+1;
    W coef=W(100000)*N;
    totals[depth][a[0]][a[1]]+=max(coef*val/(2*den*(z+1)),coef*val2/(den*z));
}
void visit(int d, const vector<Candidate>& parent,int high){
    int top=d?a[d-1]:49;
    if(d>=2)top=min(top,24);
    for(int v=4;v<=top;v++){
        a[d]=v;
        if(d>=1&&a[0]+4*a[1]>=N)continue;
        int n=d+1;
        if(n<3){visit(n,parent,high);continue;}
        int s=sum(n);
        if((n&1)&&8*(s+n+2*(v+1))>5*N)continue;
        if(n>=4){
            int mul=1;
            for(int i=1;i<n;i++){
                int run=1;
                for(int j=0;j<i;j++)if(a[i]==a[j])++run;
                mul*=run;
            }
            terminal(n,parent,high,mul);
        }
        if(n==7)continue;
        if((n==4||n==6)&&8*(s+n+15)>=5*N)continue;
        auto all=parent;
        for(auto q:choices(n))all.push_back(q);
        int peak=0,low=0;
        for(auto q:all){
            peak=max(peak,q.upper);
            if(q.permitted)low=max(low,q.last);
        }
        
        if((n&1)&&low<=8*(s+n+2*(v+1)))continue;
        visit(n,all,peak);
    }
}
int main(){
    table();
    visit(0,{},0);
    for(int d=4;d<=7;d++)for(int i=0;i<50;++i)for(int j=0;j<=i;++j)
        if(totals[d][i][j])cout<<d<<" "<<i<<" "<<j<<" "<<totals[d][i][j]<<"\n";
}

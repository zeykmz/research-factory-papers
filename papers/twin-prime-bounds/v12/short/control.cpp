// Direct independent control for the short three-term estimate.
// g++ -std=c++17 -O3 control.cpp -lgmpxx -lgmp -o control
// ./control < weights.txt
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <gmpxx.h>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error "Assertions required"
#endif
using L=std::int64_t;
using W=__int128;
constexpr int P=200000,N=10000,D=100000;
constexpr L Q=1000000000000LL;
constexpr int fac[]={1,1,2,6,24,120};
int weight[1001],left[1001],cuts=0;
void input(){
    int x,y,h;
    std::cin>>h;
    assert(h==D);
    while(std::cin>>x>>y){
        assert(x>left[cuts] && x<=1000 && y<=h && y>=0);
        std::fill(weight+left[cuts],weight+x,h);
        left[++cuts]=x;
        h=y;
    }
    assert(h==0 && left[cuts]==1000 && left[1]==120 && weight[282]==0 && weight[281]>0);
    weight[1000]=0;
}
L table[2][12*P+1];
void build(){
    // Integer prefix sums, independent of trapezoid increment order.
    W twice[2]={0,0};
    for(int j=P;j<=12*P;++j){
        int k=j-P;
        for(int g=0;g<2;++g){
            auto& val=table[g][j];
            W top=g==0?4*W(Q)*P:0;
            if(k>=P){
                top+=twice[1-g]+table[1-g][k]-table[1-g][P];
                twice[1-g]+=2*W(table[1-g][k]);
            }
            val=top/(2*j);
            assert(0<=val && val<=2*Q);
        }
    }
}
L ordinate(int kind,L num,int den){
    // 0: F above, 1: f below, 2: f above.
    if(kind && num<=2*den)return 0;
    L pos=(num*P+(kind==2?den-1:0))/den;
    assert(pos>=P);
    if(pos>12*P) {
        assert(kind!=0);
        pos=12*P;
        if(kind==2)kind=0;
    }
    return table[kind>0][pos]+(kind==1?-25:25);
}
W ceiling(W a,W b){assert(a>=0 && b>0);return a/b+(a%b!=0);}
L output(W z){assert(0<=z && z<9000000000000000000LL);return L(z);}
void baseline(){
    constexpr int n=100000,a=12000;
    const auto empty=ceiling(1000000*W(n)*ordinate(0,62500,a),a);
    W single=0,pair=0;
    std::vector<L> upper(62501);
    for(int k=a;k<=62500;++k)upper[k]=ordinate(0,k,a);
    for(int j=28199;j>=a;--j){
        int c=weight[j/100];
        auto level=[](int q){return std::min(125000,200000-3*q)/2-q;};
        L f=ordinate(1,level(j+1),a);
        assert(f>0);
        single+=W(1000000)*c*f/((j+1)*L(a));
        for(int i=j;i<28200;++i){
            int g=c+weight[i/100]-D;
            if(g<=0)break;
            int b=level(i+1)-j-1;
            assert(b>a && i+j+2<=43600);
            assert(i<25000 ? i+4*j+5<=n : 5*i+4*j+9<=2*n);
            pair+=ceiling(W(1000000)*g*upper[b],W(i)*j*a*(1+(i==j)));
        }
    }
    std::cout<<output(empty)<<" "<<output(single)<<" "<<output(pair)<<" "<<output(empty+pair-single)<<"\n";
}
int peak(int s){
    // Return 8N times T(s/N) via its distance from the maximum.
    int d=4*s-N;
    return 5*N+(d<0?d:-3*d);
}
int eligible(int s,int omitted){
    return s+4*omitted<N && 5*s+4*omitted<2*N?peak(s):0;
}
void correction(){
    W sum=0;
    L count=0;
    for(int k=3*N/25-1;k>=N/1000;--k)
    for(int j=k;5*j<N && 2*j+3*k<5*N/8;++j) {
        const int cap=std::min({N/4,N-4*j,5*N/8-j-3*k});
        for(int i=j;i<cap;++i){
            int g=weight[i/10]+weight[j/10]-D;
            if(g<=0) break;
            ++count;
            int x=i+1,y=j+1,z=k+1,s=x+y+z;
            assert(x+4*y<=N);
            int h=std::max({peak(x),peak(s-z),peak(s),eligible(s-y,y),
                           eligible(s-x,x),std::min(8*(N-2*y),5*N-3*z)});
            L diff=ordinate(2,5*N-8*(i+j+k),8*k)-ordinate(1,h-8*s,8*z);
            int ties=(1+(i==j))*(1+(k==j)+(k==i));
            sum+=ceiling(W(diff)*(10*N)*g,L(k)*k*i*j*ties);
        }
    }
    std::cout<<N<<" "<<output(sum)<<"\n";
    std::cerr<<"third correction cells "<<count<<"\n";
}
// For the deficit, evaluate R only at complete weight profiles, and
// enumerate sorted individual fine exponent indices within each profile.
int slots[8],fine[8],r;
unsigned long profiles[9]={},cells[6][6]={};
unsigned long reciprocal[1001];
mpz_class accumulator[6][6];
void visit(int p,int remainder,int loss,int multiplicity){
    if(p==r){
        assert(1<=remainder && remainder<r && r<=5);
        ++cells[r][remainder];
        constexpr int v[6][6]={{},{},{},{},{0,1,4,1},{0,1,11,11,1}};
        mpz_class amount=loss*(fac[r]/multiplicity)*v[r][remainder];
        for(int a=0;a<r;++a)amount*=reciprocal[fine[a]];
        accumulator[r][remainder]+=amount;
        return;
    }
    int low=left[slots[p]],high=left[slots[p]+1]-1;
    if(p>0)low=std::max(low,fine[p-1]);
    if(p+1==r){
        low=std::max(low,remainder-r+1);
        high=std::min(high,remainder-1);
    }
    high=std::min(high,(remainder-1)/(r-p));
    for(int k=low;k<=high;++k){
        fine[p]=k;
        int run=1;
        for(int h=p;h && fine[h-1]==k;--h)++run;
        visit(p+1,remainder-k,loss,multiplicity*run);
    }
}
void search(int p,int lo,int hi){
    if(p==r){
        if(hi<=1000 || lo>=1000)return;
        int residual=D;
        for(int m=0;m<r;++m){
            int w=weight[left[slots[m]]];
            residual-=w;
            for(int n=m+1;n<r;++n)residual+=std::max(0,w+weight[left[slots[n]]]-D);
        }
        if(residual>=0)return;
        ++profiles[r];
        assert(r==4 || r==5);
        visit(0,1000,-residual,1);
        return;
    }
    for(int q=(p?slots[p-1]:1);q<cuts && lo+(r-p)*left[q]<1000;++q){
        slots[p]=q;
        search(p+1,lo+left[q],hi+left[q+1]);
    }
}
void mass(){
    static_assert(sizeof(unsigned long)>=8);
    for(int k=120;k<1000;++k)reciprocal[k]=1+(Q-1)/k;
    mpq_class result=0;
    for(r=3;r<=8;++r){
        search(0,0,0);
        std::cout<<"profiles "<<r<<" "<<profiles[r]<<"\n";
        if(profiles[r]){
            mpz_class den=D*fac[r]*fac[r-1];
            for(int k=0;k<r;++k)den*=static_cast<unsigned long>(Q);
            for(int j=1;j<r;++j){
                int b=(120+j)*(1000-j),a=b-120*j*r;
                mpq_class partial(accumulator[r][j]*1000*a,den*b);
                partial.canonicalize();
                result+=partial;
            }
            std::cerr<<"ordered positive sections "<<r;
            for(int j=1;j<r;++j)std::cerr<<" "<<cells[r][j];
            std::cerr<<"\n";
        }
    }
    std::cout<<"mass "<<result<<"\n";
    mpq_class charge=result*mpq_class(10,3)*mpz_class("1000000000000000000");
    std::cout<<"charge "<<(charge.get_num()+charge.get_den()-1)/charge.get_den()<<"\n";
}
int main(){
    input();
    build();
    baseline();
    correction();
    mass();
}

// Direct reconstruction of the five columns of matrix.txt. Include the independent
// fourth-level evaluator from v8. Do not include any production kernels of v9.
#include "sweep.hpp"
#include <utility>
#include <vector>
using std::array;
using std::pair;
using std::vector;
using Region=array<I,5>;
constexpr I M=200000, R=10000000000000LL, D=1000000000;
vector<I> ordinates(12*M+1);
void init(){
    // Integrate both delayed equations from the previous *integer* point.
    vector<I> upper(12*M+1);
    Wide up=4*Wide(R)*M,down=0;
    upper[M]=2*R;
    for(int i=M+1;i<=12*M;i++){
        if(i>2*M)down+=upper[i-M-1]+upper[i-M];
        if(i>3*M)up+=ordinates[i-M-1]+ordinates[i-M];
        upper[i]=up/(2*i);
        ordinates[i]=down/(2*i);
    }
}
int T(int n,int a){
    return a*4<=n?4*(n+a):8*n-12*a;
}
I v4(I n,I i,I j,I k){
    auto V=[&](int a,int b,int v){
        return min(T(n,a+v),8*(int(n)-2*b))-8*(a+b+3*v);
    };
    if(max(V(i,j,k),V(j,i,k))<=0)return 0;
    Wide tot=0;
    for(int p=0;p<2;p++){
        Wide sum=0;
        for(int m=0;m<8;m++){
            I z=k+(m>>2),x=V(i+(m&1),j+((m>>1)&1),z),y=8*z;
            if(x<=0){sum-=(-Wide(x)*1000000000000000+y-1)/y;continue;}
            x=min(x,2*y);
            Wide a=x+2*y;
            sum+=Wide(4000000000000000LL)*y*x*(3*a*a+x*x)/(3*a*a*a*a);
        }
        std::swap(i,j);
        tot=max(tot,sum);
    }
    return 125*n*tot/((i+1)*(j+1)*k*(k+1));
}
struct Three {
    int n,i,j,k,d,base,ref;
    Three(int N,int t,int u,int v):n(N),i(t),j(u),k(v),d(t+u+3*v){
        auto upper=[&](int a,int b){return min({4*(n+a+k+2),8*n-12*(a+k),8*(n-2*b)});};
        base=max(upper(i,j),upper(j,i));
        ref=max(base,8*(d+5));
    }
    I increment(int to) const {
        if(to<=ref)return 0;
        int index=2*M;
        if(base>8*d) index+=((base-8*d)*M+8*k-1)/(8*k);
        if(index>=12*M)return 0;
        int end=min<I>(12*M,index+M*(to-ref)/(8*(k+1)));
        I diff=ordinates[end]-ordinates[index]-4000;
        if(diff<=0)return 0;
        return Wide(n)*100000*diff/(i+1)/(j+1)/k/(k+1)/(1+(i==j));
    }
    I close() const {
        // K is the maximum of two separate uniform lower bounds.
        int h=min(T(n,j+k),T(n,j+k+2));
        int a=min({h,8*n-16*(j+1),5*n-3*(i-j+1)});
        int b=min({h,8*(n-i-j-2),(56*n+48*j)/13});
        return increment(max(a,b));
    }
    bool union_covers(int b) const {
        // Enumerate ordered ternary assignments. For each q and each group form
        // all intervals directly from the lower and upper residuals on the box.
        int L=6*b-24*n+1,U=16*n-2*b-1,w=U-L,S=3*b-L;
        if(w<0)return false;
        int x[]={i,j,k},v=24*(k+1);
        pair<int,int> segments[27*12];
        int count=0;
        for(int u=0;u<27;u++){
            int lo[3]={},hi[3]={};
            int tag=u;
            for(int t=0;t<3;t++){
                int group=tag%3;tag/=3;
                lo[group]+=24*x[t];
                hi[group]+=24*(x[t]+1);
            }
            if(hi[1]>U)continue;
            int l=hi[0],h=min({8*n,S-hi[2],3*b-hi[1]-hi[2]});
            if(l>h)continue;
            for(int q=0;q<=3;q++){
                int r=q*v,p=(q+1)*w;
                if(r>p)break;
                auto add=[&](int x,int y){
                    if(x<=y)segments[count++]={x,y};
                };
                if(U-hi[1]>=r&&U-lo[1]<=p){add(l,h);break;}
                add(max(l,hi[0]+r),min(h,lo[0]+p));
                add(max(l,S-lo[2]-p),min(h,S-hi[2]-r));
            }
        }
        std::sort(segments,segments+count);
        int last=0;
        for(int a=0;a<count;a++){
            if(segments[a].first>last)return false;
            last=max(last,segments[a].second);
        }
        return last==8*n;
    }
    I delayed() const {
        if(ref+1>=5*n||!union_covers(ref+1))return 0;
        int a=ref+1,b=5*n-1;
        while(a<b){
            int m=(a+b+1)/2;
            if(union_covers(m))a=m;
            else b=m-1;
        }
        return increment(a);
    }
    I first() const {
        constexpr I C=358904;
        if(2*d<n+i||d+2*i<n||8*d+3*k<5*n||2*d+3*(i+k)<2*n)return 0;
        I bot=0,top=C*n;
        for(int mask=0;mask<8;mask++){
            int a=i+(mask&1),b=j+((mask>>1)&1),z=k+(mask>>2);
            bot=max({bot,C*(a+b+3*z),C*(17*n+6*z)/29,C*(7*n+6*b)/13,C*(n-2*(b+z))});
            top=min({top,C*(n-a-2*z),C*(7*n+3*(a+b))/13,C*(5*n-3*(b-z))/8,
                     C*(11*n-6*a+6*b)/17,C*(8*n+3*a)/14,C*5*n/8});
            if(top<=bot)return 0;
        }
        I A=(Wide(bot-C*d)*D+C*k-1)/(C*k),B=Wide(top-bot)*D/(C*k+C);
        assert(A>=0&&B>=0&&2*(A+B)<D);
        return Wide(n)*(B*(D-2*A)-B*B)/(i+1)/(j+1)/k/(k+1);
    }
};
Region out[20][20][13];
void evaluate(int n,int step,bool original){
    Check fourth{n,step};
    #pragma omp parallel for collapse(2) schedule(dynamic)
    for(int jt=9;jt<20;jt++)
    for(int it=17;it<20;it++){
        for(int j=n/100*jt;j<n/100*(jt+1);j++){
            int first=max(j+original,n/100*it);
            for(int i=first;i<(it+1)*n/100&&i+4*j+5<=98*n/100;i++){
                int l=n/20,h=min(j,12*n/100);
                while(l<h){
                    int mid=(l+h)/2;
                    if(fourth.inactive(i,j,mid))h=mid;
                    else l=mid+1;
                }
                for(int k=l;k<min(j,12*n/100)&&8*(i+j+3*k)<5*n;k++){
                    auto &r=out[it][jt][100*k/n];
                    if(original){
                        if(j>=n/10&&k>=6*n/100&&k<11*n/100)r[0]+=v4(n,i,j,k);
                        continue;
                    }
                    Three p(n,i,j,k);
                    if(200*i>=37*n&&20*j>=3*n&&10*k<n)r[1]+=p.close();
                    if(50*i>=9*n&&200*j>=19*n&&20*j<3*n&&100*k>=6*n&&100*k<11*n){
                        r[2]+=p.delayed();
                        if(40*k>=3*n)r[3]+=p.first();
                    }
                    if(i==j||j<n/10||200*j>=39*n||100*k<6*n||8*(p.d+5)>=5*n)continue;
                    if(50*i>=9*n&&20*j<3*n&&40*k<3*n)continue;
                    if(fourth.trial(i,j,k,-1)<=72*(p.d+5))continue;
                    int cap=fourth.trial(i,j,k,1);
                    if(cap<45*n)r[4]+=fourth.price(i,j,k,cap);
                }
            }
        }
    }
}
int main(int argc,char**argv){
    if(argc!=4)return 1;
    int a=std::atoi(argv[1]),b=std::atoi(argv[2]),step=std::atoi(argv[3]);
    if(a<1000||a>10000||a%1000||b<1000||b>16000||b%1000||step<1||step>4)return 2;
    init();
    evaluate(a,step,true);
    evaluate(b,step,false);
    for(int i=0;i<20;i++)for(int j=0;j<=i;j++)for(int k=0;k<13;k++){
        auto &r=out[i][j][k];
        if(*std::max_element(r.begin(),r.end())==0)continue;
        std::cout<<i<<" "<<j<<" "<<k;
        for(auto v:r)std::cout<<" "<<v;
        std::cout<<"\n";
    }
}

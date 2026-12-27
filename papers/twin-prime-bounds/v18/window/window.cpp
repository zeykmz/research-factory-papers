// A first-factor estimate on each product section, with a direct alternative.
#ifdef NDEBUG
#error use assertions
#endif
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <cstdlib>
#include <cstdint>
using namespace std;
using Z=__int128;
using I=long long;
constexpr I Q=1000000000000LL, referencePrice=10*Q/3;
constexpr int Y=60000, M=100000, mesh=200000, top=12*mesh;
static I F[top+1],f[top+1],part[7501][209];
int W[1000];
I up(I a,I b){return a/b+(a%b!=0);}
I endpoint(int H,int s,bool positive){
    I Z0=I(H)*mesh;
    int i=positive?Z0/(60*s):up(Z0,60*s);
    assert(i>=mesh);
    if(positive)return up(1000*(F[min(i,top)]+25),s);
    return 1000*((i<=top?F[i]:f[top])-25)/s;
}
void prepare(const char *path){
    ifstream in(path);int a,b,c=0,d;
    assert(in>>d&&d==M);
    while(in>>a>>b){
        assert(c<a&&a<=1000&&b>=0&&b<=d);
        while(c<a)W[c++]=d;
        d=b;
    }
    assert(c==1000&&d==0);
    Z sf=0,sF=4*Z(Q)*mesh;
    for(int i=mesh;i<=top;i++){
        if(i>2*mesh)sf+=F[i-mesh]+F[i-mesh-1];
        if(i>3*mesh)sF+=f[i-mesh]+f[i-mesh-1];
        F[i]=sF/(2*i);f[i]=sf/(2*i);
    }
    for(int H=30000;H<=37500;H++)
        for(int s=40;s<=208;++s)
            part[H-30000][s]=max<I>(0,endpoint(H,s,false)-endpoint(H,s+1,true));
}
void add(I& a,Z x){
    assert(a>=0&&x>=0&&x<=INT64_MAX-a);
    a+=static_cast<I>(x);
}
#include "add.inc"
struct Data{
    I profiles=0,paid=0,first=0,direct=0,both=0;
};
Data rows[6][5][251];
struct Task{
    int r,j,k[5];
    void emit(int z){
        Data& out=rows[r][j][k[0]];
        ++out.profiles;
        int H[209],D=36000, l[32],u[32],n=0;
        for(int s=40;s<=208;++s)H[s]=30000+30*s;
        for(int mask=1;mask<(1<<r)-1;mask++){
            int sum=0,size=0;
            for(int p=0;p<r;p++)if(mask>>p&1){sum+=k[p];++size;}
            int lo=sum+max(0,j-r+size),hi=sum+min(size,j);
            if(hi<=435){l[n]=lo;u[n]=hi;n++;}
            D=max(D,min(Y-60*hi,24000+36*lo));
            if(hi>=460)continue;
            #pragma omp simd
            for(int s=40;s<=208;++s){
                H[s]=max(H[s],min(Y-60*(hi+s+1),24000+36*(lo+s)));
            }
        }
        for(int s=40;s<=208;s++)if(D>36000)H[s]=max(D,H[s]);
        auto firstsum=[&](){I first=25*(F[top]+25);
            for(int s=40;s<=208;++s)first-=part[H[s]-30000][s];
            return first;};
        I original=firstsum();
        widen<619>(H,l,u,n);
        widen<614>(H,l,u,n);
        widen<609>(H,l,u,n);
        widen<604>(H,l,u,n);
        widen<599>(H,l,u,n);
        I first=25*(F[top]+25),direct=up(2*Q*Y,D);
        for(int s=40;s<=208;++s){
            int h=D>36000?max(D,H[s]):H[s];
            assert(30000<=h&&h<=37500);
            first-=part[h-30000][s];
        }
        assert(first>2*Q&&first<5*Q);
        I x=max<I>(0,referencePrice-original),y=max<I>(0,referencePrice-direct); I improved=max<I>(x,referencePrice-first);
        if(!improved&&!y)return;
        Z num=Z(z)*1000000000*(j==1||j==r-1?1:(r==4?4:11));
        Z den=Z(M)*(r==5?24:6);
        int rep=1;
        for(int p=0;p<r;p++){
            rep=p&&k[p-1]==k[p]?rep+1:1;
            den*=rep*(k[p]*r+j);num*=r;
        }
        ++out.paid;
        add(out.first,num*x/den);
        add(out.direct,num*y/den);
        add(out.both,num*max(improved,y)/den);
    }
    template<int p> void generate(int remainder,int value){
        static_assert(p>=1&&p<=4);
        assert(1<=p&&p<r&&r<=5&&remainder>=0&&remainder<1000);
        int low=k[p-1];
        if(value+(r-p)*(M-W[k[0]])<=0)return;
        if(p==r-1) low=remainder;
        if(low<k[p-1])return;
        for(int i=low;i*(r-p)<=remainder;i++){
            int move=W[i];
            for(int h=0;h<p;h++)move-=max(0,W[k[h]]+W[i]-M);
            k[p]=i;
            if(p==r-1){if(value+move>0)emit(value+move);return;}
            if constexpr(p<4)generate<p+1>(remainder-i,value+move);
            else std::abort();
        }
    }
    void run(int a,int b,int first){
        r=a;j=b;k[0]=first;
        generate<1>(1000-j-first,W[first]-M);
    }
};
int main(int argc,char**argv){
    assert(argc==2);prepare(argv[1]);
    #pragma omp parallel for schedule(dynamic,1)
    for(int first=120;first<250;first++)for(int r=4;r<=5;r++)for(int j=1;j<r;++j){
        Task task;
        if(first*r<1000)task.run(r,j,first);
    }
    I total=0;
    for(int r:{4,5}){
        I hits=0,plus=0;
        for(int j=1;j<r;j++)for(int first=120;first<250;first++){
            Data a=rows[r][j][first];
            if(!a.profiles)continue;
            cout<<r<<' '<<j<<' '<<first<<' '<<a.profiles<<' '<<a.paid<<' '<<a.first<<' '<<a.direct<<' '<<a.both<<"\n";
            hits+=a.profiles;plus+=a.paid;
            add(total,a.both);
        }
        cerr<<r<<" "<<hits<<" "<<plus<<" "<<total<<endl;
                           assert(hits==(r==4?1567829:7083081));
    }
}
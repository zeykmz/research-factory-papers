// Compute additional savings on the switched product for least exponent >= 1/5.
// One row per length, section number and least thousandth index.
#ifdef NDEBUG
#error use assertions
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <cstdlib>
#include <cstdint>
using namespace std;
using Z=__int128;
using I=long long;
constexpr I B=1000000000000LL, cap=3231367129212LL, U=10000000000LL;
constexpr int Y=60000, M=100000;
int W[1000];
I ceilq(I x,I y){assert(y>0&&x>=0);return x/y+(x%y!=0);}
struct Cost{
  int price[165];
};
Cost leftSide[1501],upperChild[2][1000],block;
I penalty[50][1501];
int viaT[1000][50];
void prepare(const char* path){
    ifstream in(path);int a,b,c=0,d;
    assert(in>>d&&d==M);
    while(in>>a>>b){
        assert(c<a&&a<=1000&&b>=0&&b<=d);
        while(c<a)W[c++]=d;
        d=b;
    }
    assert(c==1000&&d==0);
    constexpr int mesh=200000;
    static I tab[12*mesh+1],small[12*mesh+1];
    Z x=4*Z(B)*mesh,y=0;
    for(int i=mesh;i<=12*mesh;i++){
        if(i>3*mesh)x+=small[i-mesh]+small[i-mesh-1];
        if(i>2*mesh)y+=tab[i-mesh]+tab[i-mesh-1];
        tab[i]=x/(2*i);small[i]=y/(2*i);
    }
    for(int q=35;q<200;q++){
        auto cost=[&](int h,bool upper)->int{
            if(upper && h<36300)return 2000000000;
            assert(36000<=h&&h<=37500);
            I amount;
            if(q>=107){
                I den=(h-12000-60*q)*(q+1);
                amount=upper?ceilq(2*U*Y,den):2*U*Y/den;
            }else{
                I num=I(h-12000-60*q)*mesh, den=(q+1)*(q+1);
                int i=upper?num/(60*q):ceilq(num,60*q);
                assert(i>=mesh && i<=12*mesh);
                amount=upper?ceilq((tab[i]+25)*10,den):(tab[i]-25)*10/den;
                amount-=4800000000000LL/den;
            }
            assert(amount>0&&amount<2000000000);
            return (int)amount;
        };
        for(int h=36000;h<=37500;h++)
            leftSide[h-36000].price[q-35]=cost(h,false);
        block.price[q-35]=cost(min(30000+(12000+60*q)/2,Y-3*(12500+60*(q+1))/2),true);
        for(int k=0;k<1000;k++)for(int m=1;m<=2;m++){
            int K=min(Y-60*(k+q+m+1),24000+36*(k+q));
            upperChild[m-1][k].price[q-35]=cost(K,true);
        }
    }
    for(int s=0;s<50;s++){
        int a=12000+10*s,b=a+10;
        for(int k=125;k<200;k++)
            viaT[k][s]=min(Y-60*(k+1)-b,24000+36*k+3*a/5);
        for(int h=36000;h<=37500;h++){
            if(h<3*b)penalty[s][h-36000]=ceilq(2*U*Y*(3*b-h),I(h-b)*(36000-2*b));
        }
    }
}
void add(I& a,Z x){
    assert(a>=0&&x>=0&&x<=INT64_MAX-a);
    a+=static_cast<I>(x);
}
struct Data{
    I profiles=0,paid=0,active=0,full=0;

};
Data rows[6][5][251];
struct Task{
    int r,j,k[5];
    void emit(int z){
        Data& out=rows[r][j][k[0]];
        ++out.profiles;
        int H[50],D=36000;
        const Cost* eligible[16];int m=0;
        for(int mask=1;mask<(1<<r)-1;mask++){
            int sum=0,size=0;
            for(int p=0;p<r;p++)if(mask>>p&1){sum+=k[p];++size;}
            int lo=sum+max(0,j-r+size),hi=sum+min(size,j);
            if(size<=2&&lo<=360){assert(m<16&&hi-lo>=1&&hi-lo<=2);eligible[m++]=&upperChild[hi-lo-1][lo];}
            if(lo>=125&&hi<=400)D=max(D,min(Y-60*hi,24000+36*lo));
        }
        // Chord and direct credits cannot be positive on this restricted set.
        if(cap*D>=2*B*Y)return;
        fill(H,H+50,D);
        bool tail=false;
        Cost child=block;
        for(int l=0;l<m;l++){
            const int* u=eligible[l]->price;
            #pragma omp simd
            for(int q=0;q<165;q++)child.price[q]=min(child.price[q],u[q]);
        }
        for(int p=0;p<r;p++){
            int x=k[p];
            if(x<=179||(x>=209&&x<390))tail=true;
            if(x>=125&&x<200)for(int s=0;s<50;s++)H[s]=max(H[s],viaT[x][s]);

        }
        I surplus=0,main=0;
        I prevvalue=-1;int last=-1;
        for(int s=0;s<50;s++){
            int t=12000+10*s,hi=t+10;
            int h=max(H[s],30000+t/2);
            if(!tail&&h<3*hi)continue;
            if(h!=last){
                I value=0;
                const int *cost=leftSide[h-36000].price;
                #pragma omp simd reduction(+:value)
                for(int q=0;q<160;q++)value+=max(0,cost[q]-child.price[q]);
                prevvalue=value;last=h;
            }
            I net=prevvalue-penalty[s][h-36000];
            if(h>=3*hi)for(int q=160;q<165;q++)net+=max(0,leftSide[h-36000].price[q]-child.price[q]);
            if(net<=0)continue;
            I payment=net*1000/hi;
            surplus+=payment;
            if(h>=3*hi)main+=payment;
        }
        if(surplus==0)return;
        Z num=Z(z)*1000000000*(j==1||j==r-1?1:(r==4?4:11));
        Z den=Z(M)*(r==5?24:6);
        int rep=1;
        for(int p=0;p<r;p++){
            rep=p&&k[p-1]==k[p]?rep+1:1;
            den*=rep*(k[p]*r+j);num*=r;
        }
        ++out.paid;
        add(out.active,num*main/den);
        add(out.full,num*surplus/den);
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
    for(int first=120;first<250;first++)for(int r=4;r<=5;++r)for(int j=1;j<r;++j){
        Task task;
        if(first*r<1000)task.run(r,j,first);
    }
    I absolute=0,active=0;
    for(int r=4;r<=5;r++){
        I hits=0,plus=0;
        for(int j=1;j<r;j++)for(int first=120;first<250;++first){
            Data a=rows[r][j][first];
            if(!a.profiles)continue;
            cout<<r<<' '<<j<<' '<<first<<' '<<a.profiles<<' '<<a.paid<<' '<<a.active<<' '<<a.full<<"\n";
            hits+=a.profiles;plus+=a.paid;
            add(active,a.active);add(absolute,a.full);
        }
        cerr<<r<<" "<<hits<<" "<<plus<<" "<<active<<" "<<absolute<<endl;
        assert(hits==(r==4?1567829:7083081));
    }
}

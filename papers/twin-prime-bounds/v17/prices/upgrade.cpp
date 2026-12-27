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
I penalty[50][1501],meanpen[50][1501],basic[50][1501];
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
            if(upper && h<=36000)return 2000000000;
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
            if(K<36300&&k<209&&K-60*(k+m+q+1)<12500)K=0;
            upperChild[m-1][k].price[q-35]=cost(K,true);
        }
    }
    for(int s=0;s<50;s++){
        int a=12000+10*s,b=a+10;
        for(int k=125;k<200;k++)
            viaT[k][s]=min(Y-60*(k+1)-b,24000+36*k+3*a/5);
        for(int h=36000;h<=37500;h++){
            auto sq=[](I x)->I{return x>0?x*x:0;};
            Z num=Z(B)*Y*(sq(3*b-h)-sq(3*a-h));
            I den=3*I(a)*(h-b)*(36000-2*b);
            meanpen[s][h-36000]=(num+den-1)/den;
            if(h>3*a){
                auto point=[&](int i)->I{
                    return 4*Z(B)*i*max(0,h-3*i)/(I(h-i)*(h-i));
                };
                I end=min(h,3*b);
                basic[s][h-36000]=Z(point(a)+point(b))*30000*(end-3*a)/(end*a);
            }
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
        int H[50],D=36000,peak=36000;
        bool tail=false;
        I chord=0;
        auto d=[](int x){return min(Y-60*x,24000+36*x);};
        auto saving=[](int h){return cap-ceilq(2*B*Y,h);};
        const Cost* eligible[16];int m=0;
        for(int mask=1;mask<(1<<r)-1;mask++){
            int sum=0,size=0;
            for(int p=0;p<r;p++)if(mask>>p&1){sum+=k[p];++size;}
            int lo=sum+max(0,j-r+size),hi=sum+min(size,j);
            if(size<=2&&lo<=362){assert(m<16&&hi-lo>=1&&hi-lo<=2);eligible[m++]=&upperChild[hi-lo-1][lo];}
            if(size<=2&&lo>=209&&hi<=390)tail=true;
            if(lo>=125&&hi<=400&&lo<=390&&hi>=360){
                I l=saving(d(lo)),h=saving(d(hi)),cm=min(l,h);
                if(cm>=0){
                    I width=(hi-lo)*r,right=(hi-sum)*r-j*size;
                    I price=cm+((l-cm)*right+(h-cm)*(width-right))*(121+j-r)/(121*width);
                    int L=lo<=375&&hi>=375?37500:max(d(lo),d(hi));
                    if(chord<price||(chord==price&&peak>L))chord=price,peak=L;
                }
            }
            if(lo>=125&&hi<=400)D=max(D,min(Y-60*hi,24000+36*lo));
        }
        I whole=max(I(0),saving(D));
        fill(H,H+50,D);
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
        I old=0;
        for(int i=0;i<50;i++){
            H[i]=max(H[i],36000+5*i);
            old+=basic[i][H[i]-36000];
        }
        auto collect=[&](int second){
            int prev=0;
            I low=0,high=0,extra=0,all=0,partial=0;
            for(int i=0;i<50;i++){
                int a=12000+10*i,b=a+10,h=H[i],u=max(h,second);
                if(h<3*b&&!tail)continue;
                if(u!=prev){
                    auto addpart=[&](int l,int r){
                        I total=0;
                        const int* left=leftSide[u-36000].price;
                        #pragma omp simd reduction(+:total)
                        for(int q=l;q<r;q++)total+=max(0,left[q]-child.price[q]);
                        return total;
                    };
                    low=addpart(0,72);high=addpart(72,160);extra=addpart(160,165);
                    prev=u;
                }
                I y=high+(h>=3*b?extra:0);
                I d=19080-10*i-30;
                I e=low+Z(y)*(399LL*19080*19080+d*d)/(399*d*d);
                I g=max(I(0),2000*e/(a+b)-meanpen[i][h-36000]);
                I other=(low+y-penalty[i][h-36000])*1000/b;
                g=max(g,other);
                all+=g;
                if(h>=3*b)partial+=g;
            }
            return pair<I,I>(all,partial);
        };
        auto [surplus,main]=collect(36000);
        I loss=chord-max(old,whole);
        if(loss>0){
            auto [guard,active]=collect(peak);
            surplus=max(guard,surplus-loss);
            main=max(active,main-loss);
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

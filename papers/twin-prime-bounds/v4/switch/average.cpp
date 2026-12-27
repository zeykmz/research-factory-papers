// Integrate the best certified cost over the switched seven-unit profiles.
#include <cstdint>
#include <algorithm>
#include <array>
#include <iostream>
#include <vector>
#include <fstream>
#include <cassert>
#include <string>
#include <numeric>
using namespace std;
using I=int64_t;
using Z=__int128;
constexpr int bins=20*20*13, span=2*bins, N=1000;
constexpr I Q=1000000000000LL;
constexpr I B=3211533703347000000LL,C=54116282346118231LL;
constexpr int MINSLOT=125, END=400;
constexpr int bounds[]={155,180,200,250,261,277};
int weight(int i){return 6-int(upper_bound(bounds,bounds+6,i)-bounds);}
int fact(int n){return n==0?1:n*fact(n-1);}
I cap=0;
I parent[span];
alignas(64) I raw[2*END][span];
alignas(64) int rows[4*END+1][span];
int width;
void init(const char* file,const char* folder){
    ifstream in(file,ios::binary);
    in.read((char*)raw,2*END*span*sizeof(I));
    assert(in&&in.peek()==EOF);
    I overall=0;
    for(int j=3;j<=7;++j){
        ifstream s(string(folder)+"/sector"+to_string(j)+".log");
        int n,idx;I expected=0;
        s>>idx>>n>>expected;
        assert(s&&idx==j&&n==(j==3?10000:j==4?3600:j==5?1600:j==6?800:600));
        int a,b,c;I v,total=0;
        while(s>>a>>b>>c>>v){
            assert(a>=b&&a<20&&b>=c&&c>=0&&c<13&&v>0&&v<C);
            parent[13*(20*a+b)+c+(j==3?bins:0)]+=v;
            total+=v;
        }
        assert(s.eof()&&total==expected);
        overall+=total;
    }
    assert(overall>0&&overall<C);
    cap=(B+C+1-overall+999999)/1000000;
    width=0;
    for(int i=0;i<span;++i){
        bool live=false;
        I x[END]={};
        for(int m=MINSLOT;m<END;++m){
            assert(raw[m][i]>=0&&raw[m][i]<C);
            x[m]=max<I>(0,raw[m][i]-parent[i]);
            live|=(x[m]>0);
        }
        if(!live)continue;
        auto store=[&](int n,I v){
            rows[n][width]=min<I>(2000000000,v/10000000);
        };
        for(int m=MINSLOT;m<END;++m){
            store(m,x[m]);
            if(m+1==END)continue;
            I a=x[m],b=x[m+1],floor=min(a,b),diff=abs(a-b);
            // Jensen on the guaranteed common part. Use a uniform density
            // lower factor on the extra, chosen by the side of the split.
            store(m+END,floor+diff*31/63);
            store(m+2*END,floor+(Z)diff*123*(a>b?8:3)/(126*11));
            store(m+3*END,floor+(Z)diff*123*(a>b?3:8)/(126*11));
        }
        ++width;
    }
    for(int j=0;j<4*END;++j)
        fill(rows[j]+width,rows[j]+span,0);
    width=(width+7)/8*8;
    cout<<"base savings "<<overall<<" upper cap "<<cap<<" columns "<<width<<endl;
}
// Fallback values and any slots together give a disjoint total at every depth.
I improve(int a[],int n){
    I sum=0;
    for(int i=n;i<n+3;++i)a[i]=4*END;
    const int *p=rows[a[0]],*q=rows[a[1]],*r=rows[a[2]],*s=rows[a[3]];
    if(n<=4){
        #pragma omp simd reduction(+:sum)
        for(int i=0;i<width;++i)
            sum+=max(max(p[i],q[i]),max(r[i],s[i]));
    }else if(n<=8){
        const int *t=rows[a[4]],*u=rows[a[5]],*v=rows[a[6]],*w=rows[a[7]];
        #pragma omp simd reduction(+:sum)
        for(int i=0;i<width;++i)
            sum+=max(max(max(p[i],q[i]),max(r[i],s[i])),max(max(t[i],u[i]),max(v[i],w[i])));
    }else{
        alignas(64) int work[span];
        copy(p,p+width,work);
        for(int j=1;j<n;++j){
            auto t=rows[a[j]];
            #pragma omp simd
            for(int i=0;i<width;++i)work[i]=max(work[i],t[i]);
        }
        sum=accumulate(work,work+width,I(0));
    }
    assert(sum>=0&&sum<C/10000000);
    return sum;
}
constexpr int Y=60000;
I ordinate(I h,I t){
    if(h<=3*t)return 0;
    I s=h-3*t,w=h-t;
    return (Z)4*Q*t*s*(3*w*w+s*s)/((Z)3*w*w*w*w);
}
I bonus(int d,const int k[],int r){
    // All levels are measured in 1/60000. Only singletons with n < .2
    // are used for the nonconstant construction in this terminal rebate.
    I b=0;
    for(int y=12000;y<12500;y+=10){
        int h=d;
        for(int j=0;j<r&&k[j]<200;++j){
            int n=60*k[j];
            h=max(h,min(Y-n-60-y-10,24000+3*(n+y)/5));
        }
        if(h<=3*y)continue;
        I upper=min(h,3*(y+10));
        I v=ordinate(h,y)+ordinate(h,y+10);
        b+=(Z)Y*v*(upper-3*y)/(2*y*upper);
    }
    return b;
}
int main(int argc,char**argv){
    assert(argc==3);
    init(argv[1],argv[2]);
    for(int r:{4,5}){
        I hits=0,plain=0,both=0;
        #pragma omp parallel for schedule(dynamic) reduction(+:hits,plain,both)
        for(int first=125;first<250;++first){
          for(int j=1;j<r;++j){
            int t[5]={first};
            auto rec=[&](auto self,int m,int left)->void{
                if(m<r-1){
                    for(int k=t[m-1];k*(r-m)<=left;++k){
                        t[m]=k;
                        self(self,m+1,left-k);
                    }
                    return;
                }
                t[r-1]=left;
                int w[5],deficit=-7;
                for(int i=0;i<r;++i){
                    w[i]=weight(t[i]);deficit+=w[i];
                    for(int a=0;a<i;++a)deficit-=max(0,w[i]+w[a]-7);
                }
                if(deficit<=0)return;
                ++hits;
                int d=36000,ls[36],cnt=0;
                int sums[32]={};
                I chord=0;
                for(int mask=1;mask<(1<<r)-1;++mask){
                    int a=sums[mask]=sums[mask&(mask-1)]+t[__builtin_ctz(mask)];
                    int m=__builtin_popcount(mask);
                    int l=a+max(0,j-r+m),h=a+min(j,m);
                    d=max(d,min(Y-60*h,24000+36*l));
                    if(h>END)continue;
                    assert(l>=125&&h>l&&h-l<=2);
                    int kind=h-l==1?0:r==4?1:j==m?2:3;
                    ls[cnt++]=l+kind*END;
                    // Interpolate the direct price over this subset.
                    if(h>=360&&l<=390){
                        auto credit=[](int k)->I{
                            I z=min(60000-60*k,24000+36*k);
                            return cap-(2*Q*Y+z-1)/z;
                        };
                        I left=credit(l),right=credit(h);
                        I bot=r*(h-l),top=r*(a-l)+m*j;
                        assert(top>=0 && top<=bot);
                        if(left>right)top=bot-top;
                        I least=min(left,right),diff=abs(left-right);
                        if(least>=0)chord=max(chord,least+(I)((Z)diff*top*(126-r+j)/(126*bot)));
                    }
                }
                assert(cnt>=1&&d<=37500);
                I gain=improve(ls,cnt);
                I h=bonus(d,t,r);
                I direct=(2*Q*Y+d-1)/d;
                I oldcost=min(cap-h,direct);
                I upgraded=min({cap-h-gain*10,direct,cap-chord});
                assert(3*Q<=upgraded&&upgraded<=oldcost&&oldcost<=cap);
                Z den=7*fact(r-1);
                for(int i=0;i<r;++i){
                    den*=r*t[i]+j;
                    den*=1+count(t,t+i,t[i]);
                }
                int vol=r==4?(j==2?4:1):((j==2||j==3)?11:1);
                Z num=Z(deficit)*N*vol*(r==4?256:3125)*1000000;
                plain+=num*(cap-oldcost)/den;
                both+=num*(cap-upgraded)/den;
            };
            rec(rec,1,N-j-first);
          }
        }
        cout<<r<<" "<<hits<<" "<<plain<<" "<<both<<endl;
    }
}

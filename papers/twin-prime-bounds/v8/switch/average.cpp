// Lower credits against the v4 uniform price for a rational step weight.
// Uses the unchanged regional table format and costs of v4/switch/average.cpp.
// Compile with GCC -O3 -std=c++17 -fopenmp. Assertions are required.
#ifdef NDEBUG
#error "Build with assertions enabled"
#endif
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
int fact(int n){return n==0?1:n*fact(n-1);}
I cap=0;
I parent[span];
alignas(64) I raw[2*END][span];
alignas(64) int rows[4*END+1][span];
int width, start_cut;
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
            const int h=start_cut+1;
            store(m+END,floor+(Z)diff*(h-2)/(2*h));
            store(m+2*END,floor+(Z)diff*(h-3)*(a>b?8:3)/(h*11));
            store(m+3*END,floor+(Z)diff*(h-3)*(a>b?3:8)/(h*11));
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
// Table of the terminal rebates for all attainable integer levels.
constexpr int low=36000, high=37500, slabs=50;
alignas(64) static int single[200][slabs];
alignas(64) static I rebate[slabs][high-low+1];
void prepare_terminal(){
    for(int i=0;i<slabs;++i){
        const int y=12000+10*i;
        for(int k=125;k<200;++k){
            int n=60*k;
            single[k][i]=min(Y-n-60-y-10,24000+3*(n+y)/5);
            assert(single[k][i]<=high);
        }
        for(int h=low;h<=high;++h){
            if(h<=3*y)continue;
            I upper=min(h,3*(y+10));
            I v=ordinate(h,y)+ordinate(h,y+10);
            rebate[i][h-low]=(Z)Y*v*(upper-3*y)/(2*y*upper);
        }
    }
}
I bonus(int d,const int k[],int r){
    alignas(64) int best[slabs];
    fill(best,best+slabs,d);
    for(int j=0;j<r && k[j]<200;++j){
        const int *p=single[k[j]];
        #pragma omp simd
        for(int i=0;i<slabs;++i)best[i]=max(best[i],p[i]);
    }
    I b=0;
    for(int i=0;i<slabs;++i)b+=rebate[i][best[i]-low];
    return b;
}

// Weight array indexed by the left end of a thousandth interval.
int DEN, W[N];
struct PairRun { int lo, hi, x, y; };  // lo and hi inclusive
vector<PairRun> runs[N];
void read_weight(const char* name){
    ifstream in(name);
    int a,w;
    in>>DEN>>a>>w;
    assert(in && DEN>=1 && DEN<=100000 && (a==120||a==125));
    start_cut=a;
    while(a<N){
        int b,v;
        in>>b>>v;
        assert(in && a<b && b<=N && 0<=w && w<=DEN);
        fill(W+a,W+b,w);
        a=b;
        w=v;
    }
    assert(w==0);
    in>>ws;
    assert(in.eof());
    for(int sum=2*start_cut;sum<N;++sum){
        auto &v=runs[sum];
        for(int k=start_cut;2*k<=sum;++k){
            int x=W[k], y=W[sum-k];
            if(v.empty()||v.back().x!=x||v.back().y!=y)
                v.push_back({k,k,x,y});
            else v.back().hi=k;
        }
    }
}
string decimal(Z n){
    assert(n>=0);
    string s;
    do {s.push_back(char('0'+n%10));n/=10;} while(n);
    reverse(s.begin(),s.end());
    return s;
}

int main(int argc,char**argv){
    if(argc!=4){
        cerr<<"usage: average TABLE SECTOR_FOLDER WEIGHTS\n";
        return 2;
    }
    read_weight(argv[3]);
    init(argv[1],argv[2]);
    prepare_terminal();
    for(int r:{4,5}){
        I hits=0;
        Z plain=0,both=0;
        #pragma omp parallel for schedule(dynamic) reduction(+:hits,plain,both)
        for(int first=start_cut;first<250;++first){
          for(int j=1;j<r;++j){
            int t[5]={first};
            auto price=[&](int deficit){
                ++hits;
                int d=36000,ls[36],cnt=0;
                int sums[32]={};
                I chord=0;
                for(int mask=1;mask<(1<<r)-1;++mask){
                    int a=sums[mask]=sums[mask&(mask-1)]+t[__builtin_ctz(mask)];
                    int m=__builtin_popcount(mask);
                    int l=a+max(0,j-r+m),h=a+min(j,m);
                    d=max(d,min(Y-60*h,24000+36*l));
                    if(h>END||l<MINSLOT)continue;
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
                        if(least>=0)chord=max(chord,least+(I)((Z)diff*top*(start_cut+1-r+j)/((start_cut+1)*bot)));
                    }
                }
                assert(d<=37500);
                I gain=cnt?improve(ls,cnt):0;
                I h=bonus(d,t,r);
                I direct=(2*Q*Y+d-1)/d;
                I oldcost=min(cap-h,direct);
                I upgraded=min({cap-h-gain*10,direct,cap-chord});
                assert(3*Q<=upgraded&&upgraded<=oldcost&&oldcost<=cap);
                Z den=Z(DEN)*fact(r-1);
                for(int i=0;i<r;++i){
                    den*=r*t[i]+j;
                    den*=1+count(t,t+i,t[i]);
                }
                int vol=r==4?(j==2?4:1):((j==2||j==3)?11:1);
                Z num=Z(deficit)*N*vol*(r==4?256:3125)*1000000;
                plain+=num*(cap-oldcost)/den;
                both+=num*(cap-upgraded)/den;
            };
            // Add a weight to a fixed prefix. The contribution is at
            // most DEN minus the largest previously selected weight.
            auto marginal=[&](int m,int x){
                int z=x;
                for(int i=0;i<m;++i)z-=max(0,W[t[i]]+x-DEN);
                return z;
            };
            auto rec=[&](auto self,int m,int left,int partial,int largest)->void {
                assert(m>=1 && m<=3 && m<=r-2 && 2*start_cut<=left && left<N);
                if(partial+(r-m)*(DEN-largest)<=0)return;
                int least=t[m-1];
                if(m<r-2){
                    for(int k=least;k*(r-m)<=left;++k){
                        t[m]=k;
                        self(self,m+1,left-k,partial+marginal(m,W[k]),max(largest,W[k]));
                    }
                    return;
                }
                // The last two weights and hence the full deficit
                // are constant throughout a run, before enforcing order.
                for(const PairRun &p:runs[left]){
                    if(p.hi<least)continue;
                    int deficit=partial+marginal(m,p.x)+marginal(m,p.y)-max(0,p.x+p.y-DEN);
                    if(deficit<=0)continue;
                    for(int k=max(least,p.lo);k<=p.hi;++k){
                        t[m]=k;
                        t[m+1]=left-k;
                        price(deficit);
                    }
                }
            };
            rec(rec,1,N-j-first,W[first]-DEN,W[first]);
          }
        }
        cout<<r<<" "<<hits<<" "<<decimal(plain)<<" "<<decimal(both)<<endl;
    }
}

// Replacement of third-order lower bounds on product sections.
#define main unused_main
#include "early.cpp"
#undef main
#include <fstream>
#include <string>
#include <array>
constexpr int MINSLOT=125,END=400;
constexpr int buckets=20*20*13;
constexpr int span=buckets*2;
int pack(int i,int j,int k){return 13*(i*20+j)+k;}
// Last index distinguishes active and inactive triples.
alignas(64) I slots[END][span];
alignas(64) I pairslots[END][span];
alignas(64) I basegain[span];
void build(int N){
    assert(N==1000||N==2000||N==3000||N==4000||N==5000);
    tables();
    const int q=N/1000;
    // All work in a given coarse t strip is owned by one thread.
    #pragma omp parallel for schedule(dynamic)
    for(int ti=2;ti<20;ti++){
        for(int i=ti*(N/100);i<(ti+1)*(N/100);i++){
          for(int j=N/50;j<i;j++){
            for(int k=N/50;k<j&&8*(i+j+3*k)<5*N;k++){
                Bound h=base(i,j,k,N);
                int H=h.h;
                if(H>=5*N)continue;
                bool active=h.corner>8*(i+j+3*k+5);
                if(!active&&H>8*(i+j+3*k))continue;
                int group=pack(ti,100*j/N,100*k/N)+(active?0:buckets);
                int ref=max(H,8*(i+j+3*k+5)); // units 1/(8N)
                if(ref>=5*N)continue;
                int sums[8]={0,i,j,i+j,k,i+k,j+k,i+j+k};
                int mx[8];
                for(int a=0;a<8;++a)mx[a]=sums[a]+__builtin_popcount(a);
                int best[END+1]={}; // units 1/(40N)
                for(int p=0;p<8;++p){
                    int P=sums[p],R=mx[p],rest=7-p;
                    // First and last possible slots with d(n+P) > ref
                    int x0=max(MINSLOT,(5*ref-16*N-24*P)/(24*q)+1);
                    int x1=min(END-1,(8*(N-q-R)-ref-1)/(8*q));
                    int T0=0;
                    if(p==5||p==6)T0=min(T(P,N),T(R,N));
                    if(x1<x0&&T0<=ref)continue;
                    for(int split=rest;;split=(split-1)&rest){
                        int a=mx[split],b=mx[rest-split];
                        int l=max(MINSLOT,a/q+1);
                        int lo=max(l,x0);
                        int hi=min(x1,min(N-2*(q+R)-b-1,2*N+3*P-5*(q+R+b)-1)/(2*q));
                        for(int m=lo;m<=hi;++m){
                            int level=min(40*(N-R-q-m*q),16*N+24*(P+m*q));
                            best[m]=max(best[m],level);
                        }
                        if(T0>ref){
                            int last=min(END-1,(T0-8*(q+R+b)-1)/(8*q));
                            for(int m=l;m<=last;++m)best[m]=max(best[m],5*T0);
                        }
                        if(!split)break;
                    }
                }
                I x=max(2*M,((H-8*(i+j+k))*M+8*k-1)/(8*k));
                if(x>=L)continue;
                I den=I(i+1)*(j+1)*(k+1)*(k+1);
                I prev=0;
                for(int m=MINSLOT;m<END;++m){
                    int d=best[m]-5*ref;
                    I gain=0;
                    if(d>0){
                        I y=min(L,x+d*M/(40*(k+1)));
                        I diff=max<I>(0,f[y]-f[x]-2*ERR);
                        gain=(W)(UNIT/Q)*N*diff/den;
                        slots[m][group]+=gain;
                    }
                    if(m>MINSLOT)pairslots[m-1][group]+=min(gain,prev);
                    prev=gain;
                }
            }
          }
        }
    }
}
void tally(int N){
    I peak=0;
    int who=0;
    W checksum=0;
    for(int m=MINSLOT;m<END;++m){
        I value=0;
        for(int g=0;g<span;++g){
            value+=slots[m][g];
            checksum+=(W)(g+1)*(m+1)*(slots[m][g]+3*pairslots[m][g]);
        }
        if(value>peak){peak=value;who=m;}
    }
    cout<<"grid "<<N<<" largest "<<peak<<" slot "<<who<<" check "<<(I)(checksum%1000000000000000003LL)<<endl;
}
int main(int argc,char**argv){
    assert(argc==3);
    int N=stoi(argv[1]);build(N);tally(N);
    ofstream out(argv[2],ios::binary);
    out.write((char*)slots,sizeof(slots));
    out.write((char*)pairslots,sizeof(pairslots));
    out.close();assert(out);
}

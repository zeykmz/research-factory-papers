#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using I=long long;
using W=__int128;
int N;
constexpr I Q=10000000000000LL,U=1000000000000000000LL;
inline int T(int x){return min(4*(N+x),8*N-12*x);}
inline int H3(int i,int j,int k){
    int h=max({T(i),T(i+j),T(i+j+k),min(5*N-3*k,8*N-16*j)});
    if(T(i+k)>8*(i+2*j+k))h=max(h,T(i+k));
    if(T(j+k)>8*(2*i+j+k))h=max(h,T(j+k));
    return h;
}
inline int wt(int i){return 7-(8*i>=N)-(200*i>=31*N)-(200*i>=36*N);}
struct Node {int a,m;};
template<int K> inline void append(Node* d,const Node* c,int s,int v){
    for(int i=0;i<(1<<K);i++){
        d[i]={c[i].a,max(c[i].m,s-c[i].a+2*v)};
        d[i+(1<<K)]={c[i].a+v,c[i].m};
    }
}
const int pad=256;
vector<vector<I>> L;
void precompute(){
    L.resize(N/8+1);
    for(int k=1;k<=N/8;k++){
        I d=8*k;
        L[k].resize(pad+2*d+1);
        for(int D=-pad;D<=2*d;D++){
            W b=D+2*d;
            L[k][pad+D]=D<0?-((-Q*D+d-1)/d):W(4)*Q*d*D*(3*b*b+W(D)*D)/(3*b*b*b*b);
        }
    }
}
inline I phi(int k,int D){
    assert(D>=-pad);
    return L[k][pad+min(D,16*k)];
}
inline int value(int v,const int* y){
    int a=0,b=0,m=0;
    for(int k=0;v;k++,v>>=1){
        if(v&1)a+=y[k];
        else{m=max(m,b+2*y[k]);b+=y[k];}
    }
    return min(T(a),8*N-8*m);
}
inline I avg(int mask,int threshold,int i,int j,int k,int l,int r){
    int y[]={i,j,k,l,r};
    I ans=0;
    for(int bits=0;bits<32;bits++){
        y[0]=i+(bits&1);
        y[1]=j+((bits>>1)&1);
        y[2]=k+((bits>>2)&1);
        y[3]=l+((bits>>3)&1);
        y[4]=r+(bits>>4);
        ans+=phi(y[4],value(mask,y)-threshold-8*(__builtin_popcount(bits)+2*(bits>>4)));
    }
    return ans;
}
I cells[160][160][100];
int main(int argc,char**argv){
    assert(argc==2||argc==3);
    int R=argc==3?atoi(argv[2]):200;
    assert(R==200||R==800);
    N=atoi(argv[1]);assert(N>=200&&N%R==0&&N<=3200);precompute();
    I ans=0,hit=0;
    int start=(N+999)/1000,B=N/R;
    #pragma omp parallel for schedule(dynamic) reduction(+:ans,hit)
    for(int group=0;group<R/5;group++)for(int i=max(start,B*group);i<B*(group+1);i++){
        Node a0[1]{},a1[2],a2[4],a3[8],a4[16];
        append<0>(a1,a0,0,i);
        for(int j=start;j<=i;j++){
            if(100*(i+4*j+5)>98*N)break;
            int g=wt(i)+wt(j)-7;
            append<1>(a2,a1,i,j);
            for(int k=start;k<=min(j,N/8-1);k++){
                if(H3(i+1,j+1,k+1)<=8*(i+j+3*k+5))break;
                int h3=H3(i,j,k);
                if(h3>=5*N)continue;
                append<2>(a3,a2,i+j,k);
                int s3=i+j+k;
                int b3=max(min(T(i+k),8*N-16*j),min(T(j+k),8*N-16*i));
                for(int l=max(start,(h3-8*s3+31)/32);l<=k;l++){
                    int s=s3+l;
                    if(8*(s+3*start)>=5*N)break;
                    int h4=h3,b4=b3;
                    for(int a=1;a<8;a++){
                        int x=a3[a].a+l,m=a3[a].m,t=T(x);
                        if(a!=4&&a!=7&&8*(x+m)<t)h4=max(h4,t);
                        b4=max(b4,min(t,8*N-8*m));
                    }
                    if(h4>=5*N)continue;
                    int first=max(start,(h4-8*s+23)/24);
                    int last=min(l,(5*N-8*s-1)/24);
                    if(first>last)continue;
                    append<3>(a4,a3,s3,l);
                    for(int r=first;r<=last;r++){
                        int threshold=8*(s+3*r);
                        int list[24],cnt=0;
                        bool ok=true;
                        for(int a=1;a<16;a++){
                            int x=a4[a].a+r,t=T(x);
                            if(t<=threshold)continue;
                            int m=a4[a].m;
                            if(t>8*(x+m)){ok=false;break;}
                            if(8*N-8*m>threshold)list[cnt++]=16+a;
                        }
                        if(!ok)continue;
                        if(b4>threshold){
                            if(b3>threshold){
                                if(min(T(i+k),8*N-16*j)>threshold)list[cnt++]=5;
                                if(min(T(j+k),8*N-16*i)>threshold)list[cnt++]=6;
                            }
                            for(int a=1;a<8;a++)if(min(T(a3[a].a+l),8*N-8*a3[a].m)>threshold)list[cnt++]=a+8;
                        }
                        if(!cnt)continue;
                        bool full=i>j&&j>k&&k>l&&l>r;
                        I best=0;
                        W den=W(7)*(i+1)*(j+1)*(k+1)*(l+1)*(r+1);
                        if(full){
                            for(int a=0;a<cnt;a++)best=max(best,avg(list[a],threshold,i,j,k,l,r));
                            den*=32*r;
                        }else{
                            int y[]={i+1,j+1,k+1,l+1,r+1};
                            int hi=0;
                            for(int a=0;a<cnt;a++)hi=max(hi,value(list[a],y));
                            if(hi>threshold+56)best=phi(r+1,hi-threshold-56);
                            int rep=1;
                            for(int a=1;a<5;a++){rep=y[a]==y[a-1]?rep+1:1;den*=rep;}
                            den*=r+1;
                        }
                        if(best<=0)continue;
                        I cost=W(U/Q)*N*g*best/den;
                        cells[group][j/B][k/B]+=cost;
                        ans+=cost;
                        hit++;
                    }
                }
            }
        }
    }
    I total=0;
    for(int i=0;i<R/5;i++)for(int j=0;j<=i;j++)for(int k=0;k<R/8;k++){
        I val=cells[i][j][k];total+=val;
        if(val)cout<<i<<" "<<j<<" "<<k<<" "<<val<<"\n";
    }
    assert(total==ans);
    cerr<<N<<" "<<hit<<" "<<ans<<endl;
}

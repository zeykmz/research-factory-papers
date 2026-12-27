// Independent implementation on coarse grids. Coordinates are lower indices.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using I=long long;
using Big=__int128;
int B=2,C=400,cut=3;
constexpr int N=200,M=200000,L=12*M;
constexpr I q=10000000000000LL,scale=1LL<<60;
int a[12],D;
vector<I> F(L+1),f(L+1);
int T(int x){return min(4*(C+x),8*C-12*x);}
int weight(int i){return 3-(i>=25)-(i>=31);}
struct Row{I value=0;Big mass=0;};
using Key=array<int,4>;
map<Key,Row> rows;
void parent_check(int i,int H){
    // Direct upper estimate for every selected sublist of the parent.
    a[1]=i;
    int peak=5*C-3*a[3]*B;
    for(int d=3;d<D;++d){
        for(int mask=1;mask<(1<<d);mask++){
            if(d==3&&(mask==2||mask==4))continue;
            if(d>=4&&mask<=(1<<(d-1)))continue;
            if(d==4&&(mask==12||mask==15))continue;
            int sum=0,width=0;
            for(int p=1;p<=d;p++)if(mask&(1<<(p-1))){
                sum+=a[p]*(p==1?1:B);width+=p==1?1:B;
            }
            if(d!=3||mask==5||mask==6){
                bool possible=true;
                int s=sum;
                for(int p=1;p<=d;p++)if(!(mask&(1<<(p-1)))){
                    int x=a[p]*(p==1?1:B);
                    if(T(sum)<=8*(s+2*x))possible=false;
                    s+=x;
                }
                if(!possible)continue;
            }
            // An omitted first position forces A + 2t1 < T(A) <= (1+A)/2.
            // Bound its eligible interval before taking a maximum of T.
            if(!(mask&1))width=min(width,C-4*i-sum);
            if(width<0)continue;
            int high=T(sum);
            for(int at=1;at<=width;at++)high=max(high,T(sum+at));
            peak=max(peak,high);
        }
    }
    assert(peak<=H);
}
I eval(int i,int S,int H){
    I value=0;
    int m=D-2;
    I fac[11]={1};
    for(int j=1;j<=m+1;j++)fac[j]=j*fac[j-1];
    auto weight=[&](int l)->I{
        I coeff=0;
        for(int n=0;n<=l;n++){
            I term=fac[m+1]/fac[n]/fac[m+1-n];
            for(int j=0;j<m;j++)term*=l+1-n;
            coeff+=(n%2?-term:term);
        }
        int h=m*(m-l);
        int t=S*(m+1);
        I num=2*t*t+2*m*h*t+(m*m+m)*h*h;
        return Big(100000)*coeff*num/fac[m]/t/t/2;
    };
    Big combined=0;
    for(int l=0;l<m;l++){
        value=0;
        for(int r=cut*B;r<min(C/50,B*a[D-1]);r++){
            int V=min(T(i+r),T(i+r+2));
            if(V<=H)continue;

            int lo=i+B*(S-m+l),hi=lo+1+B;
            int parent=H;
            if(D%2){
                if(V<=8*(hi+B*(a[D-1]+1)+r+1))continue;
                parent=max(parent,8*(hi+3*(r+1)));
            }
            if(V<=parent)continue;
            int u=int((I(M)*(H-8*lo)-1)/(8*r)+1)-M;
            if(D%2)u=max(u,2*M);
            if(u>=L)continue;
            assert(u>=M);
            int w=min<I>(L,u+(I(V)-parent)*M/(8*r+8));
            I delta=D%2==0?F[u]-F[w]:f[w]-f[u];
            if(delta<=4000)continue;
            // Check all complementary square inequalities against the actual child lower bound.
            int b=i+1+r+1;
            for(int p=2;p<D-D%2;p++){
                int t=B*(a[p]+1);assert(V>8*(b+2*t));b+=t;
            }
            if(D%2)assert(V>8*(hi+B*(a[D-1]+1)+r+1));
            value+=Big(delta-4000)*100000/r/(r+1);
        }
        combined+=Big(value)*(2*C)/7/(2*i+1)*weight(l);
    }
    if(combined>0)parent_check(i,H);
    return combined/100000;
}
void visit(int p,int sum){
    if(p<D){
        int top=p==2?35:min(24,a[p-1]);
        for(int t=cut+1;t<=top;t++){
            if(sum+t+1>85)break;
            a[p]=t;visit(p+1,sum+t+1);
        }
        return;
    }
    int v=a[D-1]+1;
    if(sum+(2-D%2)*v>85||D*v>85)return;
    int slack=min(v-1,N/50);
    Big denominator=1;
    for(int t=2;t<D;t++){
        int count=1;
        for(int j=2;j<t;j++)if(a[j]==a[t])count++;
        denominator*=count*(a[t]+1);
    }
    for(int i=C/5;i<C/4;i++){
        if(i+B*(v-1)<=C/4)continue;
        int h=max(T(i+1),5*C-3*B*(a[3]+1));
        int s=i+1;
        bool valid=true;
        for(int t=2;t<D;t++){
            int y=B*(a[t]+1);
            if(t<D-D%2&&8*(s+2*y+(t%2?y:B*slack))>=h)valid=false;
            s+=y;
        }
        if(!valid)continue;
        int H=max({T(i+1),5*C-3*B*a[3],T(i+B*(v-1))});
        Key key{i,a[3],v,sum};
        auto [r,first]=rows.emplace(key,Row{});
        if(first)r->second.value=eval(i,sum,H);
        r->second.mass+=scale*weight(a[2])/denominator;
    }
}
int main(int argc,char** argv){
    if(argc==3){B=atoi(argv[1]);cut=atoi(argv[2]);C=N*B;}
    assert(B>=2&&B<=6&&cut>=1&&cut<=3);
    Big x=4*Big(M)*q,y=0;
    for(int i=M;i<=L;i++){
        if(i>2*M)y+=F[i-1-M]+F[i-M];
        if(i>3*M)x+=f[i-1-M]+f[i-M];
        F[i]=x/(2*i);f[i]=y/(2*i);
    }
    for(D=4;D<=7;D++){
        rows.clear();visit(2,0);
        I total=0;
        for(auto [key,row]:rows)total+=row.mass*row.value/scale;
        cout<<D<<" "<<N<<" "<<B<<" "<<cut<<" "<<total<<endl;
    }
}

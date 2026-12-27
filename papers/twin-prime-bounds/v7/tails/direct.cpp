// Independent implementation on coarse grids. Coordinates are lower indices.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <vector>
#include <fstream>
using namespace std;
using I=long long;
using Big=__int128;
int B=2,C=400,cut=3;
constexpr int N=200,M=200000,L=12*M;
constexpr I q=10000000000000LL,scale=1LL<<60;
int a[12],D;
vector<I> F(L+1),f(L+1);
int T(int x){return min(4*(C+x),8*C-12*x);}
I den,base;
map<int,I> weights;
I w(int k,int n){
    return prev(weights.upper_bound(k*1000/n))->second;
}
struct Row{I value=0;Big plain=0, extra=0;};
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
    Big value=0;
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
        if(D<8){
            int h=m*(m-l), t=S*(m+1);
            return Big(100000)*coeff*(2*t*t+2*m*h*t+(m*m+m)*h*h)/fac[m]/t/t/2;
        }
        // Integrate the sum on the reflected slice by truncated simplices.
        auto moment = [&](int b) {
            I v=0;
            for(int j=0;j<b;j++){
                I z=(m*b+j)*fac[m]/fac[j]/fac[m-j];
                for(int t=0;t<m;t++)z*=b-j;
                v+=(j%2?-z:z);
            }
            return v;
        };
        I mass=moment(m-l)-moment(m-1-l);
        assert(mass==m*(m-l)*coeff);
        I res=1000*mass/(m+1)/coeff;
        I w=1000000000;
        for(int j=1;j<=m;j++)w+=w*res/(1000*S-res);
        return Big(w)*coeff/fac[m]/10000;
    };
    I subtotal[8]={};
    for(int r=cut*B;r<B*a[D-1] && (D>=8 || r<C/50);r++){
        int V=min(T(i+r),T(i+r+2));
        if(V<=H)continue;

        for(int l=0;l<m;l++){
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
            I delta=!(D%2)?F[u]-F[w]:f[w]-f[u];
            if(delta<=4000)continue;
            // Check all complementary square inequalities against the actual child lower bound.
            int b=i+1+r+1;
            for(int p=2;p<D-D%2;p++){
                int t=B*(a[p]+1);assert(V>8*(b+2*t));b+=t;
            }
            if(D%2)assert(V>8*(hi+B*(a[D-1]+1)+r+1));
            subtotal[l]+=Big(delta-4000)*100000/(r+1)/r;
        }

    }
    if(D<=7){
        for(int l=0;l<m;l++)value+=Big(subtotal[l])*(2*C)/7/(2*i+1)*weight(l);
        if(value>0)parent_check(i,H);
        return value/100000;
    }
    for(int l=0;l<m;l++)value+=Big(subtotal[l])*weight(l);
    if(value>0)parent_check(i,H);
    return value*(2*C)/7/(2*i+1)/100000;
}
void visit(int p,int sum){
    if(p<D){
        int top=p==2?35:min(24,a[p-1]);
        for(int t=cut+1;t<=top;t++){
            if(sum+t+1>85 || (D>=8 && sum+t+1+(D-p)*(cut+2)>=85))break;
            a[p]=t;visit(p+1,sum+t+1);
        }
        return;
    }
    int v=a[D-1]+1;
    if(D<=7 && (sum+(2-D%2)*v>85||D*v>85))return;
    int slack=D>=8?v-D%2:min(v-1,N/50);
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
        I excess=w(a[2],N)-(den-base);
        if(excess>=0){
            Big z=Big(7)*scale;
            r->second.plain+=z/denominator;
            r->second.extra+=z*excess/(denominator*den);
        }
    }
}
int main(int argc,char** argv){
    assert(argc==3);
    ifstream in(argv[1]);
    in>>den;
    weights[0]=den;
    int k;I z;
    while(in>>k>>z) weights[k]=z;
    base=den;
    for(int t=200;t<250;t++)base=min(base,w(t,1000));
    Big x=4*Big(M)*q,y=0;
    for(int i=M;i<=L;i++){
        if(i>2*M)y+=F[i-1-M]+F[i-M];
        if(i>3*M)x+=f[i-1-M]+f[i-M];
        F[i]=x/(2*i);f[i]=y/(2*i);
    }
    ifstream cases(argv[2]);
    while(cases>>D>>B>>cut){
        C=N*B;
        assert(D>=4&&D<=9&&B>=2&&B<=6&&cut>=1&&cut<=5);
        rows.clear();visit(2,0);
        Big total=0;
        for(auto [key,row]:rows){
            I first=w(key[0],C)-base;
            Big mass=row.extra+first*row.plain/den;
            total+=mass*row.value/scale;
        }
        assert(total>=0 && total<1000000000000000000LL);
        cout<<D<<" "<<N<<" "<<B<<" "<<cut<<" "<<I(total)<<endl;
    }
}

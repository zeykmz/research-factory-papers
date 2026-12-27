// Exact density-ratio check with GMP and positive Eulerian section volumes.
// g++ -O3 -std=c++17 ratio.cpp -lgmpxx -lgmp -o ratio
// ./ratio WEIGHTS COEFFICIENTS
#ifdef NDEBUG
#error Assertions are required.
#endif
#include <algorithm>
#include <cassert>
#include <fstream>
#include <gmpxx.h>
#include <iostream>
#include <string>
#include <vector>
using namespace std;
namespace check {
constexpr int D=100000;
mpz_class alpha[20][20][20];
bool seen[20][20][20];
vector<int> low,high,weight;
vector<mpz_class> reciprocal;
mpz_class denominator=1,lastDen=1,adjusted[1001],total[9];
int label[8],fact[9]={1};
long count_pos[9][9], profiles[9][9], euler[9][9];
long memo[9][9][9][1001]; // cached value plus one
long volume(int r,int n5,int n718,int s){
    if(s<1)return 0;
    if(!n5&&!n718)return s<r?euler[r-1][s-1]:0;
    long &saved=memo[r][n5][n718][s];
    if(saved)return saved-1;
    long a=volume(r,n5,n718,s-1);
    if(n5)a+=volume(r,n5-1,n718,s)-volume(r,n5-1,n718,s-5);
    else a+=volume(r,n5,n718-1,s)-volume(r,n5,n718-1,s-718);
    assert(a>=0&&a<1000000000000000L);
    saved=a+1;
    return a;
}
void read(const char *wfile,const char *coeff){
    ifstream w(wfile),c(coeff);
    int d,a,y;
    w>>d;
    assert(w&&d==D&&c);
    while(w>>a>>y){
        assert(y>=0&&y<=D);
        if(a==1000){assert(y==0);break;}
        if(!low.empty())assert(low.back()<a);
        low.push_back(a);weight.push_back(y);
    }
    assert(a==1000&&low.front()==120&&low[4]==140);
    vector<int> heights(20);
    for(int i=0;i<20;i++){
        assert(low[i/5]==120+5*(i/5));
        heights[i]=weight[i/5];
    }
    low.erase(low.begin(),low.begin()+4);
    weight.erase(weight.begin(),weight.begin()+4);
    for(int k=19;k>=0;k--){low.insert(low.begin(),120+k);weight.insert(weight.begin(),heights[k]);}
    high.assign(low.begin()+1,low.end()); high.push_back(1000);
    for(size_t k=0;k<low.size();k++){
        int len=high[k]-low[k];
        assert(len==1||len==5||len==718);
        denominator=lcm(denominator,mpz_class(low[k]));
    }
    for(size_t k=0;k<low.size();k++){
        int x=low[k];
        reciprocal.push_back(denominator/x);
    }
    // A separate LCD for the single adjusted coordinate.
    for(int x=120;x<=1000;x++)lastDen=lcm(lastDen,mpz_class(x));
    for(int x=120;x<=1000;x++)adjusted[x]=lastDen/x;
    int i,j,k;
    mpz_class z;
    while(c>>i>>j>>k>>z){
        assert(20>i&&i>=j&&j>=k&&k>=0&&z>=0&&!seen[i][j][k]);
        seen[i][j][k]=true;
        alpha[i][j][k]=z;
    }
    assert(c.eof());
    euler[0][0]=1;
    for(int n=1;n<=8;n++){
        fact[n]=fact[n-1]*n;
        for(int j=0;j<n;j++)euler[n][j]=(j+1)*euler[n-1][j]+(j?(n-j)*euler[n-1][j-1]:0);
    }
}
void visit(int size,int at,int m,int gap,int maxgap,int R,const mpz_class& P){
    if(at==size){
        assert(m>=3&&gap>0&&maxgap<0);
        profiles[size][m]++;
        if(P<=max(0,R))return;
        count_pos[size][m]++;
        int div=1,run=0,w5=0,wide=0;
        mpz_class term=P-max(0,R);
        for(int i=0;i<size;i++){
            int a=label[i];
            run=i&&a==label[i-1]?run+1:1;
            div*=run;
            // The ratio Lmax/(Lmax+gap) cancels the last original reciprocal.
            if(i==size-1){
                assert(low[a]+gap<=1000);
                term*=adjusted[low[a]+gap];
            }else term*=reciprocal[a];
            w5+=high[a]==low[a]+5;
            wide+=high[a]==low[a]+718;
        }
        long v=volume(size,w5,wide,gap);
        assert(v>0&&fact[size]%div==0);
        total[size]+=term*v*(fact[size]/div);
        return;
    }
    int first=at?label[at-1]:0;
    if(at+1==size)first=max(first,int(upper_bound(high.begin(),high.end(),maxgap)-high.begin()));
    int end=at<3?20:int(low.size());
    for(int v=first;v<end&&low[v]*(size-at)<gap;v++){
        label[at]=v;
        int q=R-weight[v];
        for(int p=0;p<at;p++)q+=max(0,weight[v]+weight[label[p]]-D);
        if(v<20){
            mpz_class z=P;
            for(int i=0;i<at;i++)for(int j=0;j<i;j++)z+=alpha[v][label[i]][label[j]];
            visit(size,at+1,m+1,gap-low[v],maxgap-high[v],q,z);
        }else visit(size,at+1,m,gap-low[v],maxgap-high[v],q,P);
    }
}
void run(){
    mpq_class sum;
    mpz_class power=1;
    for(int size=1;size<=8;size++){
        power*=denominator;
        if(size<3)continue;
        visit(size,0,0,1000,1000,D,mpz_class(0));
        for(int m=3;m<=size;m++){
            if(profiles[size][m])cerr<<"slices "<<size<<" "<<m<<" "<<profiles[size][m]<<" "<<count_pos[size][m]<<"\n";
            if(count_pos[size][m])cout<<"positive slices "<<size<<" "<<m<<" "<<count_pos[size][m]<<"\n";
        }
        if(total[size]==0)continue;
        mpz_class denom=power/denominator;
        denom*=lastDen;
        mpq_class mass(1000*total[size],denom*D*fact[size]*fact[size-1]);
        mass.canonicalize();
        cout<<"mass "<<size<<" "<<mass<<"\n";
        sum+=mass;
    }
    sum*=mpq_class(mpz_class("10000000000000000000"),mpz_class(3));
    cout<<"charge "<<(sum.get_num()+sum.get_den()-1)/sum.get_den()<<"\n";
}
}
int main(int argc,char**argv){
    if(argc!=3)return 2;
    assert(sizeof(long)>=8);
    check::read(argv[1],argv[2]);check::run();
}

// Direct sorted unit-section enumeration and exact GMP monomial sums.
#ifdef NDEBUG
#error "Enable assertions"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <vector>
#include <gmpxx.h>
using namespace std;
using I=unsigned long;
static_assert(sizeof(I)>=8);
constexpr int LIMIT=19,n=1000;
constexpr I Q=1UL<<48;
constexpr int labels[LIMIT]={0,1,2,11,3,21,111,4,31,22,211,1111,5,41,32,311,221,2111,11111};
int factorial(int r){return r<=1?1:r*factorial(r-1);}
struct Part{
    int degree=0,length=0,top=0;
    int rest[6]={-1,-1,-1,-1,-1,-1};
    void setup(int index){
        int v=labels[index];
        for(int a=v;a;a/=10){
            degree+=a%10;
            length++;
            top=a%10;
        }
        for(int b=1;b<=v;b*=10){
            int d=v/b%10, residual=v/(b*10)*b+v%b;
            auto it=find(labels,labels+index,residual);
            assert(it<labels+index);
            rest[d]=it-labels;
        }
    }
} part[LIMIT];
using Sums=array<mpz_class,LIMIT>;
Sums prefix[6][2],amount[6][2];
long long counts[6],sections[9];
int D,rankr,bounds,coarse[8],fine[8];
I base[n],scale[n][2];
vector<int> cuts,wt;

// Adjoin k. A distinct positive exponent d can occur at the new position
// once. Equal exponents are indistinguishable in a monomial symmetric sum.
void append(int r,int k,int j=0,I multiplier=0){
    for(int l=0;l<bounds;l++){
        const Part& t=part[l];
        if(t.length>r)continue;
        int first=j?(t.degree&1):0,last=j?first:1;
        for(int side=first;side<=last;side++){
            auto &a=prefix[r-1][side];
            auto &b=prefix[r][side][l];
            if(!l)mpz_mul_ui(b.get_mpz_t(),a[0].get_mpz_t(),base[k]);
            else{
                I h=scale[k][side];
                b=a[t.rest[t.top]];
                for(int d=t.top-1;d>=0;d--){
                    mpz_mul_ui(b.get_mpz_t(),b.get_mpz_t(),h);
                    int m=d==0?l:t.rest[d];
                    if(m>=0&&part[m].length<r)b+=a[m];
                }
                mpz_mul_ui(b.get_mpz_t(),b.get_mpz_t(),base[k]);
            }
            if(j)mpz_addmul_ui(amount[j][side][l].get_mpz_t(),b.get_mpz_t(),multiplier);
        }
    }
}
void expand(int pos,int left,int run,int mult,int deficit){
    int r=rankr, index=coarse[pos],lo=cuts[index],hi=cuts[index+1]-1;
    if(pos)lo=max(lo,fine[pos-1]);
    if(pos==r-1)lo=max(lo,left-r+1);
    hi=min(hi,(left-1)/(r-pos));
    for(int k=lo;k<=hi;k++){
        int next=pos&&k==fine[pos-1]?run+1:1;
        int denom=mult*next;
        fine[pos]=k;
        if(pos==r-1){
            int j=left-k;
            assert(0<j&&j<r&&factorial(r)%denom==0);
            ++counts[j];
            append(r,k,j,I(deficit)*(factorial(r)/denom));
        }else{
            append(pos+1,k);
            expand(pos+1,left-k,next,denom,deficit);
        }
    }
}
void visit(int pos,int low,int high,int partial,int biggest){
    int left=rankr-pos;
    if(partial+left*(D-biggest)<=0)return;
    if(!left){
        if(low>=n||high<=n)return;
        assert(partial>0&&rankr>=4&&rankr<=5);
        sections[rankr]++;
        expand(0,n,0,1,partial);
        return;
    }
    for(int i=pos?coarse[pos-1]:0;i<(int)wt.size()&&low+left*cuts[i]<n;i++){
        int delta=wt[i];
        for(int k=0;k<pos;k++)delta-=max(0,wt[coarse[k]]+wt[i]-D);
        coarse[pos]=i;
        visit(pos+1,low+cuts[i],high+cuts[i+1],partial+delta,max(biggest,wt[i]));
    }
}
int main(int argc,char*argv[]){
    if(argc!=3)return 2;
    ifstream w(argv[1]);w>>D;
    int k,x;
    while(w>>k>>x){
        assert(0<=x&&x<=D&&k<=1000&&(cuts.empty()||cuts.back()<k));
        cuts.push_back(k);wt.push_back(x);
    }
    assert(cuts.front()==120&&cuts.back()==1000&&wt.back()==0&&D==100000);
    wt.pop_back();
    int upper=stoi(argv[2]);
    assert(upper==0||upper==1);
    for(int i=0;i<LIMIT;i++)part[i].setup(i);
    bounds=upper?12:19;
    for(int i=120;i<n;i++){
        base[i]=scale[i][0]=(Q+(upper?i-1:0))/i;
        scale[i][1]=(Q+(upper?0:i-1))/i;
    }
    prefix[0][0][0]=prefix[0][1][0]=1;
    for(rankr=3;rankr<=8;rankr++){
        for(int j=1;j<6;j++){
            for(auto& v:amount[j])v={};
            counts[j]=0;
        }
        visit(0,0,0,-D,0);
        cout<<"rank "<<rankr<<" "<<sections[rankr]<<endl;
        if(!sections[rankr])continue;
        for(int j=1;j<rankr;j++){
            cout<<"slice "<<rankr<<" "<<j<<" "<<counts[j]<<endl;
            for(int u=0;u<bounds;u++){
                if(part[u].length<=rankr)cout<<labels[u]<<" "<<amount[j][part[u].degree&1][u]<<"\n";
            }
        }
    }
}

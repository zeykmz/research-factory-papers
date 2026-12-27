// Replace direct active third terms only on the existing selected cubes.
#include "previous.hpp"
#include "delay.hpp"
#include "exact.hpp"
#include "orthogonal.hpp"
#include <fstream>
constexpr int N=16000,B=N/800;
struct Cube {
    int x,y,z;
    I prior;
    I applied=0,refined=0,adaptive=0,checks=0;
    I known=0,fresh=0;
};

I amount(int i,int j,int k,int n,int start,int level){
    if(level<=start)return 0;
    int g=weight(i,n)+weight(j,n)-7;
    I a=((start-8*(i+j+k))*M+8*k-1)/(8*k);
    I d=I(level-start)*M/(8*(k+1));
    assert(g>0&&a>=2*M);
    if(a>=L||!d)return 0;
    I diff=max(I(0),f[min(L,a+d)]-f[a]-2*ERR);
    assert(diff<=Q);
    return W(UNIT/Q)*n*g*diff/(W(7)*(i+1)*(j+1)*k*(k+1)*(1+(i==j)));
}
int affine(int i,int j,int k,int n,int floorLevel){
    int v=max(min(low(i+k,2,n),8*n-16*(j+1)),min(low(j+k,2,n),8*n-16*(i+1)));
    int bridge=min({low(j+k,2,n),8*(n-i-j-2),5*n-3*(i+1-j)});
    return flexible(i,j,k,n,max({floorLevel,v,bridge}));
}
pair<I,int> previous(int i,int j,int k){
    if(i+4*j+5>98*N/100)return {};
    int cutoff=8*(i+j+3*k+5);
    if(cutoff>=5*N||full(i+1,j+1,k+1,N)<=cutoff)return {};
    int P=base(i,j,k,N).h;
    int lower=affine(i,j,k,N,P);
    I a=amount(i,j,k,N,P,lower);
    if(!a)return {};
    int b=best(i,j,k,N,lower);
    I revised=amount(i,j,k,N,P,b);
    if(revised>a)return {revised,b};
    return {a,lower};
}
void process(Cube &c){
    for(int i=B*c.x;i<B*(c.x+1);++i)
    for(int j=B*c.y;j<B*(c.y+1)&&j<=i;++j)
    for(int k=B*c.z;k<B*(c.z+1)&&k<j;++k){
        auto [paid,level]=previous(i,j,k);
        c.applied+=paid;
        if(full(i,j,k,N)<=8*(i+j+3*k)){
            if(paid)abort();
            continue;
        }
        int h=full(i+1,j+1,k+1,N)<=8*(i+j+3*k+5)?4:2;
        int n=h*N;
        I plain=0,improved=0;
        for(int x=i*h;x<(i+1)*h;++x)
        for(int y=j*h;y<(j+1)*h&&y<=x;++y){
            if(x+4*y+5>98*n/100)continue;
            for(int z=k*h;z<(k+1)*h&&z<y;++z){
                int cutoff=8*(x+y+3*z+5);
                if(cutoff>=5*n||full(x+1,y+1,z+1,n)<=cutoff)continue;
                int P=base(x,y,z,n).h;
                int b=affine(x,y,z,n,max(P,h*level));
                I credit=amount(x,y,z,n,P,b);
                plain+=credit;
                if(c.z>=68){
                    int candidate=first_best(x,y,z,n,b);
                    if(candidate>b){
                        I extra=amount(x,y,z,n,P,candidate);
                        if(extra>credit){
                            if(!alternative::full_cover(x,y,z,n,candidate))abort();
                            credit=extra;++c.checks;
                        }
                    }
                }
                improved+=credit;
            }
        }
        I coarse=max(plain,paid);
        c.refined+=coarse-paid;
        c.adaptive+=max(coarse,improved)-coarse;
        if(paid)c.known+=max(coarse,improved)-paid;
        else c.fresh+=improved;
    }
}
int main(){
    ifstream ref("prior.txt");
    vector<Cube> data;
    int i,j,k;I x;
    while(ref>>i>>j>>k>>x){
        if(i<128||i>=160||j<80||j>i||k<28||k>j||k>=88||x<=0)return 2;
        if(!data.empty()){
            auto p=data.back();
            if((p.x*160+p.y)*100+p.z >= (i*160+j)*100+k)return 3;
        }
        data.push_back({i,j,k,x});
    }
    if(!ref.eof()||data.size()!=3490)return 4;
    tables();
    #pragma omp parallel for schedule(dynamic) num_threads(2)
    for(int h=0;h<int(data.size());++h)process(data[h]);
    I old=0,gain=0,extra=0,checks=0,changed=0,tail=0,known=0,fresh=0;
    for(auto c:data){
        if(c.applied!=c.prior||c.refined+c.adaptive!=c.known+c.fresh)return 5;
        old+=c.applied;gain+=c.refined;extra+=c.adaptive;
        known+=c.known;fresh+=c.fresh;
        checks+=c.checks;changed+=c.refined+c.adaptive>0;tail+=c.adaptive>0;
        cout<<c.x<<" "<<c.y<<" "<<c.z<<" "<<c.refined<<" "<<c.adaptive<<" "
            <<c.known<<" "<<c.fresh<<" "<<c.checks<<"\n";
    }
    if(old!=601799878617553LL||extra<=0)return 6;
    cerr<<"cubes "<<data.size()<<" changed "<<changed<<" additional from first exponent "<<tail<<"\n"
        <<"refined "<<gain<<" first exponent "<<extra<<" independent interval checks "<<checks<<"\n"
        <<"previously credited parents "<<known<<" newly credited parents "<<fresh<<"\n"
        <<"previous "<<old<<" gain "<<gain+extra<<" revised "<<old+gain+extra<<"\n";
}

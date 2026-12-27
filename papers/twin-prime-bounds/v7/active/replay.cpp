// Direct third credits only, with the original seven-unit weight.
#include "previous.hpp"
#include "delay.hpp"
#include <fstream>
#include "interval_check.hpp"

constexpr int N=16000, B=N/800;
struct Cube{
    int x,y,z;
    I reference;
    I before=0, after=0, positive=0, improved=0;
};

void process(Cube &c){
    for(int i=B*c.x;i<B*(c.x+1);++i)
    for(int j=B*c.y;j<B*(c.y+1)&&j<=i;++j){
        if(i+4*j+5>98*N/100)continue;
        int g=weight(i,N)+weight(j,N)-7;
        for(int k=B*c.z;k<B*(c.z+1)&&k<j;++k){
            int cutoff=8*(i+j+3*k+5);
            if(cutoff>=5*N)break;
            if(full(i+1,j+1,k+1,N)<=cutoff)continue;
            int parent=base(i,j,k,N).h;
            int lower=max(min(low(i+k,2,N),8*N-16*(j+1)),min(low(j+k,2,N),8*N-16*(i+1)));
            int bridge=min({low(j+k,2,N),8*(N-i-j-2),5*N-3*(i+1-j)});
            lower=flexible(i,j,k,N,max({parent,lower,bridge}));
            if(lower<=parent)continue;
            I a=((parent-8*(i+j+k))*M+8*k-1)/(8*k);
            assert(a>=2*M);
            if(a>=L)continue;
            auto credit=[&](int b)->I{
                I d=I(b-parent)*M/(8*(k+1));
                I diff=max(I(0),f[min(L,a+d)]-f[a]-2*ERR);
                assert(diff<=Q);
                return W(UNIT/Q)*N*g*diff/(W(7)*(i+1)*(j+1)*k*(k+1)*(1+(i==j)));
            };
            I old=credit(lower);
            if(!old)continue; // leave all uncredited cells unchanged
            c.before+=old;
            ++c.positive;
            int b=best(i,j,k,N,lower);
            I revised=b>lower?max(old,credit(b)):old;
            if(revised>old&&!sorted_cover(i,j,k,N,b))abort();
            c.after+=revised;
            c.improved+=revised>old;
        }
    }
}

int main(){
    ifstream reference("reference.txt");
    vector<Cube> all;
    int i,j,k;
    I x;
    while(reference>>i>>j>>k>>x){
        if(i<128||i>=160||j<80||j>i||k<28||k>j||k>=88||x<=0)return 2;
        if(!all.empty()){
            auto p=all.back();
            if( (p.x*160+p.y)*100+p.z >= (i*160+j)*100+k )return 3;
        }
        all.push_back({i,j,k,x});
    }
    if(!reference.eof()||all.size()!=3490)return 4;
    tables();
    #pragma omp parallel for schedule(dynamic) num_threads(3)
    for(int h=0;h<int(all.size());++h)process(all[h]);
    I old=0,now=0,better=0,positive=0,improved=0;
    for(auto &c:all){
        if(c.before!=c.reference||c.after<c.before){
            cerr<<"Mismatch "<<c.x<<" "<<c.y<<" "<<c.z<<" "<<c.before<<" "<<c.reference<<" "<<c.after<<endl;
            return 5;
        }
        old+=c.before;now+=c.after;better+=c.after>c.before;
        positive+=c.positive;improved+=c.improved;
        cout<<c.x<<" "<<c.y<<" "<<c.z<<" "<<c.after<<"\n";
    }
    if(old!=601757562726363LL||old>=now)return 6;
    cerr<<"selected "<<all.size()<<" improved "<<better<<"\n"
        <<"positive cells "<<positive<<" improved "<<improved<<"\n"
        <<"previous "<<old<<" revised "<<now<<" gain "<<now-old<<"\n";
}

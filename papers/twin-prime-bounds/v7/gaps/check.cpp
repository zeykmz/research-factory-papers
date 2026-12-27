// Independently merge every original assignment over all real scales.
// Check the whole merged union, the yes/no criterion and monotonicity.
#include "gaps.hpp"
#include <cassert>
#include <iostream>
#include <cstdlib>
using namespace std;
using namespace reflected;

intervals canonical(intervals a,int S){
    sort(a.begin(),a.end());
    intervals out;
    for(auto [x,y]:a){
        x=max(0,x);y=min(S,y);
        if(y<x)continue;
        if(out.empty()||x>out.back().second)out.emplace_back(x,y);
        else out.back().second=max(out.back().second,y);
    }
    return out;
}
intervals direct(int t,int u,int v,int J,level k,int P){
    intervals a;
    for(int mask=0;mask<27;++mask){
        int c[3]={},m=mask;
        for(int q:{t,u,v}){c[m%3]+=q;m/=3;}
        int x=c[0],y=c[1],z=c[2];
        int hi=min(k.S-z,J-y-z);
        if(x>hi||y>k.U)continue;
        for(int p=0;p<=P;++p){
            int l=p*v,r=(p+1)*k.w;
            if(l>r)break;
            if(l<=k.U-y&&k.U-y<=r){
                a.emplace_back(x,hi);break;
            }
            a.emplace_back(x+l,min(x+r,hi));
            a.emplace_back(max(x,k.S-z-r),min(hi,k.S-z-l));
        }
    }
    return canonical(a,k.S);
}
int main(int argc,char**argv){
    int N=argc==2?atoi(argv[1]):120;
    if(N<40||N>1000)return 2;
    {
        // t=.175, u=.131, v=.043, J=.6105 in units 1/60000.
        int t=10500,u=7860,v=2580,J=36630,Q=60000;
        auto small=direct(t,u,v,J,level(Q,J,0),3);
        auto large=direct(t,u,v,J,level(Q,J,3),4);
        for(auto [l,r]:small)if(l<=2565&&2565<=r)return 3;
        if(large.empty()||large.front().first||large.front().second<Q/3)return 4;
        cout<<"active example verified"<<"\n";
    }
    int Q=24*N;
    auto T=[Q](int z){return min((Q+z)/2,Q-3*z/2);};
    long long hits[2][5]={},trials=0,matched=0;
    for(int t=24;t*4<Q;t+=24)
    for(int u=24;u<t&&t+4*u<Q;u+=24)
    for(int v=24;v<u&&v*8<Q;v+=24){
        int H=max({T(t),T(t+u),T(t+u+v),min((5*Q-3*v)/8,Q-2*u),
                   min(T(t+v),Q-2*u),min(T(u+v),Q-2*t),t+u+3*v});
        for(int eps:{0,1}){
            bool lost[5]={};
            for(int J=H+3;J<=5*Q/8;J+=3){
                level k(Q,J,eps);
                bool prev=false;
                for(int r=0;r<5;++r){
                    int P=r==4?Q/(2*v):r;
                    auto full=direct(t,u,v,J,k,P);
                    bool pass=!full.empty()&&full.front().first==0&&full.front().second>=Q/3;
                    auto f=forward({t,u,v,t,u,v},k,P);
                    if(pass!=covers(f,k.S,Q)||(pass&&lost[r])||(!pass&&prev)){
                        cerr<<"decision "<<t<<" "<<u<<" "<<v<<" "<<J<<" "<<eps<<" "<<P<<endl;return 1;
                    }
                    prev=pass;
                    if(!pass)lost[r]=true;
                    if(!f.empty()){
                        auto both=f;
                        for(auto [x,y]:f)both.emplace_back(k.S-y,k.S-x);
                        if(full!=canonical(both,k.S)){
                            cerr<<"union "<<t<<" "<<u<<" "<<v<<" "<<J<<" "<<eps<<" "<<P<<endl;return 1;
                        }
                        ++matched;
                    }
                    ++trials;hits[eps][r]+=pass;
                }
            }
        }
    }
    cout<<"N "<<N<<" decisions "<<trials<<" full unions "<<matched<<"\n";
    cout<<"epsilon-units P=0 P=1 P=2 P=3 unrestricted\n";
    for(int e=0;e<2;++e){
        cout<<e;
        for(auto x:hits[e])cout<<" "<<x;
        cout<<"\n";
    }
}

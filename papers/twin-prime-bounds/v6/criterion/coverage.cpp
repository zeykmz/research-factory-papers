// All exponents are integer multiples of 1/(24N). J runs in steps of 1/(8N).
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
using namespace std;
using I=int64_t;
int Q;
int T(int s){return min((Q+s)/2,Q-3*s/2);}
int F(int gap){return (5*Q-3*gap)/8;}
int G(int x){return (7*Q+3*x)/13;}
using Tup=array<int,3>;
struct Assignment {
  array<Tup,27> loads;
  Assignment(int t,int u,int v) {
    for(int id=0;id<27;id++){
      Tup xyz={}; int j=id;
      for(int h:{t,u,v}) { xyz[j%3]+=h;j/=3; }
      loads[id]=xyz;
    }
  }
  bool operator()(int J,bool extra) const{
    const int L=2*J-Q,U=2*(Q-J)/3, R=J-U, S=Q-J;
    if(L>U)return false;
    array<pair<int,int>,54> events;
    int n=0;
    for(auto xyz:loads){
      auto [x,y,z]=xyz;
      if(y>U)continue;
      int high=min(S-z,J-y-z);
      if(high<x)continue;
      if(y>=L){events[n++]={x,high};continue;}
      int start=max(x,R-z);
      if(start<=high)events[n++]={start,high};
      if(extra)events[n++]={x,min(high,x+U-L)};
    }
    sort(events.begin(),events.begin()+n);
    int end=0;
    for(int i=0;i<n;i++){
      if(events[i].first>end)return false;
      end=max(end,events[i].second);
      if(3*end>=Q)return true;
    }
    return false;
  }
};
int both(int t,int u,int v){
    return min(T(u+v),max(F(t-u),min(Q-t-u,G(2*u))));
}
int freeonly(int t,int u,int v){
    int x[9]={0,v,u,min(u+v,t),max(u+v,t),t+v,t+u,t+u+v,Q};
    int best=5*Q/8;
    for(int i=0;i<8;i++)
    for(int j=i;j<8;j++)best=min(best, max({F(x[i+1]-x[i]), F(x[j+1]-x[j]), G(x[i]+x[j]), Q-x[i+1]-x[j+1]}));
    return best;
}
int weight(int x){return 7-(x>=Q/8)-(200*x>=31*Q)-(50*x>=9*Q)-(5*x>=Q);}
struct Stat{
  I triples=0,tested=0,old=0,added=0,oldtr=0,addedtr=0,noB=0,withB=0,best=0;
  void print(){
    cout<<triples<<" "<<tested<<" "<<old<<" "<<added<<" "<<oldtr<<" "<<addedtr<<" "<<noB<<" "<<withB<<" "<<best<<endl;
  }
};
int main(int argc,char** argv){
    int n=argc>1?atoi(argv[1]):240; if(n<24||n>10000)return 2;Q=24*n;
    Stat s[4];
    for(int t=24;t*4<Q;t+=24)
    for(int u=24;u<t&&t+4*u<Q;u+=24)
    for(int v=24;v<u&&v*8<Q;v+=24){
       if(weight(t)+weight(u)<=7)continue;
       int H=max({T(t), T(t+u), T(t+u+v),min(F(v),Q-2*u)});
       if(T(t+v)>t+v+2*u)H=max(H,T(t+v));
       if(T(u+v)>u+v+2*t)H=max(H,T(u+v));
       int threshold=t+u+3*v;
       int old=max({H,threshold,min(T(t+v),Q-2*u),min(T(u+v),Q-2*t)});
       int prev=min({T(u+v),Q-t-u,F(t-u)});
       int js=5*Q/8;
       if(old>=js)continue;
       int f1=freeonly(t,u,v),f2=both(t,u,v);
       int level=min(Q-2*u,max(f1,f2));
       bool active=H>threshold;
       bool region=active?(100*t>16*Q&&5*t<Q&&10*u>=Q&&200*v>=7*Q&&100*v<11*Q):
         (200*t>=37*Q&&50*t<11*Q&&20*u>=3*Q&&20*v>=Q&&10*v<Q);
       region=region&&50*(t+4*u)<49*Q;
       auto& row=s[2*active+region];
       row.triples++;
       Assignment check(t,u,v);
       bool ot=false,at=false;
       for(int J=old+3;J<=js;J+=3){
         bool a=check(J,false),b=check(J,true);
         if(a!=(J<=prev)||b!=(J<=level)){
           cout<<"mismatch "<<t<<" "<<u<<" "<<v<<" "<<J<<" "<<H<<" "<<old<<" "<<prev<<" "<<f1<<" "<<f2<<" "<<level<<" "<<a<<" "<<b<<endl;
           return 1;
         }
         row.tested++; row.old+=a; ot|=a;
         if(b&&!a){
           row.added++;at=true;
           if(T(u+v)>=J)row.withB++;else row.noB++;
           row.best=max(row.best,I(J-max(old,prev))/3);
         }
       }
       row.oldtr+=ot;row.addedtr+=at;
    }
    cout<<"N "<<n<<endl;
    cout<<"region triples levels old additional old-triples new-triples no-B with-B max-increment"<<endl;
    for(int i=0;i<4;i++){
      cout<<(i<2?"inactive":"active")<<(i%2?"-in":"-out")<<" ";s[i].print();
    }
}

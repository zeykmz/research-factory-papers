// Check the two slot tables by Cartesian enumeration of all 27 assignments
// on a coarser grid. Reuse only the table values and the v2 third-level test.
#define main audit_silent
#include "late.cpp"
#undef main
#include <fstream>
constexpr int bins=20*20*13;
constexpr int span=2*bins;
I raw[800][span],check[800][span];
int main(int argc,char**argv){
  assert(argc==2);
  ifstream data(argv[1],ios::binary);
  data.read((char*)raw,sizeof(raw));
  assert(data&&data.peek()==EOF);
  tables();
  constexpr int N=1000;
  long long visits=0;
  for(int t=20;t<200;t++)for(int u=20;u<t;u++)for(int v=20;v<u;v++){
     int s=t+u+v;
     int edge=t+u+3*v;
     if(edge+5>=625)continue;
     auto h=base(t,u,v,N);
     bool on=h.corner>8*(edge+5);
     if(h.h>=5000||(!on&&h.h>8*edge))continue;
     int g=((t/10*20+u/10)*13+v/10)+(on?0:bins);
     I start=max(2*M,((h.h-8*s)*M+8*v-1)/(8*v));
     if(start>=L)continue;
     ++visits;
     int r=max(40*(edge+5),5*h.h);
     int p[27]={},a[27]={},b[27]={},phi[27]={};
     for(int j=0;j<27;j++){
         int trit=j;
         for(int q:{t,u,v}){
             if(trit%3==0)a[j]+=q+1;
             if(trit%3==1)b[j]+=q+1;
             if(trit%3==2){p[j]+=q;phi[j]+=q+1;}
             trit/=3;
         }
     }
     I previous=0;
     // Adjacent pairs cover all combinations of validity and both boundaries.
     for(int slot:{125,126,156,157,175,176,198,199,220,221,249,250,262,263,276,277,320,321,364,365,374,375,390,391,398,399}){
         int level=r;
         for(int j=0;j<27;++j){
             if(slot<=a[j])continue;
             int hi=phi[j]+slot+1;
             int third=min(40*(1000-hi),16000+24*(slot+p[j]));
             if(third>40*(hi+b[j]))level=max(level,third);
             // Selected sets {t,v} or {u,v} have low ternary digit 2 or not.
             if(j/9==2&&((j%3==2)!=(j/3%3==2))){
                 int middle=min(20000+20*p[j],40000-60*phi[j]);
                 if(middle>40*(hi+b[j]))level=max(level,middle);
             }
         }
         I finish=min(L,start+M*(level-r)/(40*(v+1)));
         I diff=max<I>(0,f[finish]-f[start]-2*ERR);
         I gain=(__int128)100000000*diff/((t+1)*(u+1)*(v+1LL)*(v+1));
         check[slot][g]+=gain;
         check[slot+399][g]+=min(previous,gain);
         previous=gain;
     }
  }
  for(int k:{125,156,175,198,220,249,262,276,320,364,374,390,398})
    for(int j:{k,k+1,k+400})
      for(int g=0;g<span;g++)if(check[j][g]!=raw[j][g]){
        cerr<<j<<" "<<g<<" "<<check[j][g]<<" "<<raw[j][g]<<endl;
        return 1;
      }
  cout<<"Checked 26 single columns and 13 paired columns, "<<visits<<" tested boxes."<<endl;
}

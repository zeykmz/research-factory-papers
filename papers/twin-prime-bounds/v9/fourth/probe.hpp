#include <array>
struct Probe {
  int n,i,j,k,l,h;
  int count;
  struct Prefix { int x,y,z; } p[81];
  int s,dd;
  Probe(int N,int I,int J,int K,int L,int H):n(N),i(I),j(J),k(K),l(L),h(H){
    int a[4]={i+1,j+1,k+1,h};
    int val[16]={};
    for(int x=1;x<16;x++)val[x]=val[x&(x-1)]+216*a[__builtin_ctz(x)];
    s=216*(i+j+k+l);
    dd=216*h;
    count=0;
    for(int x=0;x<16;x++)if(val[x]<=43*n){
      for(int y=15-x;;y=(y-1)&(15-x)){
         int z=15-x-y;
         if(val[y]<=60*n&&val[x]+val[z]<=86*n)
           p[count++]={val[x],val[y],val[z]};
         if(!y)break;
      }
    }
  }
  bool legal(int lev)const{
     int U=144*n-2*lev-1,S=216*n-3*lev-1,w=360*n-8*lev-2;
     if(w<=0)return false;
     int D=lev*3-s,d=min(dd,D/3);
     bool two=d>w;
     if(two&&D>5*w)return false;
     int stop=(S+1)/2,next=0;
     for(;;){
       int right=next;
       for(int k=0;k<count;k++){
          auto [x,y,z]=p[k];
          if(y>U||x>next||S-z<=right)continue;
          if(!two)right=S-z;
          else {
             int placed=min(2,(next-x)/d+(U-y)/d);
             right=max(right,S-z-(2-placed)*d);
          }
          if(right>=stop)return true;
       }
       if(right<=next)return false;
       next=right;
     }
  }
  int best(int old)const {
    if(old>=45*n-1)return old;
    int a=old+1,b=45*n;
    if(!legal(a))return old;
    while(a+1<b){
      int m=(a+b)/2;
      if(legal(m))a=m;else b=m;
    }
    return a;
  }
};

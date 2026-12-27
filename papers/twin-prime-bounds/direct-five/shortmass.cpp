// Chord on a whole section. Each listed contribution includes 10/3.
#ifdef NDEBUG
#error assertions required
#endif
#include <algorithm>
#include <cassert>
#include <cstdio>
using namespace std;
using I=long long; using Z=__int128_t;
constexpr int D=100000;
int w[1000],edge[1000],k[8],r,j;
I hits;
Z total;
void visit(int depth,int left,int least,int delta,int upper,Z product){
  int last=r-depth;
  if(!last){
    if(delta<=0)return;
    if(r>=6){assert(upper<=1000);return;}
    assert(left==0);
    int m=min(j,r-j),v=m==1?1:r==4?4:11;
    int f=r==4?6:24;
    int a=(1000-j)*(120+j),b=a-120*r*j;
    Z num=Z(1000000000000000000LL)*10000*delta*v*b;
    Z den=Z(3)*D*product*f*a;
    total+=(num+den-1)/den;
    ++hits;
    return;
  }
  if(last==1&&r<6)least=left;
  for(int x=least;x*last<=left;x=(r>=6?edge[x]:x+1)){
    assert(x>=120&&x<1000);
    int d=delta+w[x],mult=1;
    for(int l=0;l<depth;l++){
      d-=max(0,w[x]+w[k[l]]-D);
      mult+=x==k[l];
    }
    k[depth]=x;
    visit(depth+1,left-x,x,d,upper+edge[x],product*x*mult);
  }
}
int main(){
  int d,x,y,a,b;
  assert(scanf("%d%d%d",&d,&a,&b)==3&&d==D&&a==120);
  while(scanf("%d%d",&x,&y)==2){
    assert(a<x&&x<=1000&&0<=y&&y<=b&&b<=D);
    for(int i=a;i<x;i++){w[i]=b;edge[i]=x;}
    a=x;b=y;
  }
  assert(a==1000&&b==0&&w[281]>0&&w[282]==0);
  for(r=6;r<=8;r++)visit(0,999,120,-D,0,1);
  for(r=4;r<=5;r++)for(j=1;j<r;j++){
    hits=0;total=0;visit(0,1000-j,120,-D,0,1);
    assert(total>0&&total<1000000000000000000LL);
    printf("%d %d %lld %lld\n",r,j,hits,(I)total);
  }
}

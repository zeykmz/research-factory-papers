#include <bits/stdc++.h>
using namespace std;
using I=long long;
#include "levels.hpp"
I dir(W n,W d,bool up){return (n+(up?d-1:0))/d;}
int active, with_split, made;
I ep(int s,I h,I c,bool up){
  W num=W(h)*120000+c*s, den=W(60000)*s;
  assert(num>=3*den && num*1<=625*den);
  if(num==3*den)return dir(2*W(Q)*60000,h,up);
  I cmp=num*M/den, q;
  if(cmp>=L)q=up?F[L]+11:f[L]-11;
  else{
    W r=num*M%den;
    q=(W(F[cmp+1])*r+W(F[cmp])*(den-r))/den+(up?12:-200);
  }
  return dir(num*q,W(h)*s,up);
}
I observed(int z,int k,int w,int d){
  I lo=z*120,hi=lo+120;
  vector<pair<I,I>> segs;
  for(I s=lo;s<hi;s++){
    I i=2*s+1;
    auto val=[&](pair<I,I> l){return l.first*240000+l.second*i;};
    pair<I,I> l={30000,30000};
    if(!w&&d)l={d,0};
    if(w){
      pair<I,I> u={24000+36*k,36000},v={60000-60*(k+w),-60000};
      auto winner=val(u)<val(v)?u:v;if(val(winner)>val(l))l=winner;
    }
    if(segs.empty()||l!=segs.back())segs.push_back(l);
    auto [a,c]=l;
    assert(a>=27000);
    for(I t=s;t<=s+1;t++){
        I exact=30000*120000LL+30000*t;
        if(d)exact=d*120000LL;
        if(w)exact=max(exact,min((24000+36*k)*120000LL+36000*t,(60000-60*(k+w))*120000LL-60000*t));
        assert(a*120000+c*t==exact);
    }
  }
  I cost=ep(lo,37500,0,true)-ep(hi,37500,0,false);
  I start=lo;
  for(int j=0;j<segs.size();j++){
     auto [a,c]=segs[j];I end=hi;
     if(j+1<segs.size()){
       auto [b,q]=segs[j+1];
       end=120000*(a-b)/(q-c);
       assert(end>start && end<hi);
     }
     cost-=ep(start,a,c,false)-ep(end,a,c,true);start=end;
  }
  active++;with_split+=segs.size()>1;
  return (cost+9)/10;
}
int main(){
  tables();
  for(int z=1;z<200;z++){
    auto run=[&](int k,int w,int d){
      I a=observed(z,k,w,d),b=costAffine(z,k,w,d);
      // Original implementation may split at inactive crossings.
      assert(a<=b);made+=a<b;
    };
    for(int k=120;k<400;k++)for(int w=1;w<=2;w++)run(k,w,0);
    run(0,0,0);for(int d=36001;d<=37500;d++)run(0,0,d);
  }
  assert(active==410139 && with_split==666 && made==0);
  cout<<active<<" "<<with_split<<" "<<made<<endl;
}

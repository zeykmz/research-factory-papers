// A+B*t in units of 1/60000, t in units of 1/120000 for endpoints.
// Integral of f(J(t)/t-1) / t^2 is the difference of G at the two ends.
struct Line{
  I A,B;
  static constexpr I S=120000;
  I y(I i)const{return A*S+B*i;}
  I G(I i,bool upper)const{
    I n=y(i),d=60000*i;
    assert(n>=d && A>0);
    if(n<=3*d) return (2*Q*60000+(upper?A-1:0))/A;
    I m=n*M/d,r=n*M%d;
    I fval;
    if(m>=L) fval=upper?F[L]+11:f[L]-11;
    else{
      I y0=(W(F[m])*(d-r)+W(F[m+1])*r)/d;
      fval=upper?y0+12:y0-200;
    }
    return (W(fval)*n+(upper?A*i-1:0))/(A*i);
  }
};
I costAffine(int z,int slot,int w,int D){
   I a=z*120,b=a+120;
   Line H{37500,0},T{30000,30000};
   I cost=H.G(a,true)-H.G(b,false);
   if(!w){
     Line J=D?Line{D,0}:T;
     cost-=J.G(a,false)-J.G(b,true);
   }else{
     Line up{24000+36*slot,36000},down{60000-60*(slot+w),-60000};
     I cut[5]={a,b},n=2;
     auto add=[&](Line p,Line q){
       I num=(p.A-q.A)*Line::S,den=q.B-p.B;
       assert(num%den==0);
       I ix=num/den;
       if(ix>a&&ix<b)cut[n++]=ix;
     };
     add(up,T);add(down,T);add(up,down);
     sort(cut,cut+n);
     for(int l=0;l+1<n;l++){
       I x=cut[l], y=cut[l+1];
       if(x==y)continue;
       auto mid=[&](Line p){return p.y(x)+p.y(y);};
       Line J=mid(up)<mid(down)?up:down;
       if(mid(J)<mid(T))J=T;
       for(int q:{int(x),int(y)})assert(J.y(q)==max(T.y(q),min(up.y(q),down.y(q))));
       cost-=J.G(x,false)-J.G(y,true);
     }
   }
   assert(cost>=0);
   return (cost+9)/10;
}

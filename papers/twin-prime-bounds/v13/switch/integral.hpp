// Alternative evaluation by integer heights at t=s/120000.
// T(t)=(1+t)/2; U(t)=.4+.0006*l+.6*t; V(t)=1-.001*b-t.
// On this grid: U=T at 120000-720*l, V=T at 40000-80*b,
// U=V at 45000-75*b-45*l. Integrate each gap separately.
I evalit(int h,int s,int y,int sign){
    // Here y / 1200000=J(t), h/60000=J(0), y/(10*s) is the ordinate.
    assert(h>0&&s>0&&y>=10*s);
    if(y<=30*s)return sign==1?up(2*unit*60000,h):2*unit*60000/h;
    I p=I(y)*mesh,q=10*s,i=p/q,t=p-i*q;
    I val;
    if(i>=limit)val=sign==1?upper[limit]+11:lower[limit]-11;
    else{
        I u=upper[i]-up(Z(upper[i]-upper[i+1])*t,q);
        val=sign==1?u+12:u-200;
    }
    return sign==1?up(Z(val)*y*6000,Z(h)*s):Z(val)*y*6000/(Z(h)*s);
}
I improved(int z,int k,int w,int D){
    int a=120*z,b=120*(z+1);
    // y values in units 1/1200000
    I largest=evalit(37500,a,750000,1)-evalit(37500,b,750000,-1);
    int left=a;
    while(left<b){
        int right=b;
        if(w){
          for(int meet:{120000-720*k,40000-80*(k+w),45000-75*(k+w)-45*k})
             if(left<meet&&meet<right)right=meet;
        }
        int start=600000+5*left,end=600000+5*right,h=30000;
        if(D){
           h=D;
           start=end=D*20;
        }
        if(w){
           int rise=480000+720*k,fall=1200000-1200*(k+w);
           start=max(start,min(rise+6*left,fall-10*left));
           end=max(end,min(rise+6*right,fall-10*right));
           I x=I(start)*right-I(end)*left;
           assert(x%(20*(right-left))==0);
           h=x/(20*(right-left));
        }
        largest-=evalit(h,left,start,-1)-evalit(h,right,end,1);
        left=right;
    }
    assert(largest>=0);
    return up(largest,10);
}

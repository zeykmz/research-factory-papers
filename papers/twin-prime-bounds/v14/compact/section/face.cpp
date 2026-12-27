// Envelope integration of the third correction. Single CPU, C++17.
#ifdef NDEBUG
#error Assertions required
#endif
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <algorithm>
#include <cassert>
using namespace std;
using I=int64_t;
using Z=__int128_t;
constexpr I M=200000,L=12*M,Q=1000000000000LL;
constexpr I W=15120;
I F[L+1],f[L+1];
int wt[1000];
I n;
I pieces=0,cells=0,active=0;
void init(){
    Z A=4*Z(Q)*M,B=0;
    for(int j=M;j<=L;j++){
        if(j>2*M)B+=F[j-M-1]+F[j-M];
        if(j>3*M)A+=f[j-M-1]+f[j-M];
        f[j]=B/(2*j); F[j]=A/(2*j);
    }
    int d,i=0,a,b,h=100000;
    cin>>d;
    while(cin>>a>>b){
        assert(i<a&&a<=1000&&0<=b&&b<=h);
        while(i<a)wt[i++]=h;
        h=b;
    }
    assert(i==1000&&d==100000&&h==0&&wt[120]==90836);
}
inline I quo(Z p,Z q,bool high){
    assert(q>0&&p>=0);
    Z result=(p+(high?q-1:0))/q;
    assert(result<=INT64_MAX);
    return I(result);
}
// Coordinates x = n W v scale, 8 n scale (K-t-u) = a+b x/W.
struct Line{
    I a,b,scale=1;
    I eval(I x)const{return a*W+b*x;}
    I value(I x,bool high)const{
        assert(x>0 && a>0 && b<=4);
        I h=eval(x);
        if(h<=24*x)return quo(16*Z(n)*Q*scale,a,high);
        I d=8*x, scaled=h*M, u=scaled/d;
        I q;
        if(u>=L)q=high?F[L]+25:f[L]-25;
        else{
            I r=scaled%d;
            q=(Z(F[u])*(d-r)+Z(F[u+1])*r)/d;
            q+=high?26:-50;
        }
        assert(q>0);
        return quo(Z(q)*h*n*scale,Z(x)*a,high);
    }
    I integrate(I lo,I hi,bool high)const{
        if(lo>=hi || eval(lo)<=24*lo)return 0;
        I v=value(lo,high)-value(hi,!high);
        if(high)assert(v>=0);
        return max<I>(0,v);
    }
};
struct Piece{
    I lo,hi;
    Line l;int tag;
};
struct Envelope{
    Piece p[10];int cnt=0;
    I start,stop,s,t0,u0;int tag;
    // Evaluate the same candidate in all four corners, each at its own cusp.
    I corner(I l,I r,int id){
        I a[4],b[4],meet[4];int left=0,right=0;
        if(id==2)right=-3;
        if(id>=3)left=4,right=-12;
        for(int k=0;k<4;k++){
            I i=t0+(k&1)*2,j=u0+(k>>1)*2,m=8*(i+j);
            I w=(id==0||id==4)?i:id==5?j:i+j;
            if(id<=1){
                a[k]=b[k]=min(4*(n+w),8*n-12*w)-m;
                meet[k]=r;
            }else if(id==2){
                a[k]=8*n-16*j-m;b[k]=5*n-m;
                meet[k]=(16*j-3*n)*(W/3);
            }else{
                a[k]=4*(n+w)-m;b[k]=8*n-12*w-m;
                meet[k]=(n/4-w)*W;
            }
        }
        r=min({r,a[3]*(W/(24-left)),b[3]*(W/(24-right))});
        if(l>=r)return 0;
        I out=0;
        for(int k=0;k<4;k++){
            I x=max(l,min(meet[k],r));
            out+=Line{a[k],left}.integrate(l,x,false);
            out+=Line{b[k],right}.integrate(x,r,false);
        }
        return out;
    }
    void add(I a,I b,I L,I R){
        a-=s;
        if(a<=0)return;
        I x=max(start,L),y=min({stop,R,a*(W/(24-b))});
        if(x>=y)return;
        assert(cnt<9);
        p[cnt++]={x,y,{a,b},tag};
    }
    void cap(I v,I to){
        I mid=(n/4-v)*W;
        add(4*(n+v),4,start,min(mid,to));
        add(8*n-12*v,-12,mid,to);
    }
    inline void form(I i,I j){
        s=8*(i+j);
        auto T=[](I z){return min(4*(n+z),8*n-12*z);};
        tag=T(i)>=T(i+j)?0:1;
        add(max(T(i),T(i+j)),0,start,stop);
        tag=2;
        I cross=(16*j-3*n)*(W/3);
        add(8*n-16*j,0,start,cross);
        add(5*n,-3,cross,stop);
        tag=3;
        cap(i+j,stop);
        tag=4;
        I y=i,z=j;
        if(t0>=0){++i;++j;} // eligibility at upper corner
        cap(y,min((n-i-4*j)*W,(2*n-5*i-4*j)*(W/5)));
        tag=5;
        cap(z,min((n-j-4*i)*W,(2*n-5*j-4*i)*(W/5)));
    }
    I lower(){
        I x=start,out=0;
        while(x<stop){
            int best=-1;
            I maxval=0;
            for(int k=0;k<cnt;k++)if(p[k].lo<=x&&x<p[k].hi){
                auto z=p[k].l;
                I v=z.eval(x);
                if(best<0 || v>maxval || (v==maxval && z.b>p[best].l.b)){
                    maxval=v;best=k;
                }
            }
            if(best<0){
                for(int k=0;k<cnt;k++)assert(p[k].hi<=x);
                break;
            }
            Line l=p[best].l;
            I y=p[best].hi;
            for(int k=0;k<cnt;k++)if(k!=best){
                auto &v=p[k];
                I a=max(v.lo,x), b=min(v.hi,y);
                if(a>=b)continue;
                if(v.l.eval(a)>l.eval(a)){y=a;continue;}
                if(v.l.b>l.b && v.l.eval(b)>l.eval(b)){
                    I meet=(l.a-v.l.a)*(W/(v.l.b-l.b));
                    assert(a<=meet&&meet<b);
                    y=meet;
                }
            }
            assert(x<y&&l.eval(y)>=24*y);
            ++pieces;
            out+=t0<0?l.integrate(x,y,false):corner(x,y,p[best].tag);
            x=y;
        }
        return out;
    }
};

// Ordered piece u0 <= v <= u <= u1, with i>j.
I strip(I i,I j){
    I t=i+1,u=j+1,v=j+1,R=n/2;
    auto T=[&](I s){return min(4*(R+s),8*R-12*s);};
    I best=max({T(t),T(t+u),T(t+u+v),min(5*R-3*v,8*R-16*u)});
    if(T(t+v)>8*(t+v+2*u))best=max(best,T(t+v));
    if(T(u+v)>8*(u+v+2*t))best=max(best,T(u+v));
    auto eval=[](I h,I d,bool hi)->I{
        if(h<=2*d)return 0;
        I z=(h*M+(hi?d-1:0))/d;
        if(z>L)return hi?F[L]+25:f[L]-25;
        return hi?f[z]+25:max<I>(0,f[z]-25);
    };
    I ref=eval(5*R-8*(i+2*j),8*j,true);
    I sub=eval(best-8*(t+u+v),8*v,false);
    assert(ref>=sub);
    return quo(Z(ref-sub)*R,2*j*j,true);
}

// Reclaim part of the loss at the two moving eligibility thresholds.
// All coordinates for this correction use denominator 5R.
I face(I a,I b){
    I d=(n/2)*5, i=5*a, j=5*b;
    auto T=[=](I s){return min(4*(d+s),8*d-12*s);};
    auto E=[=](I m,I r){return min(d-m-4*r,(2*d-5*m-4*r)/5);};
    auto fbound=[](I num,I v,bool high)->I{
        if(num<=16*v)return 0;
        I index=(num*M+(high?8*v-1:0))/(8*v);
        if(index>L)return high?F[L]+25:f[L]-25;
        return high?f[index]+25:max<I>(0,f[index]-25);
    };
    I out=0;
    for(int rev:{0,1}){
        I p=rev?j:i,r=rev?i:j;
        I l=max(d/1000,E(p+5,r+5)),u=min({3*d/25,j,E(p,r)});
        if(l>=u)continue;
        I v=T(p+5+u)-8*(i+j+10+u);
        if(v<=16*u)continue;
        I q=max({T(i),T(i+j),T(i+j+l),min(5*d-3*l,8*d-16*j)});
        if(E(r+5,p+5)>l)q=max(q,T(r+l));
        I high=q-8*(i+j+l);
        if(v*l<=high*u)continue;
        I diff=fbound(v,u,false)-fbound(high,l,true);
        if(diff<=0)continue;
        I z=0;
        for(I x:{p,p+5})for(I y:{r,r+5})z+=min(u,E(x,y))-l;
        if(z>0)out=max(out,quo(Z(diff)*d*z,4*l*u,false));
    }
    return out;
}
int main(int argc,char**argv){
    assert(argc==2);
    I R=atoi(argv[1]);n=2*R;
    assert(R%1000==0&&R>=1000&&n<=120000);
    init();
    I sum=0,totals[50][50]={};
    for(I i=R/1000;i<R/4;i++){
        for(I j=R/1000;j<=i;j++){
            I g=wt[1000*i/R]+wt[1000*j/R]-100000;
            if(g<=0)break;
            assert(i+1+4*(j+1)<=R);
            ++cells;
            Envelope q;
            q.start=(n/1000)*W;
            I a=5*n-16*(i+j);
            I gap,c;
            if(i==j){
                q.stop=min(3*n/25,2*(j+1))*W;
                q.t0=-1;q.u0=-1;
                q.form(2*i+2,2*j+2);
                gap=Line{a,0}.integrate(q.start,q.stop,true)-q.lower();
                c=quo(Z(gap)*10*g,2*i*j,true);
            }else{
                q.stop=min(3*n/25,2*j)*W;
                q.t0=2*i;q.u0=2*j;
                q.form(2*i+1,2*j+1);
                I cut=clamp((a-32)*(W/24),q.start,q.stop);
                constexpr I S=1024;
                I d=(2*i+1)*(2*j+1);
                // Ceiling of the residual using the harmonic means.
                I h=(a-16)*S+(8*S*(2*i+2*j+2)+d-1)/d;
                I ref=Line{h,0,S}.integrate(q.start*S,cut*S,true)
                    +Line{a,0}.integrate(cut,q.stop,true);
                gap=ref-q.lower()/4-face(i,j);
                assert(gap>=0);
                c=quo(Z(gap)*10*g*d,4*Z(i)*(i+1)*j*(j+1),true);
                if(j<3*R/25){
                    I extra=quo(Z(strip(i,j))*10*g,i*j,true);
                    assert(c<=INT64_MAX-extra);
                    c+=extra;
                }
            }
            assert(gap>=0);
            active+=(c>0);
            assert(c>=0&&c<=INT64_MAX-sum);
            totals[200*i/R][200*j/R]+=c;
            sum+=c;
        }
    }
    for(int i=0;i<50;i++)for(int j=0;j<=i;j++)if(totals[i][j])cout<<i<<" "<<j<<" "<<totals[i][j]<<"\n";
    cout<<R<<" "<<cells<<" "<<active<<" "<<pieces<<" "<<sum<<endl;
    return 0;
}

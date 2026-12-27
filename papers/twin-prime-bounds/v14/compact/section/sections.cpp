// Independent upper enclosure of C. Arrange every kink and every crossing,
// then compress adjacent intervals with the same affine witness.
#ifdef NDEBUG
#error Enable assertions
#endif
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <array>
#include <vector>
using namespace std;
using L=int64_t;
using Z=__int128;
constexpr L Q=1000000000000LL,M=200000,U=12*M,H=30240;
L R,N,X0,X1;
L high[U+1],low[U+1];
int height[1000];
void prepare(){
    L d;cin>>d;
    assert(d==100000);
    fill_n(height,1000,d);
    int first=0,k,c;
    while(cin>>k>>c){
        assert(k>first&&k<=1000&&0<=c&&c<=height[k-1]);
        first=k;fill(height+k,height+1000,c);
    }
    assert(first==1000&&height[119]==d&&height[120]==90836&&height[282]==0);
    Z A=4*Z(Q)*M,B=2*Q;
    for(L i=M;i<=U;i++){
        L x=i>3*M?low[i-M]:0,y=i>2*M?high[i-M]:0;
        high[i]=(A+x)/(2*i);
        low[i]=i>2*M?(B+y)/(2*i):0;
        A+=2*x; B+=2*y;
    }
    assert(high[M]==2*Q&&low[2*M]==0&&high[U]>=low[U]);
}
L divup(Z v,Z b){
    assert(v>=0&&b>0);
    Z z=(v+b-1)/b;
    assert(z<Z(1)<<63);
    return L(z);
}
L notch(L x,L den){
    L r=den-4*x;
    return 5*den-(r<0?-3*r:r);
}
L boundary(L x,L y,L den){
    return min(5*(den-x)-20*y,2*den-5*x-4*y);
}
struct Arm {
    L a,b;
    L value(L v)const{return a*H+b*v;}
    L end()const{return a*(H/(24-b));}
    L primitive(L v,int side,L scale)const{
        assert(v>0&&a>0);
        L num=value(v),den=8*v;
        Z A=Z(16)*Q*N*scale,B=a;
        if(num>3*den){
            L i=num*M/den;
            L q;
            if(i>=U)q=side?high[U]+25:low[U]-25;
            else {
                L gap=high[i]-high[i+1],rem=num*M-i*den;
                // Subtract the ceiling of the signed difference.
                Z z=Z(gap)*rem;
                q=high[i]-L((z+(z>0?den-1:0))/den)+(side?26:-50);
            }
            A=Z(q)*num*N*scale;
            B=Z(v)*a;
        }
        return side?divup(A,B):L(A/B);
    }
    L area(L l,L r,int side=0,L scale=1)const{
        if(l>=r||l>=end())return 0;
        L p=primitive(l,side,scale)-primitive(r,1-side,scale);
        assert(!side||p>=0);
        return max<L>(0,p);
    }
};
struct Curve{
    Arm first,second;
    L pivot;
    L clip()const{return min(first.end(),second.end());}
    L area(L a,L b)const{
        if(a>=b)return 0;
        return first.area(a,min(pivot,b))+second.area(max(pivot,a),b);
    }
};
Curve line(int id,L t,L u){
    L s=8*(t+u);
    L x=(id==0||id==4)?t:id==5?u:t+u;
    if(id==2)return {{8*N-16*u-s,0},{5*N-s,-3},(16*u-3*N)*(H/3)};
    if(id<2){
        Arm basic{notch(x,N)-s,0};
        return {basic,basic,0};
    }
    return {{4*(N+x)-s,4},{8*N-12*x-s,-12},(N/4-x)*H};
}
struct Branch{
    int id;
    Arm l;
    L start,stop;
};
L pieces;
L lower(L a,L b,L limit,bool triangle){
    L t=a+1+triangle,u=b+1+triangle;
    Branch list[10];
    L points[72];int m=0,h=0;
    auto add=[&](int id,Arm l,L i,L j){
        i=max(i,X0);j=min(j,l.end());
        if(j<=i)return;
        list[m++]={id,l,i,j};
        points[h++]=i;points[h++]=j;
    };
    for(int id=0;id<6;++id){
        L end=limit;
        if(id>=4){
            L p=id==4?a:b,r=a+b-p;
            end=min(end,boundary(p+2,r+2,N)*(H/5));
        }
        Curve c=line(id,t,u);
        add(id,c.first,X0,min(c.pivot,end));
        add(id,c.second,c.pivot,end);
    }
    for(int i=0;i<m;++i)for(int j=0;j<i;++j){
        auto &x=list[i],&y=list[j];
        if(x.l.b==y.l.b)continue;
        L q=(y.l.a-x.l.a)*H/(x.l.b-y.l.b);
        if(q>max(x.start,y.start)&&q<min(x.stop,y.stop))points[h++]=q;
    }
    sort(points,points+h);
    h=unique(points,points+h)-points;
    L sum=0,begin=X0;
    int last=-1;
    auto emit=[&](L end){
        if(last<0)return;
        ++pieces;
        auto &z=list[last];
        if(triangle){sum+=z.l.area(begin,end);return;}
        end=min(end,line(z.id,a+2,b+2).clip());
        if(end<=begin)return;
        for(int t=0;t<=2;t+=2)for(int u=0;u<=2;u+=2)
            sum+=line(z.id,a+t,b+u).area(begin,end);
    };
    for(int i=1;i<h;++i){
        L x=points[i-1],y=points[i],best=0;
        int top=-1;
        for(int j=0;j<m;++j){
            auto &e=list[j];
            if(e.start>x||e.stop<y)continue;
            L test=e.l.value(x)+e.l.value(y);
            if(test>best||(test==best&&j==last)){top=j;best=test;}
        }
        if(last!=top){
            emit(x);
            begin=x;last=top;
        }
    }
    if(h)emit(points[h-1]);
    return sum/(triangle?1:4);
}
L ordinate(L num,L v,int upper){
    if(num<=16*v)return 0;
    L i=(num*M+upper*(8*v-1))/(8*v);
    if(i>U)return upper?high[U]+25:low[U]-25;
    return upper?low[i]+25:max<L>(0,low[i]-25);
}
L base(L x,L y,L z,L D){
    return max({notch(x,D),notch(x+y,D),notch(x+y+z,D),min(5*D-3*z,8*D-16*y)});
}
L sliver(L i,L j){
    L v=j+1,x=i+1,y=j+1;
    L bound=base(x,y,v,R);
    for(L u:{x,y})if(notch(u+v,R)>8*(u+v+2*(x+y-u)))bound=max(bound,notch(u+v,R));
    L a=ordinate(5*R-8*(i+j+j),j,1);
    L b=ordinate(bound-8*(x+y+v),v,0);
    return divup((a-b)*Z(R),2*j*j);
}
L wedge(L i,L j){
    L ans=0;
    for(int flip=0;flip<2;flip++){
        L t=flip?j:i,s=i+j-t;
        array<L,4> corners;
        for(int k=0;k<4;k++)corners[k]=boundary(t+k%2,s+k/2,R);
        L left=max(5*R/1000,corners[3]),right=min({5*j,3*R/5,corners[0]});
        if(left>=right)continue;
        L measure=0;
        for(auto z:corners)measure+=min(z,right)-left;
        if(measure<=0)continue;
        L a=notch(5*(t+1)+right,5*R);
        L proposal=ordinate(a-8*(5*(i+j+2)+right),right,0);
        if(!proposal)continue;
        L start=base(5*i,5*j,left,5*R);
        if(notch(5*(s+1)+left,5*R)>8*(5*(s+1)+left+10*(t+1)))
            start=max(start,notch(5*s+left,5*R));
        L value=ordinate(start-8*(5*(i+j)+left),left,1);
        if(proposal>value)ans=max(ans,L((Z(proposal-value)*measure*5*R)/(4*left*right)));
    }
    return ans;
}
L price(L i,L j,L g){
    L a=5*N-16*(i+j);
    if(i==j){
        L upper=min(X1,2*(j+1)*H);
        L gap=Arm{a,0}.area(X0,upper,1)-lower(2*i,2*j,upper,true);
        return divup(Z(g)*gap*5,i*j);
    }
    L end=min(X1,2*j*H);
    L cut=min(end,max(X0,(a-32)*(H/24)));
    constexpr L P=1024;
    L d=(2*i+1)*(2*j+1);
    L delta=divup(16*P*(i+j+1),d);
    L ref=Arm{P*(a-16)+delta,0}.area(P*X0,P*cut,1,P)+Arm{a,0}.area(cut,end,1);
    L remaining=ref-wedge(i,j)-lower(2*i,2*j,end,false);
    L unit=divup(Z(5)*g*remaining*d,2*Z(i)*(i+1)*j*(j+1));
    if(25*j<3*R){
        L term=divup(Z(10)*g*sliver(i,j),i*j);
        assert(unit<=INT64_MAX-term);
        unit+=term;
    }
    return unit;
}
int main(int argc,char**argv){
    assert(argc==2);
    R=atoi(argv[1]);assert(R>=1000&&R%1000==0&&R<=60000);
    N=2*R;
    X0=(N/1000)*H;X1=(3*N/25)*H;
    prepare();
    Z acc=0,table[50][50]={};
    L cells=0,positive=0;
    for(L j=R/4-1;j>=R/1000;--j)for(L i=R/4-1;i>=j;--i){
        L g=height[i/(R/1000)]+height[j/(R/1000)]-100000;
        if(g<=0)continue;
        L c=price(i,j,g);
        table[i/(R/200)][j/(R/200)]+=c;
        acc+=c;
        cells++;positive+=c>0;
    }
    assert(acc<Z(1)<<63);
    for(int i=0;i<50;i++)for(int j=0;j<=i;++j)
        if(table[i][j])cout<<i<<" "<<j<<" "<<L(table[i][j])<<"\n";
    cout<<R<<" "<<cells<<" "<<positive<<" "<<pieces<<" "<<L(acc)<<"\n";
}

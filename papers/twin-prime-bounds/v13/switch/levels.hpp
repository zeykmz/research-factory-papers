using W=__int128;
constexpr I M=200000, Q=10000000000000LL, ERR=11, L=12*M;
constexpr I UNIT=1000000000000000000LL;
vector<I> F(L+1), f(L+1);
void tables(){
    W A=(W)4*Q*M,B=0;
    for(I j=M;j<=L;++j){
        if(j>3*M)A+=f[j-M]+f[j-M-1];
        if(j>2*M)B+=F[j-M]+F[j-M-1];
        F[j]=A/(2*j);f[j]=B/(2*j);
        if(j>M){
            assert(F[j]<=F[j-1]+2*ERR && f[j]>=f[j-1]-2*ERR);
            assert(abs(F[j]-F[j-1])<=110000000 && abs(f[j]-f[j-1])<=110000000);
        }
    }
}
// Interval endpoint E(H,t)=F(H/t)/t at scale Q, directional rounding.
constexpr int DIVISIONS=5,GRID=DIVISIONS*1000;
I value(int H,int i,bool upper) {
    I x=I(GRID)*H*M,y=I(60000)*i;
    I a=x/y,b=x%y;
    I v;
    if(a>=L) v=upper?F[L]+11:f[L]-11;
    else {
        assert(a>=M);
        // v5 Part VII gives 11 units at each knot. F is convex, |F''|<=6.
        I y0=(W(F[a])*(y-b)+W(F[a+1])*b)/y;
        v=upper?y0+12:y0-200;
    }
    return (W(v)*GRID+(upper?i-1:0))/i;
}
I firstU[2][400][200],firstD[1501][200];
I perband[20],oldg[20];
int startband[21];
I bandCost(int z,int slot,int w,int D) {
    I total=0;
    for(int i=z*DIVISIONS;i<(z+1)*DIVISIONS;i++){
        int h=max(D,30000+30000*i/GRID);
        if(w){
            int lo=24000+36*slot+36*i/DIVISIONS;
            int hi=60000-60*(slot+w)-60*(i+1)/DIVISIONS;
            int chosen=min(lo,hi);
            if(chosen>h){
                assert(60*(slot+w)+60*(i+1)/DIVISIONS<chosen);
                h=chosen;
            }
        }
        assert(h>=30000&&h<=37500);
        // If h<3t at the upper edge F(H/t)=2t/H and the derivative vanishes.
        I cost=value(37500,i,true)-value(37500,i+1,false)
              -value(h,i,false)+value(h,i+1,true);
        assert(cost>=0);
        total+=cost;
    }
    return (total+9)/10;
}
// Upper alternative before the third extraction, fixed product subset per pair region.
constexpr int PGRID=4000;
static int frac[12*200000+1];
static I pairprice[2][400][210],pairCap[210],charged[20][20];
static int edge[20][21];
I endpointF(int x,int y,bool upper){
    if(x<=3*y)return (2*Q*y+(upper?x-1:0))/x;
    I idx=x*M/y, rem=x*M%y;
    if(idx>=L)return upper?F[L]+11:f[L]-11;
    I interp=(W(F[idx])*(y-rem)+W(F[idx+1])*rem)/y;
    return upper?interp+12:interp-200;
}
void pair_setup(){
    constexpr int N=PGRID, B=25*N/4, q=N/1000;
    for(int z=M;z<=L;z++){
        if(z<=3*M)frac[z]=1000000000;
        else{
            W num=W(z)*1000000000*(F[z]-f[z-M]+22);
            W den=2*W(M)*Q;
            frac[z]=min<W>(1000000000,(num+den-1)/den);
        }
        assert(frac[z]>=0);
    }
    auto T=[](int s){return min(5*(N+s),10*N-15*s);};
    #pragma omp parallel for schedule(dynamic)
    for(int code=0;code<560;code++){
        int width=1+(code/280),k=120+code%280;
        I* price=pairprice[width-1][k];
        int x0=k*q,x1=(k+width)*q;
        auto rate=[=](int s,int z){return min(10*(N-x1-s-z),4*N+6*(x0+s));};
        int pk=rate(0,0);
        for(int i=q;i<N/5;i++){
            int fix=max({T(i),pk,rate(i,1)});
            for(int j=q;j<=i;j++){
                int s=i+j;
                int best=max({fix,min(T(s),T(s+2)),rate(j,1),rate(s,2)});
                int a=best-10*(s+2),b=B-10*(s+2);
                assert(b>=a&&a>=10*(j+1)-5);
                int z=min<I>(L,I(a)*M/(10*(j+1)));
                z=max(z,int(M));
                W den=W(i)*j*a*b*(1+(i==j));
                W top=W(20)*N*(B-best)*frac[z]*1000000;
                I diff=endpointF(a,10*(j+1),true)-endpointF(b,10*(j+1),false);
                assert(diff>=0);
                W den2=W(i)*j*(j+1)*(1+(i==j));
                W top2=W(diff)*100*N;
                I charge=min((top+den-1)/den,(top2+den2-1)/den2);
                price[(100*i/N)*(100*i/N+1)/2+100*j/N]+=charge;
            }
        }
        for(int i=0;i<210;i++)price[i]=(price[i]+999)/1000;
    }
}

#include "affine.hpp"
void setup(){
    tables();
    ifstream b("bands.txt");
    string header;getline(b,header);
    I total=0;
    for(int t=0;t<20;t++)for(int u=0;u<=t;u++){
        int i,j;I val;b>>i>>j>>val;
        assert(b&&i==t&&j==u&&val>=0);
        total+=val;perband[t]+=val;assert(val>=charged[i][j]); pairCap[i*(i+1)/2+j]=(val-charged[i][j])/1000000;
    }
    assert(total==54116282346118231LL);
    for(int i=0;i<20;i++){
        assert(perband[i]>=oldg[i]);
        perband[i]=(perband[i]-oldg[i])/1000000;
    }
    for(int z=1;z<200;z++){
        for(int k=120;k<400;k++)for(int w=1;w<=2;w++)firstU[w-1][k][z]=min(bandCost(z,k,w,0),costAffine(z,k,w,0));
        for(int d=0;d<=1500;d++)firstD[d][z]=min(bandCost(z,0,0,d==0?0:36000+d),costAffine(z,0,0,d==0?0:36000+d));
    }
}

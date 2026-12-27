// Independent calculation of the new upper estimates with denominator 10^12.
// Uses the I, Z, raw, parent and width declarations in v8/switch/average.cpp.
namespace audit {
constexpr int mesh=200000, limit=12*mesh;
constexpr I unit=10000000000000LL;
I upper[limit+1],lower[limit+1],shape[limit+1];
I boundT[20],boundP[210];
I single[800][200],direct[1501][200],pairCost[800][210];
int pairOf[840];

I up(Z a,Z b){ return a>0?(a+b-1)/b:a/b; }

void table(){
    Z sf=0,sF=0;
    for(int t=mesh;t<=limit;t++){
        if(t<=3*mesh)upper[t]=(2*unit*mesh)/t;
        else{
            upper[t]=(4*Z(unit)*mesh+2*sf+lower[t-mesh])/(2*t);
            sf+=lower[t-mesh];
        }
        if(t>2*mesh){
            lower[t]=(upper[mesh]+2*sF+upper[t-mesh])/(2*t);
            sF+=upper[t-mesh];
        }
        shape[t]=1000000000;
        if(t>3*mesh){
            I d=upper[t]-lower[t-mesh]+22;
            shape[t]=min<I>(shape[t],up(Z(d)*t*1000000000,2*Z(mesh)*unit));
        }
    }
    assert(upper[limit]==5614594835671LL&&lower[limit]==upper[limit]);
}

I antiderivative(int h,int t,int sign){
    // h/60000 divided by t/5000 equals h/(12t).
    I a=I(h)*mesh,b=12*t,k=a/b;
    if(k>=limit)return sign>0?up(Z(upper[limit]+11)*5000,t):Z(lower[limit]-11)*5000/t;
    assert(k>=mesh);
    I mid=upper[k]-up(Z(upper[k]-upper[k+1])*(a-k*b),b);
    return sign>0?up(Z(mid+12)*5000,t):Z(mid-200)*5000/t;
}

#include "integral.hpp"
void makeSingles(){
    for(int z=1;z<200;z++){
        auto integral=[&](int h,int k,int w){
            I res=0;
            for(int a=5*z+5;a>5*z;a--){
                int j=std::max(h,30000+6*(a-1));
                if(w){
                    int left=24000+36*(5*k+a-1)/5;
                    int right=60000-12*(5*k+5*w+a);
                    j=max(j,min(left,right));
                }
                I start=antiderivative(37500,a-1,1)-antiderivative(j,a-1,-1);
                I end=antiderivative(37500,a,-1)-antiderivative(j,a,1);
                assert(start>=end);
                res+=start-end;
            }
            return up(res,10);
        };
        for(int p=120;p<400;p++)for(int w=1;w<=2;w++)single[p+(w-1)*400][z]=min(integral(0,p,w),improved(z,p,w,0));
        direct[0][z]=min(integral(0,0,0),improved(z,0,0,0));
        for(int j=1;j<=1500;j++)direct[j][z]=min(integral(36000+j,0,0),improved(z,0,0,36000+j));
    }
}

I ordinate(int a,int b,bool maximum){
    if(a>=12*b) return maximum?upper[limit]+11:lower[limit]-11;
    if(a<=3*b){
        I f=2*unit*b;
        return maximum?up(f,a):f/a;
    }
    I z=I(a)*mesh;
    I v=z/b, r=z-v*b;
    I value=upper[v]-up(Z(upper[v]-upper[v+1])*r,b);
    return maximum?value+12:value-200;
}
void makePairs(){
    constexpr int n=4000;
    auto T=[](int a){return min(5*(n+a),10*n-15*a);};
    #pragma omp parallel for schedule(dynamic)
    for(int k=120;k<400;k++){
        for(int w=1;w<=2;w++){
            I *price=pairCost[k+(w-1)*400];
            for(int j=4;j<800;j++)for(int i=j;i<800;i++){
                // Enumerate the four masks including the empty selection.
                int base=max(T(i),min(T(i+j),T(i+j+2)));
                for(int mask=0;mask<4;mask++){
                    int low=4*k+((mask&1)?i:0)+((mask&2)?j:0);
                    int high=low+4*w+(mask&1)+(mask>>1);
                    base=max(base,min(10*(n-high),4*n+6*low));
                }
                int residual=base-10*(i+j+2);
                int full=25000-10*(i+j+2);
                int idx=clamp<int>(I(mesh)*residual/(10*(j+1)),mesh,limit);
                int band=(i/40)*(i/40+1)/2+j/40;
                Z num=Z(80000000000LL)*(full-residual)*shape[idx];
                Z den=Z(residual)*full*i*j*(i==j?2:1);
                I lo=ordinate(residual,10*(j+1),true);
                I hi=ordinate(full,10*(j+1),false);
                assert(lo>=hi);
                I exact=up(Z(lo-hi)*400000,Z(i)*j*(j+1)*(1+(i==j)));
                price[band]+=min(up(num,den),exact);
            }
            for(int q=0;q<210;q++)price[q]=up(price[q],1000);
        }
    }
}

void readBands(){
    ifstream in("bands.txt");string header;getline(in,header);
    for(int i=0;i<210;i++){
        int t,u;I c;in>>t>>u>>c;
        assert(in&&t*(t+1)/2+u==i);
        boundP[i]=c;
    }
    int live=0;
    for(int i=0;i<span;i++){
        int id=i%bins/13,t=id/20,u=id%20;
        if(u>t){assert(parent[i]==0);continue;}
        int pos=t*(t+1)/2+u;
        boundP[pos]-=parent[i];
        for(int k=125;k<400;k++)if(raw[k][i]>parent[i]){
            pairOf[live++]=pos;
            break;
        }
    }
    assert(live==838&&width==840);
    for(int t=0;t<20;t++){
        for(int u=0;u<=t;u++){
            auto &b=boundP[t*(t+1)/2+u];assert(b>=0);
            boundT[t]+=b;b/=1000000;
        }
        boundT[t]/=1000000;
    }
}
struct Result{I original, first, both;};

Result evaluate(int *ls,int cnt,int *sub,int ns,int d){
    alignas(64) int best[840]={};
    for(int a=0;a<cnt;a++){
        auto row=rows[ls[a]];
        #pragma omp simd
        for(int i=0;i<840;i++)best[i]=max(best[i],row[i]);
    }
    I base[210]={};
    for(int i=0;i<838;i++)base[pairOf[i]]+=10LL*best[i];
    alignas(64) I one[200],pair[210];
    copy(direct[d-36000],direct[d-36000]+200,one);
    copy(boundP,boundP+210,pair);
    for(int p=0;p<ns;p++){
        auto s=single[sub[p]],b=pairCost[sub[p]];
        #pragma omp simd
        for(int i=1;i<200;i++)one[i]=min(one[i],s[i]);
        #pragma omp simd
        for(int i=0;i<210;i++)pair[i]=min(pair[i],b[i]);
    }
    Result ans{};
    int pos=0;
    for(int t=0;t<20;t++){
        I orig=0,upgrade=0;
        for(int u=0;u<=t;u++){
            orig+=base[pos];
            upgrade+=max(base[pos],boundP[pos]-pair[pos]);
            pos++;
        }
        I a=boundT[t]-accumulate(one+10*t,one+10*t+10,I(0));
        ans.original+=orig;
        ans.first+=max(orig,a);
        ans.both+=max(upgrade,a);
    }
    return ans;
}
}

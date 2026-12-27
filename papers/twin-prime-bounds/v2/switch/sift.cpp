#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <vector>
#include <cassert>
#include <cstdint>
using namespace std;
using I=long long;
using W=__int128;
constexpr I M=200000, Q=10000000000000LL, ERR=2000, L=12*M;
constexpr I UNIT=1000000000000000000LL;
vector<I> F(L+1), f(L+1);
I ceildiv(W a,I b){assert(a>=0&&b>0); return (a+b-1)/b;}
void tables(){
    W A=(W)4*Q*M,B=0;
    for(I j=M;j<=L;++j){
        if(j>3*M)A+=f[j-M]+f[j-M-1];
        if(j>2*M)B+=F[j-M]+F[j-M-1];
        F[j]=A/(2*j);f[j]=B/(2*j);
    }
    cout<<"F(12)-f(12) upper x 1e13 = "<<F[L]-f[L]+2*ERR<<"\n";
}
I f_low(I n,I d){
    if(n<=2*d)return 0;
    return max(0LL,f[min(L,n*M/d)]-ERR);
}
I f_high(I n,I d){
    if(n<=2*d)return 0;
    if(n>=12*d)return F[L]+ERR;
    return f[(n*M+d-1)/d]+ERR;
}
I F_high(I n,I d){
    assert(n>=d);return F[min(L,n*M/d)]+ERR;
}
I theta(I i,I N){return min(4*(N+i),8*N-12*i);}
I minimum(I i,I r,I N){return min(theta(i,N),theta(i+r,N));}
I lower(I i,I j,I k,I N){
   I ll=max({4*(N+i),minimum(i+j,2,N),minimum(i+j+k,3,N),min(5*N-3*(k+1),8*N-16*(j+1))});
   I s=minimum(i+k,2,N);
   if(s>8*(i+2*j+k+4))ll=max(ll,s);
   s=minimum(j+k,2,N);
   if(s>8*(2*i+j+k+4))ll=max(ll,s);
   return ll;
}
void correction(I N){
    assert(N>=1000 && N<=8000 && !(N%1000));
    I a=N/8, e=N/1000;
    I val=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:val)
    for(I i=e;i<N/5;++i){
        
        for(I j=e;j<=i;++j){
            I g=7;
            
            for(I k=e;k<=min(j,a-1);++k){
                if(5*N<=8*(i+j+3*k))break; // f(upper)=0
                I ll=lower(i,j,k,N);
                I n=ll-8*(i+j+2)-8*(k+1), d=8*(k+1);
                n=max(n,2*d);  // smallest useful argument 
                I dlo=f_low(n,d);
                I dhi=min(f_high(n*(8*k)+(5*N-ll)*d,d*(8*k)),f_high(5*N-8*(i+j+k),8*k));
                I diff=max(0LL,dhi-dlo);
                I mul=(i==j&&j==k)?6:((i==j||j==k)?2:1);
                val+=ceildiv((W)(UNIT/Q)*N*diff*g,7*i*j*k*k*mul);
            }
        }
    }
    cout<<"Correction x 1e18 = "<<val<<"\n";
}
int T(int i,int N){return min(4*(N+i),8*N-12*i);}
int low(int i,int n,int N){return min(T(i,N),T(i+n,N));}
int high(int i,int n,int N){return min(4*(N+i+n),8*N-12*i);}
int Hlo(int i,int j,int k,int N){
    int l=max({4*(N+i),low(i+j,2,N),low(i+j+k,3,N),min(5*N-3*(k+1),8*N-16*(j+1))});
    int s=low(i+k,2,N);
    if(s>8*(i+2*j+k+4))l=max(l,s);
    s=low(j+k,2,N);
    if(s>8*(2*i+j+k+4))l=max(l,s);
    return l;
}
int Hhi(int i,int j,int k,int N){
    int l=max({4*(N+i+1),high(i+j,2,N),high(i+j+k,3,N),min(5*N-3*k,8*N-16*j)});
    int s=high(i+k,2,N);
    if(s>8*(i+2*j+k))l=max(l,s);
    s=high(j+k,2,N);
    if(s>8*(2*i+j+k))l=max(l,s);
    return l;
}
// d2 contains the final prime and the positions in the indicated mask.
// Other prefix primes must satisfy the square conditions after d2.
int extra4(int i,int j,int k,int l,int N){
    int r=0;
    int s=low(i+l,2,N); // mask 1
    if(s>8*(i+l+max(2*j+2,j+2*k+3)+2))r=s;
    s=low(j+l,2,N); // mask 2
    if(s>8*(j+l+max(2*i+2,i+2*k+3)+2))r=max(r,s);
    s=low(i+j+l,3,N); // mask 3
    if(s>8*(i+j+l+2*k+5))r=max(r,s);
    s=low(i+k+l,3,N); // mask 5
    if(s>8*(i+k+l+2*j+5))r=max(r,s);
    s=low(j+k+l,3,N); // mask 6
    if(s>8*(j+k+l+2*i+5))r=max(r,s);
    return r;
}
I fourth(int N){
    assert(N>=200&&N<=6000&&N%200==0);
    I ans=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:ans)
    for(int i=N/50;i<N/5;++i){
        
        for(int j=N/50;j<i;++j){
            int g=7;
            
            for(int k=N/50;k<min(j,N/8);++k){
                if(8*(i+j+3*k+5)>=5*N)break;
                int H=Hhi(i,j,k,N);
                if(H>=5*N||Hlo(i,j,k,N)<=8*(i+j+3*k+5))continue;
                const I pref=7LL*(i+1)*(j+1)*(k+1);
                int B=H-8*(i+j+k);
                for(int l=max(N/50,B/56);l<k;++l){
                    int V=extra4(i,j,k,l,N);
                    if(V<=H)continue;
                    // s upper bound = B/(8l)-1. Increment lower bound = (V-H)/(8(l+1)).
                    I a=((B-8*l)*M+8*l-1)/(8*l);
                    I b=a+(V-H)*M/(8*(l+1));
                    if(a>=L)continue;
                    assert(a>=M);
                    I diff=F[a]-F[min(L,b)]-2*ERR;
                    if(diff<=0)continue;
                    const I den=pref*(l+1)*(l+1);
                    ans+=(W)(UNIT/Q)*N*diff*g/den;
                }
            }
        }
    }
    return ans;
}
int H4hi(int i,int j,int k,int l,int N,int h){
    int s=high(i+l,2,N);
    if(s>8*(i+l+max(2*j,j+2*k)))h=max(h,s);
    s=high(j+l,2,N);
    if(s>8*(j+l+max(2*i,i+2*k)))h=max(h,s);
    s=high(i+j+l,3,N);
    if(s>8*(i+j+l+2*k))h=max(h,s);
    s=high(i+k+l,3,N);
    if(s>8*(i+k+l+2*j))h=max(h,s);
    s=high(j+k+l,3,N);
    if(s>8*(j+k+l+2*i))h=max(h,s);
    return h;
}
struct Group{int idx,n,ceiling;};
I fifth(int N){
    assert(N>=200&&N<=2000&&N%200==0);
    I ans=0;
    #pragma omp parallel for schedule(dynamic) reduction(+:ans)
    for(int i=N/50;i<N/5;++i){
        
        int best[256];
        for(int j=N/50;j<i;++j){
            int g=7;
            
            for(int k=N/50;k<min(j,N/8);++k){
                if(8*(i+j+3*k+5)>=5*N)break;
                int h=Hhi(i,j,k,N);
                if(h>=5*N||Hlo(i,j,k,N)<=8*(i+j+3*k+5))continue;
                Group A[16]{};
                for(int m=1;m<16;++m){
                    int I3[3]={i,j,k};
                    int left=0,cap=0,idx=0,n=0;
                    for(int r=0;r<3;++r){
                        int p=I3[r];
                        if(m>>r&1){idx+=p;++n;}
                        else{cap=max(cap,left+2*(p+1));left+=p+1;}
                    }
                    A[m]={idx,n,cap};
                }
                for(int l=N/50;l<k;++l){
                    int H=H4hi(i,j,k,l,N,h);
                    if(H>=5*N)continue;
                    int sum=i+j+k+l,B=H-8*sum;
                    int Z0=max(N/50,B/56),Z1=min(l,(5*N-8*(sum+4))/24);
                    if(Z0>=Z1)continue;
                    fill(best+Z0,best+Z1,0);
                    for(int m=1;m<16;++m){
                        int x=A[m].idx,n=A[m].n,c=A[m].ceiling;
                        if(m&8){x+=l;++n;}
                        else c=max(c,i+j+k+3-x-n+2*(l+1));
                        int z0=max(Z0,H/4-N-x+1);
                        int z1=min({Z1,(8*N-H-1)/12-x-n,(5*N-1)/8-x-n-c});
                        // potential gain requires T(x+z)>H and square conditions after x+z
                        for(int z=z0;z<z1;++z){
                            int s=low(x+z,n+1,N);
                            if(s>8*(x+z+n+1+c))best[z]=max(best[z],s);
                        }
                    }
                    const I pref=7LL*(i+1)*(j+1)*(k+1)*(l+1);
                    for(int z=Z0;z<Z1;++z){
                        int V=best[z];
                        int rem=V-8*(sum+4+3*(z+1));
                        if(V<=H||rem<=0)continue;
                        I a=max(2*M,((B-8*z)*M+8*z-1)/(8*z));
                        I b=a+min(V-H,rem)*M/(8*(z+1));
                        if(a>=L)continue;
                        I diff=f[min(L,b)]-f[a]-2*ERR;
                        if(diff<=0)continue;
                        const I den=pref*(z+1)*(z+1);
                        ans+=(W)(UNIT/Q)*N*diff*g/den;
                    }
                }
            }
        }
    }
    return ans;
}

int main(int argc,char**argv){
    assert(argc==4);
    tables();
    cout<<"F(25/8) times 5 x 1e18 = "<<5*F_high(25,8)*(UNIT/Q)<<endl;
    int a=atoi(argv[1]),b=atoi(argv[2]),c=atoi(argv[3]);
    if(a)correction(a);
    if(b)cout<<"Fourth saving x 1e18 = "<<fourth(b)<<endl;
    if(c)cout<<"Fifth saving x 1e18 = "<<fifth(c)<<endl;
}

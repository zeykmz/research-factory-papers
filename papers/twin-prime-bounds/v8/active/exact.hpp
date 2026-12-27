#pragma once
// Each endpoint is c + s*q. Fractions are compared without rounding.
struct Root{
    int n,d;
    bool operator<(const Root &x)const{return n*x.d < x.n*d;}
};
struct Line{
    int c,s;
    bool before(const Line &x,Root t)const{
        int k=(c-x.c)*t.d+(s-x.s)*t.n;
        return k<0||(k==0&&s>x.s); // strict order just to the left of t
    }
};
struct Strip {
    // lower=max(l,f), upper=min(r,g), q in [lo,hi].
    int l,r;
    Line f,g;
    int lo;
    Root hi;
};
struct Reach{
    Line fixed,sliding;
    Line end(Root t)const{return fixed.before(sliding,t)?fixed:sliding;}
    void pay(Line x,Root& limit)const{
        for(auto y:{fixed,sliding})if(y.s>x.s){
            Root cut{x.c-y.c,y.s-x.s};
            if(limit<cut)limit=cut;
        }
    }
};

struct FirstProof{
    static constexpr int M=27*5;
    int U,L,S,w,v,stop,n=0;
    Strip row[M];
    FirstProof(int i,int j,int k,int N,int b):
        U(16*N-2*b-1),L(6*b-24*N+1),S(3*b-L),w(U-L),v(24*(k+1)),stop(8*N){
        if(w<=0)return;
        int low[8]={0,i,j,i+j,k,i+k,j+k,i+j+k},high[8];
        for(int a=0;a<8;++a){
            low[a]*=24;
            high[a]=low[a]+24*__builtin_popcount((unsigned)a);
        }
        for(int x=0;x<8;++x){
            int left=high[x],cap=3*b-high[7-x];
            if(left>stop||left>cap)continue;
            for(int y=7-x;;y=(y-1)&(7-x)){
                int z=7-x-y;
                int right=min(cap,S-high[z]);
                if(high[y]<=U && left<=right){
                    int Y=U-low[y],yy=U-high[y],Z=S-low[z],zz=S-high[z];
                    if(Y<=w||v<=w){
                        row[n++]={left,right,{left,0},{right,0},0,{v,1}};
                    }else{
                        if(left<=low[x]+w)
                            row[n++]={left,right,{left,0},{low[x]+w,0},0,{v,1}};
                        if(Z-w<=right)
                            row[n++]={left,right,{Z-w,0},{right,0},0,{v,1}};
                        if(left+w<right)row[n++]={left,right,{left,1},{low[x]+w,1},0,{v,1}};
                        if(zz-w>left)row[n++]={left,right,{Z-w,-1},{zz,-1},0,{v,1}};
                        if(yy>w&&Y-w<v)row[n++]={left,right,{left,0},{right,0},Y-w,{yy,1}};
                    }
                }
                if(!y)break;
            }
        }
    }
    bool covers()const{
        if(!n)return false;
        Root t{v,1};
        for(;;){
            Root next{w,1};
            Reach bound{{0,0},{0,0}};
            Line end{0,0};
            while(end.before({stop,0},t)){
                int best=-1;
                Line right=end;
                for(int h=0;h<n;++h){
                    auto& e=row[h];
                    if(end.before({e.l,0},t)||end.before(e.f,t)||
                       e.lo*t.d>=t.n||e.hi<t)continue;
                    Reach z{{e.r,0},e.g};
                    Line top=z.end(t);
                    if(right.before(top,t)){
                        right=top;
                        best=h;
                    }
                }
                if(best<0)return false;
                auto& e=row[best];
                bound.pay({e.l,0},next);
                bound.pay(e.f,next);
                if(next<Root{e.lo,1})next={e.lo,1};
                bound={{e.r,0},e.g};
                end=right;
            }
            bound.pay({stop,0},next);
            if(next.n<=w*next.d)return true;
            if(!(next<t))return false;
            t=next;
        }
    }
};
inline int first_best(int i,int j,int k,int N,int old){
    int hi=min(5*N,8*N-16*(j+1)),lo=old+1;
    if(hi<=lo||!FirstProof(i,j,k,N,lo).covers())return old;
    while(hi-lo>1){
        int c=(lo+hi)/2;
        if(FirstProof(i,j,k,N,c).covers())lo=c;else hi=c;
    }
    return lo;
}

#pragma once
// Independent check. Keep the scale in an open cell with a fixed set
// of feasible assignments and no immediate closure, then cover q.
namespace alternative {
struct QBand {
    int l,r,m; // q in [l+m*a, r+m*a]
    bool operator<(QBand t)const{return m!=t.m?m<t.m:l!=t.l?l<t.l:r<t.r;}
    bool operator==(QBand t)const{return m==t.m&&l==t.l&&r==t.r;}
};
struct Role{
    int x,X,y,Y,z,Z,hi;
};
inline bool full_cover(int i,int j,int k,int n,int b){
    int total=3*b,L=2*total-24*n+1,U=(48*n-2*total)/3-1,S=total-L;
    int W=U-L,V=24*(k+1),stop=8*n;
    if(W<=0)return false;
    Role a[27];int nr=0;
    int endpoints[110]={0,stop};int nep=2;
    for(int id=0;id<27;++id){
        int m=id,t[3]={},T[3]={};
        for(int e:{i,j,k}){
            int slot=m%3;m/=3;
            t[slot]+=24*e;T[slot]+=24*(e+1);
        }
        int h=min({S-T[2],total-T[1]-T[2],stop});
        if(T[0]>=h||T[1]>U)continue;
        a[nr++]={t[0],T[0],t[1],T[1],t[2],T[2],h};
        endpoints[nep++]=T[0];endpoints[nep++]=h;
        for(int e:{t[0]+W,S-t[2]-W})if(T[0]<e&&e<h)endpoints[nep++]=e;
    }
    sort(endpoints,endpoints+nep);
    nep=unique(endpoints,endpoints+nep)-endpoints;
    for(int s=1;s<nep;++s){
        int c=endpoints[s-1],d=endpoints[s];
        bool immediate=false;
        QBand bands[81];int m=0;
        for(int r=0;r<nr;++r){
            auto e=a[r];
            if(e.X>c||e.hi<d)continue;
            if(V<=W||d-e.x<=W||U-e.y<=W||S-c-e.z<=W){immediate=true;break;}
            bands[m++]={-e.x-W,-e.X,1};
            bands[m++]={U-e.y-W,U-e.Y,0};
            bands[m++]={S-e.z-W,S-e.Z,-1};
        }
        if(immediate)continue;
        if(m==0)return false;
        sort(bands,bands+m);m=unique(bands,bands+m)-bands;
        auto four=[&](int low,int high){
            pair<int,int> sections[81];int used=0;
            for(int h=0;h<m;++h){
                auto [l,r,k]=bands[h];
                int x=4*l+max(k*low,k*high),y=4*r+min(k*low,k*high);
                if(x<=y&&x<=4*V&&y>=4*W)sections[used++]={x,y};
            }
            sort(sections,sections+used);
            int p=4*W;
            for(int h=0;h<used&&sections[h].first<=p;++h)p=max(p,sections[h].second);
            return p>=4*V;
        };
        if(four(4*c,4*d))continue;
        // Insert every crossing of a q lower endpoint with a q upper
        // endpoint and the boundary comparisons. All are half-integers.
        vector<int> events={2*c,2*d};
        auto add=[&](int x){if(2*c<x&&x<2*d)events.push_back(x);};
        for(int u=0;u<m;++u){
            auto [l,r,k]=bands[u];
            if(k){
                add(2*(V-l)/k);add(2*(W-r)/k);
                add(2*(W-l)/k);add(2*(V-r)/k);
            }
            for(int h=0;h<m;++h)if(k!=bands[h].m)
                add(2*(bands[h].r-l)/(k-bands[h].m));
        }
        sort(events.begin(),events.end());
        for(int h=1;h<int(events.size());++h)if(events[h-1]<events[h]){
            int midpoint=events[h-1]+events[h];
            if(!four(midpoint,midpoint))return false;
        }
    }
    return true;
}
}

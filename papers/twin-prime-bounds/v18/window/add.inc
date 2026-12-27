// J and the first and second prime bins are in thousandths.
using Word=unsigned long long;
struct Slots{
    Word a[9]={};
    void on(int l,int r){ // slots l to r-1
        l=max(0,l);
        if(l>=r)return;
        assert(r<=448);
        while(l<r){
            int b=l&63,u=min(r-l,64-b);
            a[l>>6]|=((~0ULL)>>(64-u))<<b;l+=u;
        }
    }
    Word get(int i)const{
        int q=i>>6,r=i&63;
        return r? (a[q]>>r)|(a[q+1]<<(64-r)):a[q];
    }
    bool hit(int i)const{return a[i>>6]>>(i&63)&1;}
};
template<int J>
void widen(int* h,int *lo,int *hi,int n){
    constexpr int U=(2000-2*J)/3,S=1000-J,L=2*J-1000,w=U-L;
    static_assert(J>565&&J<625);
    Slots can;
    can.on(0,w);
    can.on(L,U);
    for(int i=0;i<n;i++)if(hi[i]<=S){
        can.on(hi[i]-w,lo[i]-1); // one slot slack in the first group
        can.on(S-lo[i]-w,S-hi[i]);
    }
    Word gap[4],no[8]={};
    for(int i=0;i<4;i++)gap[i]=~can.a[i];
    for(int i=0;i<7;i++)no[i]=~(can.a[i]&can.get(64*i+1));
    for(int t=40;t<=208;t++){
        if(h[t]>=60*J||3*t>=J)continue;
        if(!can.hit(t)){
            bool ok=true;
            for(int b=0;b<=(t>>6)&&ok;b++){
                Word miss=gap[b];
                if(b==(t>>6))miss&=(~0ULL)>>(63-(t&63));
                if(!miss)continue;
                int i=(t>>6)+b,k=t&63;
                Word failure=k?(no[i]>>k)|(no[i+1]<<(64-k)):no[i];
                if(miss&failure)ok=false;
            }
            if(!ok)continue;
        }
        h[t]=60*J;
    }
}
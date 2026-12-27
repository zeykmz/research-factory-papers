// From v6/third/delay.h, extending q to 14 and the slot count to 800.
// A sufficient test uniform on the whole closed exponent box.
// J in units 1/(8N). The capacities and all intervals below use 1/(24N).
inline bool covers(int i,int j,int k,int N,int J){
    int lo[8]={0,i,j,i+j,k,i+k,j+k,i+j+k},hi[8];
    for(int p=0;p<8;p++){
        lo[p]*=24;
        hi[p]=lo[p]+24*__builtin_popcount((unsigned)p);
    }
    int L=6*J-24*N+1,U=16*N-2*J-1;
    int R=3*J-U,S=3*J-L,w=U-L;
    if(w<0||3*J<hi[7])return false;
    pair<int,int> ranges[800];int n=0;
    // A mask x assigns its factors to the first group. Of the rest y goes
    // into the second, z into the third.
    for(int x=0;x<8;x++){
        if(hi[x]>8*N)continue;
        int right=3*J-hi[7-x];
        int extend=-1;
        for(int y=7-x;;y=(y-1)&(7-x)){
            int z=7-x-y;
            if(hi[y]<=U){
                int end=min(right,S-hi[z]);
                if(lo[y]>=L){extend=right;break;}
                extend=max(extend,min(end,lo[x]+w));
                int start=max(hi[x],R-lo[z]);
                if(start<=end)ranges[n++]={start,end};
                int v=24*(k+1);
                for(int q=1;q<=14 && q*v<=(q+1)*w;q++){
                    if(L-hi[y]>=q*v-w && L-lo[y]<=q*w){
                        extend=max(extend,end);
                        break;
                    }
                    int l=hi[x]+q*v,r=min(end,lo[x]+(q+1)*w);
                    if(l<=r)ranges[n++]={l,r};
                    l=max(hi[x],R-lo[z]-q*w);
                    r=min(end,S-hi[z]-q*v);
                    if(l<=r)ranges[n++]={l,r};
                }
            }
            if(!y)break;
        }
        if(extend>=hi[x])ranges[n++]={hi[x],extend};
    }
    int a=0;
    for(;;){
        int next=a;
        for(int r=0;r<n;r++)if(ranges[r].first<=a)next=max(next,ranges[r].second);
        if(next==a)return false;
        if(next>=8*N)return true;
        a=next;
    }
}
// Search is only a heuristic. Every new value used has passed covers.
inline int best(int i,int j,int k,int N,int start){
    if(start>=5*N-1 || !covers(i,j,k,N,start+1))return start;
    int a=start+1,b=5*N;
    while(b-a>1){
        int mid=(a+b)/2;
        if(covers(i,j,k,N,mid))a=mid;
        else b=mid;
    }
    return a;
}

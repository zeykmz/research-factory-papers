// All lower bounds returned are in units of 1/(8N).
inline int flexible(int i,int j,int k,int N,int stop){
    int cap=min(5*N,8*N-16*(j+1));
    if(cap<=stop)return stop;
    int u=low(j+k,2,N);
    int cross=max(5*N-3*(i+1-j),min(8*(N-i-j-2),8*(7*N+6*j)/13));
    int one=min(u,cross);
    // Sorted subset sums bounded separately at lower and upper corners.
    int x[9]={0,k,j,min(i,j+k),max(i,j+k),i+k,i+j,i+j+k,N};
    int y[9]={0,k+1,j+1,min(i+1,j+k+2),max(i+1,j+k+2),i+k+2,i+j+2,i+j+k+3,N};
    int a=min(i-j+1,k+1);
    int d[8]={k+1,j+1-k,a,max(i+1-j-k,j+k+2-i),a,j+1-k,k+1,N-i-j-k};
    int p[8];
    for(int s=0;s<8;s++)p[s]=5*N-3*d[s];
    int zero=cap;
    for(int r=0;r<8;r++){
        if(p[r]>=zero)continue;
        for(int s=r;s<8;s++){
            if(p[s]>=zero)continue;
            int h=8*(7*N+3*(x[r]+x[s]))/13;
            if(h>=zero)break;
            zero=min(zero,max({p[r],p[s],h,8*(N-y[r+1]-y[s+1])}));
            if(zero<=max(one,stop))return max(stop,min(cap,one));
        }
    }
    return max(stop,min(cap,max(zero,one)));
}

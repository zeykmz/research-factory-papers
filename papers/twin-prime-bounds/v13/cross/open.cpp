// Directly sum the still available cells in the 63 excluded pair blocks.
// Compile with -I pointing to the v12 density directory, read v6 third/selected.txt.
#define main original_v12_entry
#include "aligned.cpp"
#undef main

bool visited[50][50];
bool chosen[160][160][100];
void read_selection(){
    int a,b,c,rows=0,total=0;
    while(scanf("%d %d %d",&a,&b,&c)==3){
        assert(128<=a && a<160 && 80<=b && b<=a && 28<=c && c<=83);
        assert(!chosen[a][b][c]);
        chosen[a][b][c]=true;
        if(!visited[a/4][b/4])++total;
        visited[a/4][b/4]=true;
        ++rows;
    }
    assert(feof(stdin)&&rows==3490&&total==63);
}
// Positive length of intersection in every coordinate. Boundaries do not matter.
bool free_cell(int t,int u,int v,int N){
    for(int a=800*t/N;a<=(800*t+799)/N;a++)
        for(int b=800*u/N;b<=(800*u+799)/N;b++)
            for(int c=800*v/N;c<=(800*v+799)/N;c++){
                assert(a<160&&b<160&&c<100);
                if(chosen[a][b][c])return false;
            }
    return true;
}
template<int D>
void compute(int N) {
    const int m=N/200;
    Grid<D> g(N,N/50,3*N/25);
    I bins[50][50]={};
    #pragma omp parallel for schedule(dynamic,1)
    for(int u=N/50;u<N/5;u++){
        I rows[50]={};
        for(int t=u;t<N/4 && t+4*u<N;t++){
            if(!visited[t/m][u/m])continue;
            for(int v=g.klo;v<=u && v<g.khi && t+u+5+3*v<=(5*N-1)/8;v++){
                if(free_cell(t,u,v,N))rows[t/m]+=g.triple(t,u,v);
            }
        }
        for(int i=0;i<50;i++){
            #pragma omp atomic
            bins[i][u/m]+=rows[i];
        }
    }
    I total=0;
    for(int a=0;a<50;a++)for(int b=0;b<=a;b++)if(I add=bins[a][b]){
        printf("%d %d %lld\n",a,b,(long long)add);
        total+=add;
    }
    printf("%d %d %d %lld\n",D,N,N/50,(long long)total);
}
int main(int argc,char**argv){
    assert(argc==3);
    int d=std::atoi(argv[1]), n=std::atoi(argv[2]);
    assert(n>=800&&n%200==0);
    read_selection();prepare();
    switch(d){
        case 4:compute<4>(n);break;
        case 5:compute<5>(n);break;
        case 6:compute<6>(n);break;
        case 7:compute<7>(n);break;
        default:return 1;
    }
}

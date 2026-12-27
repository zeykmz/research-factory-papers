// Direct enumeration on ordered weight bins. No pruning by the value of the deficit.
#ifdef NDEBUG
#error Keep assertions enabled
#endif
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
const int D=100000;
vector<int> edges,weights;
long long visited[9];
int indices[8];
void add(int a,int left,int right,int repeat_factor){
    if(left>=1000)return;
    if(a>=4 && right>1000){
        ++visited[a];
        int X=-D;
        for(int i=0;i<a;++i)X+=weights[indices[i]];
        // For each i find the prefix of earlier indices where the interaction is positive.
        for(int i=1;i<a;++i){
            int t=D-weights[indices[i]];
            for(int j=0;j<i&&weights[indices[j]]>t;++j)X-=weights[indices[j]]-t;
        }
        if(X>0){
            cout<<a;
            for(int i=0;i<a;++i)cout<<" "<<indices[i];
            cout<<" "<<X<<" "<<repeat_factor<<"\n";
        }
    }
    if(a==8)return;
    for(int k=(a?indices[a-1]:0);k<int(edges.size())-1&&left+edges[k]<1000;++k){
        indices[a]=k;
        int run=1;
        while(run<=a && indices[a-run]==k)++run;
        add(a+1,left+edges[k],right+edges[k+1],repeat_factor*run);
    }
}
int main(){
    int k,y;cin>>k;assert(k==D);
    while(cin>>k>>y){
        assert(edges.empty()||(edges.back()<k&&weights.back()>=y));
        edges.push_back(k);weights.push_back(y);
    }
    assert(edges.front()==120&&edges.back()==1000&&weights.back()==0);
    add(0,0,0,1);
    for(int i=4;i<=8;++i)cerr<<i<<" "<<visited[i]<<"\n";
}
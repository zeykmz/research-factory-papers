// Independent test of each strictly improved level by complete interval sorting.
// No subset masks, dominance pruning, clipping shortcuts or search.
#include <array>
inline bool sorted_cover(int i,int j,int k,int grid,int b){
    const int total=3*b;
    const int bottom=2*total-24*grid+1;
    const int top=(48*grid-2*total)/3-1;
    const int width=top-bottom;
    const int third=total-bottom;
    const int v=24*(k+1);
    if(width<0)return false;
    vector<pair<int,int>> intervals;
    intervals.reserve(128);
    auto add=[&](int l,int r){
        if(l<=r)intervals.emplace_back(l,r);
    };
    for(int id=0;id<27;++id){
        int q=id;
        int low[3]={},high[3]={};
        for(int exponent:{i,j,k}){
            const int role=q%3;q/=3;
            low[role]+=24*exponent;high[role]+=24*(exponent+1);
        }
        if(high[1]>top)continue;
        const int left=high[0];
        const int right=min(third-high[2],total-high[1]-high[2]);
        if(left>right)continue;
        for(int p=0;p<=14;++p){
            const int l=p*v,r=(p+1)*width;
            // First residual a-x.
            add(max(left,l+high[0]),min(right,r+low[0]));
            // Second residual top-y.
            if(top-high[1]>=l&&top-low[1]<=r)add(left,right);
            // Third residual third-a-z.
            add(max(left,third-low[2]-r),min(right,third-high[2]-l));
        }
    }
    sort(intervals.begin(),intervals.end());
    int end=0;
    for(auto [l,r]:intervals){
        if(l>end)break;
        end=max(end,r);
    }
    return end>=8*grid;
}

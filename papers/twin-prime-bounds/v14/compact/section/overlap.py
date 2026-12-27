"""Recompute both moving-face credits before taking their maximum."""
import os,subprocess as sp
from pathlib import Path
from tempfile import TemporaryDirectory
here=Path(__file__).resolve().parent
if not __debug__:raise SystemExit('Enable assertions')
s=(here/'sections.cpp').read_text().split('L price(')[0]
def change(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
change('L wedge(','''L pairs,both,crossing,hit[2],bands,clipped,negative,other_mask;
L wedge(''')
change('    L ans=0;','    L ans=0,lower[2]={},upper[2]={},credit[2]={};')
change('        L measure=0;', '''        ++bands;
        if(left==5*R/1000)++clipped;
        if(left>corners[3])++negative;
        if(boundary(s+1,t+1,R)>left)++other_mask;
        lower[flip]=left;upper[flip]=right;
        L measure=0;''')
change('if(proposal>value)ans=max(ans,L((Z(proposal-value)*measure*5*R)/(4*left*right)));',
'''if(proposal>value){
            credit[flip]=Z(proposal-value)*measure*5*R/(4*left*right);
            if(credit[flip])++hit[flip];
            ans=max(ans,credit[flip]);
        }''')
change('    return ans;',r'''    if(credit[0]&&credit[1]){
        ++both;
        if(max(lower[0],lower[1])<min(upper[0],upper[1]))++crossing;
        if(i==11250&&j==11234){
            for(int k=0;k<2;k++)cout<<k<<" "<<lower[k]<<" "<<upper[k]<<" "<<credit[k]<<"\n";
            assert(ans==976036583 && ans<credit[0]+credit[1]);
        }
    }
    return ans;''')
s+=r'''
int main(){
    R=60000;N=120000;prepare();
    for(L i=60;i<15000;i++)for(L j=60;j<i;j++){
        if(height[i/60]+height[j/60]<=100000)break;
        ++pairs;
        wedge(i,j);
    }
    cout<<pairs<<" "<<bands<<" "<<clipped<<" "<<negative<<" "<<other_mask<<"\n";
    cout<<hit[0]<<" "<<hit[1]<<" "<<both<<" "<<crossing<<"\n";
}
'''
with TemporaryDirectory() as d:
    exe=Path(d)/'a'
    sp.run([os.getenv('CXX','g++'),'-std=c++17','-O3','-x','c++','-','-o',exe],input=s,text=True,check=True)
    out=sp.check_output([exe],input=(here.parent/'base/weights.txt').read_bytes()).decode()
print(out,end='')
a,b,c,d=([int(x) for x in line.split()] for line in out.splitlines())
assert sorted([a[1:],b[1:]])==[[18805,18814,350471110],[18805,18830,976036583]]
assert c[1:]==[40234082,14701,11759,16612115]
assert d==[3156994,2185856,170783,2475]

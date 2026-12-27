"""Instrument the unmodified v3 per-quadruple kernels at their outer boundary."""
import subprocess,sys,tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
original=(here/'moments.cpp').read_text()
def grouped():
    s=original.split('#ifndef TRADE_ONLY')[0]
    s=s.replace('template<int D>\nI deep','static I total[40][40][25];\nstatic bool wanted[40][40][25];\n#include <map>\nstatic map<int,I> hits[40];\ntemplate<int D>\nI deep')
    s=s.replace('for(int i=cut;i<N/4;i++){','for(int ii=0;ii<40;ii++)for(int i=ii*(N/200);i<(ii+1)*(N/200);i++){ if(i<cut)continue;')
    s=s.replace('auto h=base(i,j,k,N);','int jj=j/(N/200),kk=k/(N/200); if(!wanted[ii][jj][kk])continue; I& out=total[ii][jj][kk]; auto h=base(i,j,k,N);')
    assert s.count('answer+=gains')==4
    s=s.replace('answer+=gains','out+=gains')
    s=s.replace('I& out=total[ii][jj][kk];','''I out=0;
       struct Account {
           I& x; int i,j,k,n;
           ~Account(){
               if(!x)return;
               total[200*i/n][200*j/n][200*k/n]+=x;
               int a=800*i/n,b=800*j/n,c=800*k/n;
               int code=((a*160+b)*100+c)*8+((800*i+799)/n-a)*4+((800*j+799)/n-b)*2+((800*k+799)/n-c);
               hits[200*i/n][code]+=x;
           }
       } account{out,i,j,k,N};''')
    return s+"""
int main(int argc,char**argv){
    assert(argc==3);
    int d=atoi(argv[1]),n=atoi(argv[2]);
    int i,j,k; I g;
    while(cin>>i>>j>>k>>g){
        assert(0<=k&&k<25&&k<=j&&j<=i&&i<40&&g>0);
        wanted[i][j][k]=true;
    }
    tables();
    if(d==4)deep<4>(n,n/50);
    if(d==5)deep<5>(n,n/50);
    if(d==6)deep<6>(n,n/50);
    if(d==7)deep<7>(n,n/50);
    for(i=0;i<40;i++)for(j=0;j<=i;j++)for(k=0;k<25;k++)
        if(wanted[i][j][k])cout<<i<<" "<<j<<" "<<k<<" "<<total[i][j][k]<<endl;
    for(int a=0;a<40;a++)for(auto p:hits[a])cout<<p.first<<" "<<p.second<<endl;
}
"""
def replay(write=False):
    with tempfile.TemporaryDirectory() as work:
        exe=str(Path(work)/'old')
        subprocess.run(['g++','-std=c++17','-O3','-fopenmp','-x','c++','-','-o',exe],input=grouped(),check=True,text=True)
        data=(here/'blocks.txt').read_bytes()
        for d,n in [(4,4800),(5,2000),(6,1000),(7,800)]:
            out=subprocess.run([exe,str(d),str(n)],input=data,capture_output=True,check=True).stdout
            path=here/f'edges{d}.txt'
            if write:path.write_bytes(out)
            else:assert out==path.read_bytes()
            print(d,n,len(out.splitlines()),sum(int(row.split()[-1]) for row in out.splitlines() if len(row.split())==2),flush=True)
if __name__=='__main__':replay('--write' in sys.argv)

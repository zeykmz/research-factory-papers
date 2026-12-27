"""Compare grouped old credits, including the cell ownership, on grid 200."""
from pathlib import Path
from regroup import grouped,here
import subprocess,tempfile
def main():
    small=(here/'coarse.cpp').read_text()
    small=small.replace('I totals[8]={};','I totals[8]={}, cells[8][50][50][25]={};')
    small=small.replace('totals[depth]+=max','cells[depth][a[0]][a[1]][a[2]]+=max')
    small=small[:small.index('    for(int d=4;d<=7;d++)cout')]+"""
    int i,j,k;I g;
    while(cin>>i>>j>>k>>g)
       for(int d=4;d<=7;d++)cout<<d<<" "<<i<<" "<<j<<" "<<k<<" "<<cells[d][i][j][k]<<endl;
}
"""
    with tempfile.TemporaryDirectory() as tmp:
        data=(here/'blocks.txt').read_text()
        def compile(code,name):
            path=str(Path(tmp)/name)
            subprocess.run(['g++','-std=c++17','-O3','-fopenmp','-x','c++','-','-o',path],input=code,text=True,check=True)
            return lambda *args:subprocess.run([path,*args],text=True,check=True,input=data,stdout=subprocess.PIPE).stdout.splitlines()
        truth=compile(small,'all')()
        prod=compile(grouped(),'selection')
        for d in '4567':
            rows=prod(d,'200')
            want=[row[2:] for row in truth if row.startswith(d+' ')]
            assert len(want)==178 and rows[:178]==want
            print('matched grouping',d,len(want),sum(int(x.split()[-1]) for x in want),flush=True)
if __name__=='__main__':main()

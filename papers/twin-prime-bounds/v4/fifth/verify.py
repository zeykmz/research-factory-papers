"""Check exact integer totals and agreement between resolutions in the first three coordinates."""
from collections import defaultdict
from pathlib import Path
root=Path(__file__).resolve().parent
def load(path,R):
    data={}
    for line in (root/path).read_text().splitlines():
        i,j,k,value=map(int,line.split())
        assert 0<=k<=j<=i<R//5 and k<R//8 and value>0 and (i,j,k) not in data
        data[i,j,k]=value
    return data
for n,expected in [(600,5434689583812),(1000,20108691367888),(1600,36430993429787),(3200,56281921720999)]:
    small=load(f'cells{n}.txt',200)
    assert sum(small.values())==expected
    if n>=1600:
        large=load(f'fine{n}.txt',800)
        back=defaultdict(int)
        for (i,j,k),v in large.items():back[i//4,j//4,k//4]+=v
        assert back==small
        print(n,len(small),len(large),expected)
    else:print(n,len(small),expected)

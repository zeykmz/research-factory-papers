from pathlib import Path
import numpy as np
data=np.zeros((50,50))
for name in ['C','g4','g5','g6','g7','zero','inactive','wedge']:
    root=Path(__file__).resolve().parents[1]
    v7=root/'prior' if (root/'prior').is_dir() else root.parent/'v7'
    p=v7/'grid'/(name+'.txt')
    assert p.is_file() and p.stat().st_size
    for line in p.read_text().splitlines():
        if len(line.split())!=3:continue
        i,j,d=map(int,line.split())
        data[i,j]+=d*(1 if name=='C' else -1)/1e18
def extra(label,R):
    t=label[0]
    a,b=(R[label[1]],R[label[1]+1]) if len(label)>1 else (0,R[0])
    return data[R[t]//5:R[t+1]//5,a//5:b//5].sum()

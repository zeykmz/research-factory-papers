"""Second strip ledger at a common integer denominator, using individual v6 cubes."""
from pathlib import Path
from math import lcm

def calculate(base,table_dir=None):
    base=Path(base).resolve()
    folder=Path(table_dir) if table_dir else base/'slab'
    prior=base/'prior/prior/prior' if (base/'prior').exists() else base.parent/'v6'
    whole=(base/'weights.txt').read_text().splitlines()
    d=int(whole[0])
    weight=[d]*1001
    for line in whole[1:]:
        start,value=map(int,line.split())
        weight[start:]=[value]*(1001-start)
    m=lcm(5,6,7)
    numerator=0
    for j in range(3,8):
        data=(folder/('C.txt' if j==3 else f'g{j}.txt')).read_text().splitlines()
        for line in data[(j==3):-1]:
            x,y,val=map(int,line.split())
            numerator+=(1 if j==3 else -1)*val*m*(weight[5*x]+weight[5*y]-d)
    for line in (prior/'third'/'fine3200.txt').read_text().splitlines():
        x,y,z,val=map(int,line.split())
        if z*25<3*800:continue
        a,b=5*x//4,5*y//4
        old=7-sum(p>=cut for p in [a,b] for cut in [125,155,180,200])
        assert old>0 and m%old==0
        numerator-=val*(m//old)*(weight[a]+weight[b]-d)
    return numerator*7//(d*m)

if __name__=='__main__':
    import sys
    here=Path(__file__).resolve().parent
    base=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent
    if len(sys.argv)==1 and not (base/'weights.txt').is_file():base=base.parent/'v9'
    print(calculate(base,here))

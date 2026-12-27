"""Check explicitly wrong alternative substitutions and the v16 region split.
The abstract tags deliberately enlarge supports. They test the documented
partition, not fine-cell acceptance in arbitrary C++ programs.
"""
from itertools import product
from collections import Counter
from pathlib import Path
from profiles import rows,text,Fr,array,D,ROOT

def witness():
    # Units 1/10000. The coordinates are strictly interior and sum to one.
    t=(1201,1202,1203,6394)
    assert sum(t)==10000 and all(t[i]<t[i+1] for i in range(3))
    w=[next(y for a,y in reversed(rows(9,'weights.txt',1)) if a*10<=q) for q in t]
    R=D-sum(w)+sum(max(0,w[i]+w[j]-D) for i in range(4) for j in range(i))
    vals=[]
    for v,step in ((9,50),(11,10)):
        bins=tuple((z-1200)//step for z in t[:3][::-1])
        vals.append(array(v)[bins])
    assert R==72508 and vals==[46254,64656]
    defect=max(R,0)-sum(vals)+sum(max(0,q-max(R,0)) for q in vals)
    assert defect==-38402
    print('double-triple counterexample in units 1/10000',t,'R and both P in units 1/100000',R,vals,'illegal final',defect)

def domains():
    # Overlap of a positive contribution at the same depth. Earlier odd
    # activity is necessary, and odd terminal inactivity gives zero.
    cases=Counter()
    for d in range(4,12):
        for small,low_second,cube,third,fifth,seventh,short,short_parent in product((0,1),repeat=8):
            if cube and not small:continue
            if short_parent and not short:continue
            core=third and not cube and (d<5 or fifth) and (d<7 or seventh)
            labels={
                'inactive fourth':d==4 and not third,
                'extra fifth':d==5 and small and third and not fifth and not cube,
                'ordinary':core and d<=7 and not short,
                'old high first':core and not small and low_second and (d>=8 or short),
                'v15 short':core and small and 5<=d<=7 and short and not short_parent,
                'v15 side':core and not small and not low_second and (d>=8 or short),
                'v16 eighth':core and d==8 and small and not short_parent
            }
            assert sum(bool(x) for x in labels.values())<=1
            for k,v in labels.items():
                if v:cases[k]+=1
    assert len(cases)==7
    print('no duplicate labels in enlarged regions',dict(sorted(cases.items())))

def stale():
    # Changes only. These are not assertions that the corresponding
    # inequalities fail for the true count.
    strip=Fr(text(9,'slab/result.txt')[0].split()[-1])
    missing=int(strip)-int(text(9,'slab/result.txt')[-1].split()[-1])
    switch=sum(r[-1]-r[2]-r[4]-r[6] for r in rows(13,'switch/audit.txt'))
    assert missing==660729252771 and switch==133277318077192
    print('extra units if descendants not restored at strip deletion',missing)
    print('extra units from summing rival whole-section prices',switch)
    legacy=0
    weights=dict(rows(9,'weights.txt',1))
    for d in range(5,8):
        for i,j,old,new,c in rows(15,f'grids/short{d}.txt')[:-1]:
            assert c+old==new
            legacy+=7*old*max(0,weights.get(5*i,D)+weights.get(5*j,D)-D)
    print('extra exact units from summing both short prices',Fr(legacy,D))
    assert legacy==336676753298867940+2350264330896987211+9425812415743253593

def eighth():
    here=Path(__file__).resolve().parent
    alt=next((p for p in (here.parent/'eight',ROOT/'v16/eight',ROOT/'audit16/eight',ROOT.parent/'eight')
              if (p/'grid800.txt').is_file()),None)
    if alt is None:
        print('optional eighth grids absent')
        return
    areas=[];totals=[]
    for n in (600,800):
        a={}
        for line in (alt/f'grid{n}.txt').read_text().splitlines():
            i,j,x=map(int,line.split())
            assert (i,j) not in a and 0<=j<=i<n//5 and x>=0
            a[i,j]=x
        assert len(a)=={600:4362,800:480}[n]
        totals.append(sum(a.values()))
        times=2400//n
        area={(times*i+s,times*j+t):(i,j) for i,j in a for s,t in product(range(times),repeat=2)}
        assert len(area)==len(a)*times*times
        areas.append(area)
    rect=set(product(range(444,480),range(180,300)))
    assert set(areas[0])&set(areas[1])==set(areas[1])==rect
    delete={areas[0][p] for p in rect}
    assert len(delete)==270
    assert all((p in rect)==(key in delete) for p,key in areas[0].items())
    old=0
    for line in (alt/'grid600.txt').read_text().splitlines():
        i,j,x=map(int,line.split())
        if (i,j) in delete:old+=x
    assert sum(totals)-old==14155795473917
    print('eighth common grid cells',len(rect),'removed old rows',len(delete),'avoided double count',old)

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions.')
    witness();domains();stale();eighth()
    print('PASS')

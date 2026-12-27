"""Rebuild the directed endpoint. Run with assertions enabled."""
from pathlib import Path
from fractions import Fraction as F
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from collections import Counter
from hashlib import sha256
from cross.cross import compose,read,table,cases
from switch.verify import ledger as charge
from mass.fine import aggregate, section_check
root=Path(__file__).resolve().parent
def earlier(n):
    if (root/'prior').is_dir():return root.joinpath(*(['prior']*(13-n)))
    return root.parent/f'v{n}'
def data(path):
    return read(path.read_text())
def endpoint(v):
    return int((earlier(v)/'endpoint.txt').read_text())
def capture(call,path,*args):
    log=StringIO()
    with redirect_stdout(log):val=call(*args)
    assert log.getvalue()==(root/path).read_text(),path
    return val

def audit_withdrawal():
    src=earlier(6)/'third'
    chosen=set(data(src/'selected.txt'))
    (den,),*w=data(earlier(9)/'weights.txt')
    weight=dict(w)
    assert den==100000
    total=F()
    counts=0
    stats=data(root/'cross/withdraw.txt')
    assert len(stats)==4
    for d,n in cases.items():
        sums=Counter()
        for row in data(src/f'edges{d}.txt'):
            if len(row)!=2:continue
            k,val=row
            a,b,c=k//128000,k//800%160,k//8%100
            cells=product(*(range(t,t+1+((k>>i)&1)) for i,t in enumerate((c,b,a)))) 
            if any((x,y,z) in chosen for z,y,x in cells):sums[a//4,b//4]+=val
        *rows,tail=data(root/f'cross/orig{d}.txt')
        assert tail==(d,n,n//50,sum(sums.values()))
        assert len(sums)==len(rows) and sums==Counter({(i,j):y for i,j,y,x,g in rows})
        count=stats[d-4][3]
        assert stats[d-4]==(d,tail[-1],sum(t[3] for t in rows),count,sum(y-g*x for i,j,y,x,g in rows))
        counts+=count
        for i,j,y,x,g in rows:
            assert y>=g*x and g==7-sum(i>=k for k in (25,31,36))-sum(j>=k for k in (25,31,36))>0
            total+=(F(y,g)-x)*7*F(max(0,weight.get(5*i,den)+weight.get(5*j,den)-den),den)
    assert total==F(6905292246559,300000) and counts==105976149
    print('v6 intersecting positive old cells, unused rounding excess',counts,total)

def correction():
    chosen=data(earlier(6)/'third/selected.txt')
    (den,),*wp=data(earlier(9)/'weights.txt')
    w=dict(wp)
    seen={(i//4,j//4) for i,j,k in chosen}
    full=previous=extra=0
    print('depth N dropped_rows credited_rows dropped_raw credited_raw weighted_gross weighted_dropped weighted_credited')
    for d,n in cases.items():
        readfile=lambda path:path.read_text()
        allrows=readfile(earlier(12)/f'density/grid{d}.txt')
        dropped=readfile(root/f'cross/removed{d}.txt')
        restored=readfile(root/f'cross/grid{d}.txt')
        check,value=compose(d,n,chosen,w,allrows,dropped)
        assert check==restored
        prior=table(allrows,d,n)
        losses=table(dropped,d,n)
        extra+=value
        for (i,j),z in prior.items():
            price=7*max(0,w.get(5*i,den)+w.get(5*j,den)-den)
            if (i,j) not in seen:previous+=z*price
            full+=(z-losses.get((i,j),0))*price
    print('additional deduction',extra//den,'exact',F(extra,den))
    assert den==100000 and previous==96664627377654080094
    assert full==previous+extra==110074428635953209337
    return previous//den,full//den

def bounds():
    section_check()
    values=[]
    for name,d in [('upper',4),('lower',5)]:
        lines=(root/f'mass/{name}.log').read_text().splitlines()
        *rows,st,ch=lines
        assert [(int(a),int(b)) for a,b,z in map(str.split,rows)]==[(r,k) for r in (4,5) for k in range(d+1)]
        result=sum((-1)**int(k)*F(t) for r,k,t in map(str.split,rows))
        assert st=='mass '+str(result)
        gross=result*3231367129212*10**6
        assert ch=='gross charge scaled '+str(-(-gross//1) if name=='upper' else gross//1)
        tmp=StringIO()
        with redirect_stdout(tmp):control=aggregate(name+'.txt',d)
        assert [s for s in tmp.getvalue().splitlines() if s.startswith(('4 ','5 '))]==rows
        degrees=[F(t.split()[-1]) for t in tmp.getvalue().splitlines() if t.startswith('Degree ')]
        assert degrees==[sum(F(z) for r,k,z in map(str.split,rows) if int(k)==i) for i in range(d+1)]
        assert control==result
        values.append(result)
    return values

def calculate():
    if not __debug__:raise SystemExit('Enable assertions')
    v9=earlier(9)
    assert sha256((v9/'weights.txt').read_bytes()).hexdigest()=='5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c'
    a=endpoint(12)
    assert a==3156479631190354386
    old=int((earlier(12)/'switch/ledger.txt').read_text().splitlines()[-2].split()[-1])
    assert old==90547247307757625
    audit_withdrawal()
    prior,full=capture(correction,'cross/ledger.txt')
    print('v12 density floor, revised floor, gain',prior,full,full-prior)
    middle=capture(charge,'switch/ledger.txt',v9)
    print('switch at v9 mass, v12 and updated, gain',old,middle,old-middle)
    high,low=bounds()
    assert 0<low<high<F((v9/'mass.txt').read_text().splitlines()[6].split()[-1])
    q=int((root/'switch/result.txt').read_text().splitlines()[0].split()[5])
    assert q==3231367129212
    x,y=low*q*10**6,high*q*10**6
    gross=-(-y//1)
    org=90898270180548518
    print('mass times cap, floor below and ceiling above',x//1,gross)
    print('former gross, revised, gain',org,gross,org-gross)
    assert gross==90897919961477325
    net=middle-org+gross
    assert net==gross-sum(x[-1] for x in read('\n'.join((root/'switch/result.txt').read_text().splitlines()[1:])))
    print('revised switch',net)
    result=a+prior-full-old+net
    assert result==endpoint(11)-90561708500619157-full+net
    print('v12, combined reduction, endpoint',a,a-result,result)
    assert result==3156344640767440690
    return result
if __name__=='__main__':calculate()

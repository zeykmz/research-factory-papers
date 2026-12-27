"""Exact assembly from positive cell sums at scale 10^18. Standard library."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from math import factorial
from collections import Counter

root=Path(__file__).resolve().parent
arch=(root/'prior').is_dir()
v7=(root/'prior' if arch else root.parent/'v7')
v6=(v7/'prior' if arch else root.parent/'v6')
v4=(v6/'prior/prior' if arch else root.parent/'v4')
def lines(file):return (root/file).read_text().strip().splitlines()
def rows(file):return [tuple(map(int,line.split())) for line in lines(file)]
def down(x):return x//1
def up(x):return -((-x)//1)
def display(x):return ('-' if x<0 else '')+f'{abs(x)//10**18}.{abs(x)%10**18:018d}'

DEN,*tape=map(int,(root/'weights.txt').read_text().split())
cuts=tape[::2]; w=tape[1::2]
assert DEN==100000 and cuts==list(range(120,281,5))+[1000]
assert len(cuts)==len(w) and all(0<a<=DEN for a in w[:-2]) and w[-2:]==[0,0]
assert w==sorted(w,reverse=True)
def weight(i):return DEN if i<24 else w[min(i-24,len(w)-1)]
def g(i,j):return max(0,weight(i)+weight(j)-DEN)
def old(i):return 7-sum(i>=b for b in (25,31,36,40))
def prior(i,j):return max(0,old(i)+old(j)-7)
def scale(i,j):return F(7*g(i,j),DEN*prior(i,j))
def supports():
    assert 7*280<2000
    bins=[(5*(i+1),5*(j+1)) for i in range(24,56) for j in range(24,i+1) if g(i,j)]
    assert len(bins)==308
    assert max(a+4*b for a,b in bins if a<=250)==1000
    assert max(5*a+4*b for a,b in bins if a>250)==1995
    assert max(a+b for a,b in bins)==435
    assert min(min(2000-3*a,995+a)-2*(a+b) for a,b in bins)>=350
    assert min(min(1250,2000-3*a)-2*(a+b) for a,b in bins)>250
    assert all(a+b<470 for a,b in bins)
    assert 2000*(1+6+18)*10**18<factorial(65)
    print('admissible nonempty pair rectangles',len(bins))

def unit(name,header,control):
    raw=lines(v7/'grid'/(name+'.txt'))
    if name=='C':
        assert raw.pop(0)=='F(12)-f(12) upper x 1e13 = 22'
    data=[tuple(map(int,s.split())) for s in raw]
    *h,total=data.pop()
    assert tuple(h)==header and 0<total<10**18
    assert data==sorted(data) and len({(i,j) for i,j,v in data})==len(data)
    assert sum(v for i,j,v in data)==total
    assert all(0<=j<=i<50 and v>0 for i,j,v in data)
    # Same grids with old weights. Differences arise from rounding before multiplication.
    check=sum(v*prior(i,j) for i,j,v in data)
    diff=(check-control)*(1 if name=='C' else -1)
    assert 0<=diff<10**12,(name,diff)
    num=sum(g(i,j)*v*7 for i,j,v in data)
    amount=up(F(num,DEN)) if name=='C' else num//DEN
    print(name,'rows',len(data),'old-weight rounding loss',diff,'new',amount)
    return amount

def active():
    folder=v6/'third'
    oldrows=rows('active/prior.txt')
    chosen=set(rows(folder/'selected.txt'))
    assert sorted(chosen)==[p[:3] for p in oldrows] and len(chosen)==3490
    assert sorted(p for p in rows(v7/'active/revised.txt') if p[:3] in chosen)==oldrows
    newrows=rows('active/revised.txt')
    assert len(newrows)==len(oldrows) and all(a[:3]==b[:3] and 0<a[3]<=b[3] for a,b in zip(oldrows,newrows))
    def subtotal(entries):
        return sum(v*scale(i//4,j//4) for i,j,k,v in entries)
    details=rows('active/gains.txt')
    assert len(details)==len(newrows) and sum(r[7] for r in details)==578616
    for ref,cur,val in zip(oldrows,newrows,details):
        assert val[:3]==cur[:3] and min(val[3:])>=0
        assert cur[3]-ref[3]==sum(val[3:5])==sum(val[5:7])>0
    assert sum(r[3] for r in newrows)==611976043884086
    inc=subtotal(newrows)
    print('active increase',down(inc-subtotal(oldrows)))
    fifth=[p for p in rows(folder/'fine3200.txt') if p[:3] not in chosen]
    assert sum(p[-1] for p in fifth)==45921048640147
    lost=[]
    for d in range(4,8):
        check=Counter();allrows=Counter();charged=[]
        for entry in rows(folder/f'edges{d}.txt'):
            if len(entry)==4:
                i,j,k,y=entry
                assert (i,j,k) not in allrows
                allrows[i,j,k]=y
                continue
            e,v=entry
            a,b,c=e//128000,e//800%160,e//8%100
            check[a//4,b//4,c//4]+=v
            touched=list(product((a,a+(e//4%2)),(b,b+(e//2%2)),(c,c+e%2)))
            assert all((i//4,j//4,k//4)==(a//4,b//4,c//4) for i,j,k in touched)
            if chosen.intersection(touched):charged.append((a,b,c,v))
        assert allrows==check and len(allrows)==473
        assert sum(x[-1] for x in charged)==[417101608500416,67357041072937,9513058907034,1475723004914][d-4]
        lost.append(subtotal(charged))
    print('active direct, extra fifth, withdrawals',down(inc),down(subtotal(fifth)),*[up(z) for z in lost])
    print('active net',down(inc+subtotal(fifth)-sum(lost)))
    return down(inc+subtotal(fifth)-sum(lost))

def switched():
    raw=lines('mass.txt')
    test=lines('cross_mass.txt')
    assert raw[:6]==test[:6]==['3 0','4 4595','5 14004','6 0','7 0','8 0']
    mass=F(raw[6].split()[-1])
    assert F(test[6].split()[-1])==mass
    assert up(mass*10**18)==int(raw[-1].split()[-1])
    caps=lines('switch/result.log')
    assert caps[0]=='base savings 33141715427294781 upper cap 3232508270266 columns 840'
    k=3232508270266
    assert up(F(3211533703347000000+54116282346118231+1-33141715427294781,10**6))==k
    credit=0
    for s,r,ch in zip(caps[1:],(4,5),rows('sections.txt'),strict=True):
        idx,hits,control,point=map(int,s.split())
        assert idx==r==ch[0] and hits==sum(ch[1:-1])==ch[-1] and 0<control<point
        credit+=point
    gross=up(mass*k*10**6)
    assert gross>credit
    print('switch gross, credit, total',gross,credit,gross-credit)
    return gross-credit

def principal():
    base=lines('baseline.txt')
    assert len(base)==5 and len(lines('arb.txt'))==5
    for j,line in enumerate(base[:4]):
        a,b=map(int,line.rsplit('(',1)[1].split(')')[0].split(','))
        assert b==a+1 and [a,b]==list(map(int,lines('arb.txt')[j].split()[1:]))
    B=int(base[-1].split()[-1]);assert B==up(F(b,10**6))
    delay=lines('analytic/delay.txt')
    a,b=map(int,delay[-2].split()[-2:])
    assert b==a+1 and delay[-1].endswith(str(up(F(b,10**6))))
    for n,p0,p1,m0,m1,lo,hi in rows('box.txt'):
        assert lo==(p0-m1)//10**5 and hi==-((m0-p1)//10**5)
        assert lo*10**6<a<b<hi*10**6
    B+=up(F(b,10**6))
    print('delay correction, baseline',up(F(b,10**6)),B)
    C=unit('C',(3,8000,2),47149713539417684)
    moments=[]
    for d,n,control in zip(range(4,8),(4800,2000,1000,800),
            (12533314822768771,11507070752434809,2907783547335708,704636867127901)):
        moments.append(unit('g'+str(d),(d,n,n//50),control))
    changes=unit('zero',(0,16000,13402904),386301355657086)
    for name,control in [('inactive',161877251239207),('wedge',sum(row[-1] for row in rows(v7/'grid/control.txt')))]:
        header=rows(v7/'grid'/(name+'.txt'))[-1][:-1]
        assert header==(1,16000,13572334 if name=='inactive' else 2183171)
        changes+=unit(name,header,control)
    bill=active()
    return B,C,sum(moments),changes,bill

def remaining():
    extra=0
    cells=rows(v7/'weighted/matrix.txt')
    for n,side,count,cost,amount in rows(v7/'weighted/result.txt'):
        sub=[(i,j,q,v) for m,i,j,q,v in cells if m==n and (i>=200)==side]
        assert (n,side,count,cost) in rows(v7/'first/first.txt')
        assert sum(v for i,j,q,v in sub)==cost and sum(q for i,j,q,v in sub)==count
        if n==128000:extra+=sum(down(v*scale(i//5,j//5)) for i,j,q,v in sub)
    assert extra>0
    print('first tail',extra)
    deep=rows('tails/fine.txt')
    assert [x[0] for x in deep]==list(range(4,10))
    sums=sum(p[-1] for p in deep)
    assert rows('tails/sum.txt')==[(sum(p[-1] for p in deep[:4]),sum(p[-1] for p in deep[4:]),sums)]
    m=min(scale(i,j) for i in range(40,50) for j in range(36))
    assert m==F(4389,10000)
    x=sum(rows(v4/f'deep/g{d}.txt')[0][-1] for d in (10,11))
    assert x==29683205924438
    last=down(x*m)
    print('tails and high depths',sums,last)
    add=[(i,j,c,v) for n,h,i,j,c,v in rows('fourth/matrix.txt') if (n,h)==(16000,4)]
    assert len(set((i,j) for i,j,c,v in add))==len(add)==111 and sum(r[2] for r in add)==26475163
    fourth=sum(v*g(i,j)//DEN for i,j,c,v in add)
    assert fourth==264089966701677
    print('fourth after inactive',fourth)
    return extra,sums,last,fourth
def calculate():
    supports()
    B,C,main,early,act=principal()
    extra,tails,last,fourth=remaining()
    S=switched()
    G=main+early+act+extra+tails+last+fourth
    value=B+C+1-G+S
    old=rows(v7/'endpoint.txt')[0][0]
    assert old==3158590715610077181
    changes=(B-3052753092067306642,C-50660193452129346,31910190013305008-G,S-87087620103946200)
    assert value==old+sum(changes)<old and 0<G<C
    print('moments, inactive, net active',main,early,act)
    print('total lower deduction',G)
    print('changes',*changes)
    print('improvement',display(old-value))
    print('upper bound',display(value))
    return value
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    calculate()

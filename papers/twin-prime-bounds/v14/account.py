"""Reprice the full grids with rational weights and historical control rows."""
import sys
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'compact'))
import replay
from replay import cases,weights,ints,positive,grid
def earlier(v):
    if (root/'prior').is_dir():return root.joinpath(*['prior']*(14-v))
    return root.parent/f'v{v}'
def data(path):return ints(path.read_bytes())
def endpoint(v):return int((earlier(v)/'endpoint.txt').read_text())
def oldtable(path,d,n):
    *rows,last=data(path)
    assert last==(d,n,n//50,sum(z for i,j,z in rows))
    assert [r[:2] for r in rows]==sorted(set(r[:2] for r in rows))
    assert all(z>0 for i,j,z in rows)
    return Counter({(i,j):z for i,j,z in rows})
def parse(d,n,raw,touched,history=None):
    rows=positive(d,n,raw)
    if history is not None:assert Counter({(i,j):a for i,j,a,b,c in rows})==history
    assert all(a+c==b or (i,j) in touched for i,j,a,b,c in rows)
    return rows
def difference(prior,gain):
    assert prior>=0 and gain>=0
    return (prior+gain)//1-prior//1
def calculate():
    if not __debug__:raise SystemExit('Enable assertions')
    assert weights.read_bytes()==(earlier(9)/'weights.txt').read_bytes()
    (den,),*pairs=data(weights)
    marks=dict(pairs)
    assert den==100000 and len(marks)==len(pairs)
    price=lambda k:7*F(max(0,sum(marks.get(5*i,den) for i in k)-den),den)
    places=data(earlier(6)/'third/selected.txt')
    touched={(i//4,j//4) for i,j,k in places}
    assert len(places)==len(set(places))==3490 and len(touched)==63
    hist=unrestricted=extra=original=F()
    print("D N rows previous_complete new_complete disjoint_increment excluded_increment")
    for d,n in cases.items():
        name=f'grid{d}.txt'
        pre=oldtable(earlier(10)/'moment'/name,d,n)
        change=oldtable(earlier(12)/'density'/name,d,n)
        removed=oldtable(earlier(13)/f'cross/removed{d}.txt',d,n)
        assert removed<=change and set(removed)<=touched
        original+=sum((z-removed[k])*price(k) for k,z in change.items())
        rows=parse(d,n,(grid/name).read_bytes(),touched,pre+change)
        parse(d,200,(grid/f'test{d}.txt').read_bytes(),touched)
        left,right,add=(sum(r[k]*price(r[:2]) for r in rows) for k in (2,3,4))
        assert left>0 and 0<add<=right-left
        print(d,n,len(rows),left,right,add,right-left-add)
        hist+=left
        unrestricted+=right
        extra+=add
    assert hist==F(382136398787556313831,12500)
    assert original==F(110074428635953209337,100000)
    print("Earlier density change",original,"additional",extra)
    print("Gross change and overlap retained",unrestricted-hist,unrestricted-hist-extra)
    print("New density change before and after floor",original+extra,(original+extra)//1)
    old=endpoint(13)
    assert old==3156344640767440690
    gain=difference(original,extra)
    strip=F((earlier(9)/'slab/result.txt').read_text().splitlines()[0].split()[-1])
    old_c=int((earlier(9)/'account.txt').read_text().splitlines()[1].split()[-2])
    lines=(earlier(10)/'account.txt').read_text().splitlines()
    pre=int(lines[1].split()[-1])
    face=int(lines[5].split()[-1])
    assert old_c-strip>=pre==49928730965881709
    assert face==10389754885433
    fee=replay.section(60000)
    improve=pre-face-fee
    assert improve>0
    print("Remaining old C, new C, decrease",pre-face,fee,improve)
    revised=old-gain-improve
    rows=(earlier(13)/'switch/result.txt').read_text().splitlines()
    high=F((replay.here/'mass/upper.log').read_text().splitlines()[-2].split()[-1])
    cap=int(rows[0].split()[5])
    assert cap==3231367129212
    net=-(-high*cap*10**6//1)-sum(int(z.split()[-1]) for z in rows[1:])
    assert net==90546354897426921
    assert revised==endpoint(11)-90561708500619157+net-(original+extra)//1-improve
    print("v13, density gain, total gain, extended endpoint",old,gain,gain+improve,revised)
    out=StringIO()
    with redirect_stdout(out):short=replay.calculate()
    assert out.getvalue()==(replay.here/'ledger.txt').read_text()
    assert short==int((replay.here/'endpoint.txt').read_text())
    hi=-(-high*10**19//3)
    values=data(replay.here/'base/brief10000.log')
    full=sum(row[-1] for row in values)+hi+1
    assert full==3195326797528190072 and full-hist//1==3164755885625185567
    assert revised<short==full-unrestricted//1-values[1][-1]+fee<3164762200427594469
    print("Stand-alone start, deduction, elementary and refined endpoints",full,unrestricted//1,full-unrestricted//1,short)
    return revised
if __name__=='__main__':calculate()

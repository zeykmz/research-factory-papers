"""Two calculations of the twin-prime upper estimate, with integer rounding."""
import sys
from pathlib import Path
from fractions import Fraction as F
from io import StringIO
from contextlib import redirect_stdout

root=Path(__file__).resolve().parent
def earlier(n):
    return (root.joinpath(*(['prior']*(15-n))) if (root/'prior').is_dir() else root.parent/f'v{n}')
sys.path.insert(0,str(earlier(14)/'compact'))
import replay
grids=root/'grids'
sides=root/'side'
short={5:1600,6:800,7:600}
side={4:4000,5:2200,6:1600,7:1200,8:1000,9:1000,10:800,11:800}
unit=100000
def read(p):return replay.ints(p.read_bytes())
def whole(d,n,name):
    path=f'{name}{d}.txt'
    rows=replay.positive(d,n,(grids/path).read_bytes())
    old=replay.positive(d,n,(replay.grid/path).read_bytes())
    assert [(i,j,a) for i,j,a,b,c in rows if a]==[(i,j,b) for i,j,a,b,c in old]
    return rows
def price(rows):
    w=replay.height()
    return tuple(sum(row[l]*7*max(0,w[row[0]]+w[row[1]]-unit) for row in rows) for l in (2,3,4))
def side_total(d,n):
    rows=read(sides/f't{d}-{n}.txt')
    w=replay.height()
    assert n%200==0
    k=n//200
    wanted=[(i,j) for i in range(40*k,50*k) for j in range(36*k,i)
            if w[i//k]+w[j//k]>unit]
    assert [(i,j) for i,j,x in rows]==wanted
    assert all(x>=0 and 5*i>=n and 200*j<39*n for i,j,x in rows)
    return len(rows),sum(x for i,j,x in rows)
def reduced():
    """Uses v14/compact, the two ordinary price columns and the new side rows."""
    if not __debug__:raise SystemExit('Enable assertions')
    with redirect_stdout(StringIO()) as buf:value=replay.calculate()
    assert buf.getvalue()==(replay.here/'ledger.txt').read_text()
    assert value==int((replay.here/'endpoint.txt').read_text())==3162177757381564458
    assert replay.weights.read_bytes()==(sides/'weights.txt').read_bytes()
    left=right=0
    print('Ordinary: D N rows previous_complete new_complete (times 100000)')
    for d,n in replay.cases.items():
        whole(d,200,'test')
        rows=whole(d,n,'grid')
        a,b,c=price(rows)
        assert b>a>0
        print(d,n,len(rows),a,b)
        left+=a
        right+=b
    assert left//unit==30615483362995076
    start=value+left//unit
    assert start==3192793240744559534
    extra=0
    print('Side: D N rows credit')
    for d,n in side.items():
        k,x=side_total(d,n)
        assert 0<x<2**63
        print(d,n,k,x)
        extra+=x
    v=start-right//unit-extra
    print('Side sum',extra)
    print('Reduced input, deduction on ordinary grids, endpoint',start,right//unit,v)
    return v,extra
def new_short(d,n,stem):
    raw=(grids/f'{stem}{d}.txt').read_bytes()
    if d==4 and n==200:
        assert raw==b'4 200 4 0 0 0\n'
        return []
    rows=replay.positive(d,n,raw)
    assert all(i<40 and a+c==b for i,j,a,b,c in rows)
    return rows
def calculate():
    v,extra=reduced()
    assert extra==26315050899287
    assert replay.weights.read_bytes()==(earlier(9)/'weights.txt').read_bytes()
    selected=read(earlier(6)/'third/selected.txt')
    touched={(i//4,j//4) for i,j,k in selected}
    assert len(selected)==len(set(selected))==3490 and len(touched)==63
    add=total=0
    print('Ordinary: D N rows full_change disjoint_change omitted (times 100000)')
    for d,n in replay.cases.items():
        rows=whole(d,n,'grid')
        assert all(a+c==b or (i,j) in touched for i,j,a,b,c in rows)
        a,b,c=price(rows)
        assert b-a>=c>0
        print(d,n,len(rows),b-a,c,b-a-c)
        add+=c
        total+=b-a
        new_short(d,200,'small')
    print('Short: D N rows old_rule current_rule (times 100000)')
    tail=0
    for d,n in short.items():
        rows=new_short(d,n,'short')
        a,b,c=price(rows)
        assert b==a+c>a>0
        print(d,n,len(rows),a,b)
        tail+=b
    earlier_log=(earlier(14)/'account.txt').read_text().splitlines()
    before=F(next(r.split()[-2] for r in earlier_log if r.startswith('New density change ')))
    assert before==F(114480333502947837859,unit)
    prev=int((earlier(14)/'endpoint.txt').read_text())
    assert prev==3156296420543426384
    charge=before+F(add+tail,unit)
    adjusted=prev+before//1-charge//1-extra
    print('Full, disjoint, omitted, short (times 100000)',total,add,total-add,tail)
    print('Old and new joint floors',before//1,charge//1)
    print('Previous, decrease, extended endpoint',prev,prev-adjusted,adjusted)
    assert adjusted<v<3162177757381564458
    return adjusted
if __name__=='__main__':
    if sys.argv[1:]==['--reduced']:reduced()
    else:
        assert len(sys.argv)==1
        calculate()

"""Ledger units are 10^-18. Short route uses only v14 compact, v15 and this version."""
from pathlib import Path
from fractions import Fraction as F
from argparse import ArgumentParser
import sys,subprocess
root=Path(__file__).resolve().parent
def prev(n):
    r=root.joinpath(*(['prior']*(16-n)))
    return r if r.is_dir() else root.parent/('v'+str(n))
w=prev(14)/'compact/base/weights.txt'
def rows(path,size):
    tab=[tuple(map(int,line.split())) for line in (root/path).read_text().splitlines()]
    assert all(len(row)==size for row in tab)
    return tab
def columns(tab,first):
    return tuple(sum(col) for col in list(zip(*tab,strict=True))[first:])
def product(brief):
    path,other,size=(('brief/first.txt','brief_cross/rows.txt',8) if brief else
                     ('end/terminal.txt','end_cross/full.txt',7))
    assert (root/path).read_bytes()==(root/other).read_bytes()
    tab=rows(path,size)
    keys=[row[:3] for row in tab]
    assert len(keys)==710 and sorted(set(keys))==keys
    for r,j,k,c,p,*value in tab:
        assert r in (4,5) and 1<=j<r and 120<=k and r*k<=1000-j
        assert 0<=p<=c and c>0 and min(value)>=0 and max(value)==value[-1]
        if brief:assert value[-1]<=sum(value[:-1])
    assert [sum(row[3] for row in tab if row[0]==r) for r in (4,5)]==[1567829,7083081]
    return tab
def short():
    path=prev(15)/'account.py'
    old=subprocess.check_output([sys.executable,'-B',path,'--reduced'],cwd=path.parent)
    assert old==(prev(15)/'reduced.txt').read_bytes()
    start=int(old.split()[-1])
    totals=columns(product(True),3)
    print('Short input',start)
    print('Profile count, paid, extraction, direct, selected',*totals)
    result=start-totals[-1]
    assert result==3159624045825177364
    print('Short result',result)
    return result
def eighth():
    def take(n):
        tab=rows('eight/grid%d.txt'%n,3)
        assert len(tab)==(4362 if n==600 else 480)
        assert all(n//50<=j<=i<n//5 and v>=0 for i,j,v in tab)
        d={(i*2400//n,j*2400//n):v for i,j,v in tab}
        assert len(d)==len(tab)
        return d
    def rect(t):return 444<=t[0]<480 and 180<=t[1]<300
    a,b=take(600),take(800)
    removed={k:v for k,v in a.items() if rect(k)}
    assert len(removed)==270 and all(rect(k) for k in b)
    assert sorted(removed.items())==[((i*4,j*4),v) for i,j,v in rows('eight/control600.txt',3)]
    def atoms(group,h):
        return {(i+x,j+y) for i,j in group for x in range(h) for y in range(h)}
    assert atoms(removed,4)==atoms(b,3)
    assert len(atoms(b,3))==4320
    assert not (atoms(a.keys()-removed.keys(),4)&atoms(b,3))
    pay=sum(v for k,v in a.items() if k not in removed)+sum(b.values())
    print('Eighth, coarse, removed, fine, selected',sum(a.values()),sum(removed.values()),sum(b.values()),pay)
    return pay
def extended():
    assert w.read_bytes()==(prev(9)/'weights.txt').read_bytes()
    start=int((prev(15)/'endpoint.txt').read_text())
    assert start==int((root/'legacy/ledger.log').read_text().split('v 15 reassembled ')[1].split()[0])
    tab=product(False)
    assert [a[:4] for a in tab]==[a[:4] for a in product(True)]
    totals=columns(tab,3)
    print('Extended input',start)
    print('Profile count, paid, active only, selected',*totals)
    delta=eighth()+totals[-1]
    value=start-delta
    print('Decrease and extended result',delta,value)
    assert value==3156042929040122825
    return value
def controls():
    J,t,u=F(3,5),F(201,1000),F(20025,100000)
    assert (J-t)/2<u<t and (J-t-u)/u==F(265,267)<1
    assert 0<(J-t-u)/2<u
    assert 2/(J-t-u)>0
    assert 3231367129212*37135 < 2*10**12*60000 <= 3231367129212*37136
    assert F(3,5)-F(18,100)>2*F(5,24)
    print('Domain and competing price controls passed')
if __name__=='__main__':
    if not __debug__:sys.exit('Enable assertions')
    ap=ArgumentParser()
    ap.add_argument('--reduced',action='store_true')
    args=ap.parse_args()
    short()
    if not args.reduced:
        extended()
        controls()

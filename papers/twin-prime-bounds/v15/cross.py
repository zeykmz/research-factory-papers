"""Reprice columns using fractions and the version 11 starting point."""
from pathlib import Path
from fractions import Fraction as F
base=Path(__file__).resolve().parent
def path(d):
    return base.joinpath(*(['prior']*(15-d))) if (base/'prior').exists() else base.parent/('v'+str(d))
def table(file):return [list(map(int,x.split())) for x in file.read_text().splitlines()]
def grids(file):
    *rows,final=table(file)
    assert len(rows)==len(set(tuple(row[:2]) for row in rows))
    ans={}
    for i,j,a,b,c in rows:
        assert a>=0 and b>=a+c>=a
        ans[i,j]=(a,b,c)
    assert final[3:]==[sum(r[p] for r in ans.values()) for p in range(3)]
    return ans
def calculate():
    if not __debug__:raise SystemExit('Enable assertions')
    (den,),*steps=table(path(9)/'weights.txt')
    def height(i):
        return next(w for k,w in reversed([[-1,den]]+steps) if 5*i>=k)
    def weight(i,j):return 7*max(F(height(i)+height(j)-den,den),0)
    high=F((path(14)/'compact/mass/upper.log').read_text().splitlines()[-2].split()[-1])
    switch=(path(13)/'switch/result.txt').read_text().splitlines()
    gross=-(-high*int(switch[0].split()[5])*10**6//1)
    net=gross-sum(int(s.split()[-1]) for s in switch[1:])
    assert net==90546354897426921
    fee=sum(z for i,j,z in table(path(14)/'compact/section/f60000.txt')[:-1])
    assert fee==49914180035651916
    adj=int((path(11)/'endpoint.txt').read_text())-90561708500619157+net-(49918341210996276-fee)
    raw=F()
    overall=F()
    for d in range(4,8):
        old=grids(path(14)/f'compact/grids/grid{d}.txt')
        new=grids(base/f'grids/grid{d}.txt')
        prior=table(path(12)/f'density/grid{d}.txt')[:-1]
        revoked=table(path(13)/f'cross/removed{d}.txt')[:-1]
        raw+=sum(weight(i,j)*z for i,j,z in prior)-sum(weight(i,j)*z for i,j,z in revoked)
        raw+=sum(weight(*k)*v[2] for k,v in old.items())
        raw+=sum(weight(*k)*v[2] for k,v in new.items())
        overall+=sum(weight(*k)*v[1] for k,v in new.items())
        if d>=5:raw+=sum(weight(*k)*v[1] for k,v in grids(base/f'grids/short{d}.txt').items())
    ranges=table(base/'side/leading800.txt')
    assert {d:n for d,n,i,z in ranges}==dict(enumerate([4000,2200,1600,1200,1000,1000,800,800],4))
    extra=sum(z for d,n,i,z in ranges)
    endpoint=adj-(raw//1)-extra
    B=table(path(14)/'compact/base/brief10000.log')[0][-1]
    smaller=B+fee+1-(-high*10**19//3)-(overall//1)-extra
    print('From v11 before density and new region',adj)
    print('Joint lower estimate, floor',raw,raw//1)
    print('Complete ordinary grids before rounding',overall)
    print('Region from first-coordinate totals',extra)
    print('Reduced and extended endpoints',smaller,endpoint)
    return smaller,endpoint
if __name__=='__main__':calculate()

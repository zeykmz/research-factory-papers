"""Reconstruct the change from v8. No imports from either ledger."""
from pathlib import Path
from fractions import Fraction as F
from subprocess import check_output
import sys
base=Path(__file__).resolve().parent
v8=base/'prior' if (base/'prior').exists() else base.parent/'v8'
v4=v8/'prior/prior/prior/prior' if v8.name=='prior' else base.parent/'v4'
def text(x):return (base/x).read_text()
def rows(x):return [list(map(int,u.split())) for u in text(x).splitlines()]
def up(n,d):return (n+d-1)//d
if not __debug__:raise SystemExit('Enable assertions')
def baseline(x):return up(int(text(x/'arb.txt').splitlines()[3].split()[2]),1000000)
def fourth(x,n):
    height=[rows(x/"weights.txt")[0][0]]*1001
    for t,h in rows(x/'weights.txt')[1:]:height[t:]=[h]*(1001-t)
    d=rows(x/'weights.txt')[0][0]
    assert height[119]==d and height[120]==90836 and height[282]==0
    t={}
    for src,m in [(v8,16000),(x,n)]:
        for N,h,i,j,cnt,v in rows(src/'fourth/matrix.txt'):
            if N!=m:continue
            val=v*max(0,height[5*i]+height[5*j]-d)//d
            t[i,j]=max(t.get((i,j),0),val)
    return sum(t.values())
def bill(x):
    common=0
    for j in range(3,8):
        directory=x if j==3 and x==base else v4
        which='bonus' if directory==base else 'switch'
        header,*table=rows(directory/f'{which}/sector{j}.log')
        common+=sum(v[-1] for v in table)
    cap=up(3265649985693118232-common,1000000)
    m=F(text(x/'cross_mass.txt').split()[-1])
    head,*lines=text(x/('bonus' if x==base else 'switch')/'result.log').splitlines()
    assert int(head.split()[5])==cap
    return up(cap*m.numerator*1000000,m.denominator)-sum(int(r.split()[-1]) for r in lines)
delta=baseline(base)-baseline(v8)
credit=fourth(v8,16000)-fourth(base,8000)
switch=bill(base)-bill(v8)
P=int(text('triple/cross.log').split()[-1])
witness=check_output([sys.executable,'-B',base/'triple/profile_check.py',base],text=True)
assert witness==text('triple/profile.log')
E=int(witness.split()[-1])
old=int(text(v8/'endpoint.txt'))
strip=int(check_output([sys.executable,'-B',base/'slab/cross.py',base]))
print('v8',old)
print('baseline, fourth, switched, raw, excess, strip',delta,credit,switch,-P,E,-strip)
print('v9',old+delta+credit+switch-P+E-strip)

"""Upper bound on the entire switched term under the direct proof.
  python3 verify_switch.py --cap prints the K argument for maxswitch and sections.py.
  python3 verify_switch.py checks the totals in all production logs.
"""
from pathlib import Path
from fractions import Fraction as Q
import re,sys
here=Path(__file__).resolve().parent
def require(t):
    if not t:raise ValueError('switch check failed')
def up(q,d=18):
    x=-((-q.numerator*10**d)//q.denominator)
    return f'{x//10**d}.{x%10**d:0{d}}'
u=10**18
def read(f):
    return (here/f).read_text().strip()
diff,ref,loss,G4,G5=[int(s.split('=')[1]) for s in read('fine.log').splitlines()]
require(diff==4000 and ref==3211533703347000000 and loss==55375927153383399)
require(G4==17629835366718066 and G5==7387782120466127)
for m,n in [(4,2400),(5,1400)]:
    a,b,g=map(int,read(f'm{m}.log').split())
    require((a,b)==(m,n))
    if m==4:G4=max(G4,g)
    if m==5:G5=max(G5,g)
def extra(m,n):
    r=re.fullmatch(f'depth {m} grid {n} min {n//50} gain [*] 10[\\^]18 >= ([0-9]+)',read(f'g{m}.log'))
    require(r)
    return int(r[1])
G6,G7=extra(6,1000),extra(7,600)
require(0<G4+G5+G6+G7<loss)
K=(ref+loss+10**13-G4-G5-G6-G7+10**6-1)//10**6
require(K==3238255534401)
if '--cap' in sys.argv:
    print(K)
    sys.exit(0)
print('G4 G5 G6 G7 in 1e-18',G4,G5,G6,G7)
print('K at scale 1e-12',K)
S0=Q('.096948235740')
old=S0-Q(1748192507158125+207250261458526,u)
for n,hits in [(400,[79654,181736]),(1000,[1213397,6512971])]:
    rows=[list(map(int,l.split())) for l in read(f'cells{n}.log').splitlines()]
    require(len(rows)==2)
    for i,r in enumerate(rows):
        require(len(r)==6 and r[:4]==[4+i,n,K,hits[i]] and 0<r[4]<=r[5])
    mass=Q(3*K,10*10**12)*S0
    direct=mass-Q(sum(r[4] for r in rows),u)
    final=mass-Q(sum(r[5] for r in rows),u)
    print('grid',n,'without bonus <=',up(direct),'with bonus <=',up(final))
require(0<final<direct<old and up(final)=='0.093899153011643559')
print('S <=',up(final))
print('saving vs v1 >=',old-final)

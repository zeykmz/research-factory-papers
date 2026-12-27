'''Read v6, v7, v8, v9, v10 and v12 ledgers from the extracted archive or adjacent versions. All calculations are integers.'''
if not __debug__: raise RuntimeError('Enable assertions')
from pathlib import Path
from collections import Counter
from itertools import product
def rows(p):
    v,file=p.split('/',1)
    root=Path(__file__).resolve().parents[1]
    target=root.joinpath(*(['prior']*(12-int(v[1:])))) if (root/'prior').is_dir() else root.parent/v
    return [tuple(map(int,s.split())) for s in (target/file).read_text().splitlines()]
p='v6/third/'
sel=set(rows(p+'selected.txt'))
assert sel=={r[:3] for r in rows('v8/active/revised.txt')}
deny={(i//4,j//4) for i,j,k in sel}
print('excluded',len(sel),len(deny))
wt=[100000]*250
for x,y in rows('v9/weights.txt')[1:]:
 for i in range(x,len(wt)): wt[i]=y
def weight(i,j):
 v=set(max(0,wt[t]+wt[u]-100000)*7 for t in range(i*5,5*i+5) for u in range(j*5,5*j+5))
 assert len(v)==1
 w=v.pop()
 if w:assert i+1+4*(j+1)<=200
 return w
s=0
for d,n in [(4,4800),(5,2000),(6,1000),(7,800)]:
 def proc(q):
  *z,end=rows(q)
  assert end==(d,n,n//50,sum(r[2] for r in z))
  assert len(set(r[:2] for r in z))==len(z)
  assert all(4<=j<=i<50 and x>0 for i,j,x in z)
  return Counter({(i,j):x for i,j,x in z})
 a,b,c,diff=[proc(q) for q in ('v7/grid/g%d.txt'%d,'v9/slab/g%d.txt'%d,'v10/moment/grid%d.txt'%d,'v12/density/grid%d.txt'%d)]
 assert a==b+c
 lost=Counter()
 for r in rows(p+'edges%d.txt'%d):
  if len(r)!=2:continue
  q,v=r
  x,m=divmod(q,8)
  x,k=divmod(x,100)
  i,j=divmod(x,160)
  if any((i+e,j+f,k+g) in sel for e,f,g in product(range(1+(m>>2)),range(1+((m>>1)&1)),range(1+(m&1)))):
   lost[i//4,j//4]+=v
 assert set(lost)<=deny
 kept={ij for ij in diff if weight(*ij)>0 and ij not in deny}
 assert not set(lost)&kept
 delta=sum((c[k]+diff[k])*weight(*k) for k in kept)-sum(c[k]*weight(*k) for k in kept)
 bad=sum(diff[k]*weight(*k) for k in lost)
 print(d,'removed old blocks',len(lost),sum(lost.values()),'kept',len(kept),'delta*1e5',delta,'unfiltered numerator in charged blocks',bad)
 s+=delta
print('units, remainder',divmod(s,10**5))
assert s==96664627377654080094

"""Re-run the v17 example with weights from the production table."""
from itertools import combinations
from reprice import version
if not __debug__:raise SystemExit('Assertions required')
a=version(17)/'prices/audit_robust.py'
s=a.read_text()
scale,*runs=map(int,(version(9)/'weights.txt').read_text().split())
height=[scale]*1000
for start,value in zip(runs[::2],runs[1::2],strict=True):
    height[start:]=[value]*(1000-start)
assert scale==100000 and (height[280],height[281])==(3537,1607)
k=(120,245,280,354)
h=tuple(height[i] for i in k)
net=sum(h)-scale-sum(max(0,x+y-scale) for x,y in combinations(h,2))
assert h==(90836,36977,3537,0) and net==3537
print('Weights from file',h,'deficit',net)
for original,correct in [('weights=(90836,36977,1607,0)','weights='+repr(h)),('assert deficit==1607','assert deficit=='+str(net))]:
    assert s.count(original)==1
    s=s.replace(original,correct)
exec(compile(s,str(a),'exec'),{'__file__':str(a),'__name__':'__main__'})

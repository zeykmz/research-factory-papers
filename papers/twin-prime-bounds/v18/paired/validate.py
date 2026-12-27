from pathlib import Path
import sys
def read(p):
    return [tuple(map(int,s.split())) for s in p.read_text().splitlines()]
def table(p):
    *data,last=read(p)
    d,n,k,*z=last
    assert k==n//50 and z==[sum(x[q] for x in data) for q in (2,3,4)]
    assert [t[:2] for t in data]==sorted({t[:2] for t in data})
    assert all(4<=j<=i<50 and 0<=a<=b and b>0 and 0<=x<=b-a for i,j,a,b,x in data)
    return data,(d,n,k)
def verify(old,new,sel):
    source,t=table(old)
    data,u=table(new)
    excluded={(i//4,j//4) for i,j,k in read(sel)}
    assert len(excluded)==63 and t==u
    assert {(i,j):b for i,j,a,b,x in source}=={(i,j):a for i,j,a,b,x in data if a}
    assert all(a+x==b or (i,j) in excluded for i,j,a,b,x in data)
    if new.name.startswith(('short','small')):assert all(i<40 and a+x==b for i,j,a,b,x in data)
    print(new.name,'v15 full comparison OK',len(data),u)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    verify(*map(Path,sys.argv[1:]))

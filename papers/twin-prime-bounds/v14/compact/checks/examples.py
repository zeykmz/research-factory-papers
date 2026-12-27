"""Exact tests that distinguish the signs and membership of successive domains."""
N = 200
def T(x):return min(4*(N+x),8*N-12*x)
def H3(t,u,v):
    best=max(T(t),T(t+u),T(t+u+v),min(5*N-3*v,8*N-16*u))
    for x,y in [(t,u),(u,t)]:
        if T(x+v)>8*(x+v+2*y):best=max(best,T(x+v))
    return best
def more(a,old):
    j=len(a)
    best=old
    for mask in range(1,1<<(j-1)):
        if j==4 and mask in (4,7):continue
        selected=a[-1]+sum(x for i,x in enumerate(a[:-1]) if mask>>i&1)
        z=0
        test=0
        for i,x in enumerate(a[:-1]):
            if not mask>>i&1:test=max(test,z+2*x);z+=x
        if 8*(selected+test)<T(selected):best=max(best,T(selected))
    return best
def show(path):
    h=[H3(*path[:3])]
    for j in range(4,len(path)+1):h.append(more(path[:j],h[-1]))
    threshold=[8*(sum(path[:j])+2*path[j-1]) for j in range(3,len(path)+1)]
    return h,threshold
def probe():
    if not __debug__:raise SystemExit("Enable assertions")
    for name,a,levels in [
        ('would count twice',(38,37,13,8,5),[961,984,984]),
        ('invalid start',(37,36,18,14,5),[948,1000,1000]),
        ('new activity',(38,37,14,13,6),[958,958,976]),
        ('no continuation',(38,35,15,14,7),[955,955,955]),
    ]:
        h,p=show(a)
        assert h==levels
        assert all(x>y for x,y in zip(a,a[1:])) and 4<=a[-1] and a[2]<24
        assert 32<=a[1]<a[0]<=38
        if name=='invalid start':
            assert h[0]<p[0] and h[0]<8*(sum(a[:3])+2*a[3])
        else:
            assert h[0]>p[0]
            if name=='would count twice':
                assert p[2]<h[0]<h[1]==h[2]
            if name=='new activity':
                assert h[1]<p[2]<h[2]
            if name=='no continuation':
                assert h[2]<p[2] and h[2]<8*(sum(a)+2*6)
        print(name,a,h,p)
if __name__=='__main__':probe()

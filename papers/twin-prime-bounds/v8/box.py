"""An independent, coarser signed enclosure using ordered boxes and integer arithmetic."""
from pathlib import Path
file=Path(__file__).with_name('weights.txt')
d,*flat=map(int,file.read_text().split())
assert flat[0]==120
def bound(n):
    assert n%1000==0
    y=5*n//8
    a=3*n//25
    w=[d]*n
    for l,z in zip(flat[::2],flat[1::2]):
        w[l*n//1000:]=[z]*(n-l*n//1000)
    assert 2*w[y-4*a]>d
    scale=10**23
    p0=p1=m0=m1=0
    for k in range(a,(y-2*a+2)//3):
        for j in range(a,y-3*k-a):
            for i in range(max(j,k),y-j-3*k):
                e=y-i-j-3*k
                # Integrate over the ordered part of the cube. For i>j, v
                # can be below or above u. No cost for t<=v.
                if k<=j: # v<u<t
                    q=6 if i==k else 2 if j==k or i==j else 1
                    lo,hi=price(n*scale*(w[i]+w[j]-d),i,j,k,q*d,e)
                    p0+=lo
                    p1+=hi
                if j<=k: # u<v<t
                    q=6 if i==j else 2 if j==k or i==k else 1
                    lo,hi=price(n*scale*(d-w[j]),i,j,k,q*d,e)
                    m0+=lo
                    m1+=hi
    print(n,p0,p1,m0,m1,(p0-m1)//10**5,-((m0-p1)//10**5))
def price(c,i,j,k,q,e):
    assert c>=0 and e>0
    hi=-((-c*e)//((k+e)*i*j*k*k*q))
    e=max(0,e-5)
    lo=c*4*e//((2*k+2+e)**2*(i+1)*(j+1)*(k+1)*q)
    assert 0<=lo<=hi
    return lo,hi
if __name__=='__main__':
    for n in (2000,8000,16000):bound(n)

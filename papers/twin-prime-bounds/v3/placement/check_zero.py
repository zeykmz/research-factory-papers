"""Alternative small check by direct evaluation over every corner using fractions."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
def T(x):return min(4000+4*x,8000-12*x)
def bound(x,y,z):
    u=min(T(x+z),8000-16*y)
    s=F(u-8*(x+y+z),8*z)
    if s<=2:return (s-2)*10**15//1
    s=min(s,F(4))
    w=1-2/s
    return int(10**15*4*(w+w**3/3)/s)
def w(i):return 7-(i>=125)-(i>=155)-(i>=180)
hits=total=0
for k in range(60,110):
    for j in range(max(k+1,100),200):
        for i in range(max(170,j+1),min(200,976-4*j)):
            m=8*(i+j+3*k)
            if T(i)>m or m>=5000:continue
            if T(i+j)>m or T(i+j+k)>m or min(5000-3*k,8000-16*j)>m:continue
            if T(i+k)>max(m,8*(i+2*j+k)) or T(j+k)>max(m,8*(2*i+j+k)):continue
            if min(T(i+k),8000-16*j)<=m and min(T(j+k),8000-16*i)<=m:continue
            a,b=0,0
            for x,y,z in product((i,i+1),(j,j+1),(k,k+1)):
                a+=bound(x,y,z)
                b+=bound(y,x,z)
            if max(a,b)<=0:continue
            hits+=1
            den=56*(i+1)*(j+1)*k*(k+1)
            total+=1000000*(w(i)+w(j)-7)*max(a,b)//den
line=f'1000 {hits} {total}'
assert line==Path(__file__).with_name('zero.txt').read_text().splitlines()[0]
print('matched',line)

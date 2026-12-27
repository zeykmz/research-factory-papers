"""Second ledger without importing the primary programs."""
import sys
from pathlib import Path
from fractions import Fraction
if not __debug__:raise SystemExit('Assertions required')
root=Path(__file__).resolve().parent
old=root/'prior' if (root/'prior').is_dir() else root.parent/'v9'
def lines(x):return (root/x).read_text().splitlines()
def pairs(p):
    return [list(map(int,x.split())) for x in lines(p)]
def ceil(a,b):return (a+b-1)//b
[d],*data=pairs(old/'weights.txt')
w=[d]*1000
for x,y in data:w[x:]=[y]*(1000-x)
def weight(i,j):return 7*max(0,w[5*i]+w[5*j]-d)
# Recreate the v9 endpoint from the direct terms.
h=lines(old/'account.txt')
def end(i,n):return list(map(int,h[i].split()[-n:]))
a,b,c,k=end(1,4)
g,f,inc=end(3,3)
s=end(4,1)[0]
r=end(5,1)[0]
p=end(6,1)[0]
v=a+b+c+k-g-f+s-r-p
assert v==int(lines(old/'endpoint.txt')[0])
by_block={(i,j):v for i,j,v in pairs('cost/rows.txt')}
net=by_block.copy()
for i,j,count,x in pairs('face/face32000.txt'):
    net[i,j]-=x
    assert net[i,j]>=0
def cost(t):return sum(x*weight(*k) for k,x in t.items())
strong=v+(cost(net)-cost(by_block)+d-1)//d
# Reassemble both short controls from the independent program.
logs=lines('briefcheck/check.log')
x,y,z,B=map(int,logs[0].split())
m=Fraction(logs[-2].split()[1])
simple=x-y+z+int(logs[1].split()[1])+ceil(m.numerator*10**19,3*m.denominator)+1
short=simple
for n in (4,5):
    short-=sum(weight(i,j)*x for i,j,x in pairs(f'short/g{n}.txt')[:-1])//d
print(strong,short,simple)

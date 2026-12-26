#!/usr/bin/env python3
"""Exact arithmetic for a conditional finite bound on B(10^19 + 6*10^13).
The input counts are observations. The default run takes the published
aggregate bills as inputs. Supply --blocks FILE.xz to rederive those bills.
"""
import argparse
from bisect import bisect_right
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import lzma

SCALE=10**30
RATE=10**21
MOVE=548_000_000
LIMIT=10**18
C=Q(17,2)
LAMBDA=Q(12,5)
START=1_834_700_669_441*10**18
# Original input counts A007508 and sums A118552, at powers 17,18,19.
COUNTS=(90_948_839_353_159,808_675_888_577_436,7_237_518_093_734_545)
SUMS=(8845932851606583870445087810664,787856580445094973890123224025552,
      70616429955273062262709840557248156)
# Numerical data only. Source and meaning of each field are in PROOF.md.
OLD=((94605261916,6386907),(90757122990,12018139),(86979313432,23292529),
     (83517415066,44456649),(80587606526,79824171))
PUBLISHED=(
    (540004191519586658,(1,1,1,337122,22878),
     1871873941850202048267027422477556230380979655363864064391817882),
    (5404775917458601877,(0,2,3,3599999,0),
     167782943363504493214182381361252871762890207101193159264789402945))
TOTALS=(
2069454102,2069518462,2069391498,2069485861,2069425260,
2069507188,2069438250,2069488815,2069565197,2069431111,
2069483163,2069581388,2069525728,2069554655,2069505078,
2069520780,2069455959,2069463545,2069486490,2069494840)
BLOCK_HASH="f4d044da832be3dff4b86b73972ff231c7a8a740c6f9dcc766ddb155892bb748"

def check(ok, message):
    if not ok:
        raise ArithmeticError(message)

def decimal(u):
    return f"{u//SCALE}.{u%SCALE:030d}"

def lines():
    # Every inequality is valid at *every* length. The grid only selects
    # which valid inequalities to combine, without any interpolation.
    sizes=[1]
    while sizes[-1]<10**13:
        sizes.append(sizes[-1]+max(1,sizes[-1]//8))
    table=[(RATE,1,RATE,1)]*len(sizes)
    for p in range(5,1001):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        nxt=[]
        for size,(r,e,s,f) in zip(sizes,table):
            j=max(0,bisect_right(sizes,size//p)-1)
            if j+1<len(sizes) and size**2>p*p*sizes[j]*sizes[j+1]:
                j+=1
            u,b,v,d=table[j]
            if (v//p)*size>d*RATE:
                r-=2*(v//p)
                e+=2*d
            s-=2*((u+p-1)//p)
            f+=2*b
            if s*size<=f*RATE:
                s=f=0
            check(r>0 and min(e,s,f)>=0,'invalid rate')
            nxt.append((r,e,s,f))
        table=nxt
    return [(r,e) for r,e,_,_ in table]

def segments():
    # A portion of the rank function 2*s*(k-e) is valid on each segment.
    # Maximality of this choice is unnecessary.
    hull=[(Q(0),0,Q(0))]
    for r,e in sorted(set(lines()),reverse=True):
        s=Q(3*RATE,r)
        while True:
            v,w,left=hull[-1]
            if s==v and e>=w:
                break
            if s==v:
                hull.pop()
                continue
            hit=(s*e-v*w)/(s-v)
            if hit<=left:
                hull.pop()
                continue
            hull.append((s,e,hit))
            break
    total=0
    for i,(s,e,a) in enumerate(hull):
        b=hull[i+1][2] if i+1<len(hull) else Q(LIMIT)
        check(0<=a<b and s*(a-e)>=0,'bad segment')
        yield s,e,a,b,total
        total+=s*((b-e)**2-(a-e)**2)//1

def quadratic(a,b,c,l,r):
    # a*x^2 + b*x + c >= 0 on the closed interval [l,r]
    if min((a*l+b)*l+c,(a*r+b)*r+c)<0:
        return False
    return not (a>0 and 2*a*l<-b<2*a*r and 4*a*c<b*b)

def compare(pieces,threshold,movement):
    for s,e,a,b,total in pieces:
        left=max(a,Q(threshold))
        if left>b:
            continue
        for rate,error in OLD:
            v=Q(3*10**12,rate)
            if not quadratic(s-v,2*(v*error-s*e)-movement,
                             total+s*(e*e-(a-e)**2),left,b):
                return False
    return True

def rank_checks(pieces):
    check(pieces[0][2]==0 and pieces[-1][3]==LIMIT,'missing endpoint')
    check(all(i[3]==j[2] for i,j in zip(pieces,pieces[1:])),'gap')
    check(compare(pieces,0,0),'old mean intervals not covered')
    check(compare(pieces,10**9,MOVE),'inadequate mean gain')
    check(not compare(pieces,10**9,550_000_000),'excessive gain not rejected')
    for k in (3,4):
        for n in (0,10**9):
            q=[Q(3*10**12*(n-2*e),r) for r,e in OLD]
            check(q[2]>q[k]+1,'small block lane limit')
    check(Q(3*10**12*(13_000_000-2*OLD[0][1]),OLD[0][0])>=2,
          'zero tie limit')
    print('rank segments',len(pieces),'mean gain',MOVE,'negative control passed')

def replay(path):
    check(sha256(path.read_bytes()).hexdigest()==BLOCK_HASH,'input archive')
    pos=number=count=0
    sums=[0,0]
    lanes=[[0]*5 for _ in range(2)]
    marks={10**(17+i):x for i,x in enumerate(COUNTS)}
    with lzma.open(path,'rb') as f:
        for line in f:
            tag,word,*fields=line.split()
            a,w,n=map(int,fields)
            b=a+w
            check((tag,word)==(b'twin_A007508:',b'block') and a==pos and
                  0<=n<=min(w,LIMIT) and w>0 and b%2==0,'row')
            pos=b
            number+=n
            count+=1
            if b in marks:
                check(number==marks.pop(b),'count')
            if a<10**17:
                check(b<=10**17,'start')
                continue
            j=int(a>=10**18)
            check(b<=10**(18+j),'decade')
            u=PUBLISHED[j][0]
            z,k=max((max(0,3*10**12*(n-2*e)//r-1),i)
                     for i,(r,e) in enumerate(OLD))
            check(2*z<=w,'interval feasibility')
            h=min(b-z,max(a+z,u))
            lanes[j][k]+=1
            sums[j]+=2*n*SCALE*(h*h+u*u)//h
    check(not marks and count==4_000_075 and pos==10**19,'partition')
    for j,(_,hist,bill) in enumerate(PUBLISHED):
        check((tuple(lanes[j]),sums[j])==(hist,bill),'published aggregate')
    print('recomputed both source bills and histograms from all rows')

def decade(j):
    u,hist,bill=PUBLISHED[j]
    N=COUNTS[j+1]-COUNTS[j]
    M=SUMS[j+1]-SUMS[j]
    X=10**(18+j)
    t=Q(u,X)
    q=Q(MOVE,X)
    check(N<=LIMIT and Q(54,100)<=t<=Q(541,1000),'range')
    check(quadratic(C-LAMBDA,1-C*t,t,Q(1,10),t),'left derivative')
    check(quadratic(LAMBDA-C,1+C*t,t,t,Q(1)),'right derivative')
    check(sum(hist)==(360003,3600004)[j],'lane totals')
    bad=10**9*sum(hist[:3])+13_000_000*hist[4]
    # Lower bound for sum n*F(h), with F(h)=(h-t)^2/h.
    G=Q(bill,2*X*SCALE)-2*t*N
    bracket=C*G+LAMBDA*(t*N-Q(M,2*X))-19*bad
    gain=2*(q*bracket-N*(LAMBDA*q/(2*t))**2)/(X*t*t)
    check(gain>0,'no gain')
    old=(bill-SCALE*M)//(u*u)
    return old,(gain*SCALE)//1

def extension(pieces):
    path=Path(__file__).with_name('subblocks.txt')
    rows=path.read_text().splitlines()
    check(len(rows)==20,'subblocks')
    wide=3*10**12
    step=wide//16
    coarse=fine=count=0
    for i,row in enumerate(rows):
        a,*ns=map(int,row.split())
        check(a==10**19+wide*i and len(ns)==16 and sum(ns)==TOTALS[i],
              'source counts')
        count+=sum(ns)
        coarse+=2*SCALE*sum(ns)//(a+wide)
        for k,n in enumerate(ns,1):
            b=a+k*step
            check(0<=n<=step and b%6==4,'extension cut')
            s,e,l,_,prev=next(cell for cell in pieces if cell[2]<=n<=cell[3])
            lower=prev+s*((n-e)**2-(l-e)**2)
            fine+=2*SCALE*(b*n+lower)//(b*b)
    check(count==41_389_777_370 and coarse==8277929398455539665796,
          'published extension')
    return coarse,fine

def main():
    cli=argparse.ArgumentParser()
    cli.add_argument('--blocks',type=Path,help='original Chaffin XZ member')
    args=cli.parse_args()
    if args.blocks:
        replay(args.blocks)
    else:
        print('input mode: published aggregate bills and histograms')
    cells=list(segments())
    rank_checks(cells)
    data=[decade(0),decade(1)]
    before=START+sum(x for x,_ in data)
    check(before==1841801697048966723398140312167,'published value')
    after=before+sum(x for _,x in data)
    print('published at 10^19',decimal(before))
    print('new at 10^19      ',decimal(after))
    short,refined=extension(cells)
    print('published at X2   ',decimal(before+short))
    print('new at X2         ',decimal(after+refined))
    print('net improvement   ',decimal(after+refined-before-short))

if __name__=='__main__':
    main()

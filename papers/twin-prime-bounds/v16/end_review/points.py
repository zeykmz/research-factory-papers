"""Independent exact checks on the switched terminal estimate."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from pathlib import Path
from argparse import ArgumentParser
if not __debug__:raise SystemExit('Enable assertions')
Y=60000
cap=F(3231367129212,10**12)
beta=F(35,1000)
pilot=F(107,1000)
C=F(3,5)
loss=F(1,10**7)
stats=Counter()

def levels():
    # Pilot d/beta <= 4. Thus f(d/beta)/beta = 2 log((d-beta)/beta)/d.
    # Clear all denominators and compare the arguments of the logarithms.
    for h in range(36000,37501):
        for s in range(50):
            b=12010+10*s
            t=2*b-10     # midpoint at denominator 120000
            d=2*h-t
            e=2*6420     # beta = .107
            assert 2*e<d<4*e
            m=min(2*t,d) # twice min(t,d/2)
            assert m>4*11700 and e*2<m
            # (d-e)/e = max(1,(d-t)/t) * m(d-e)/(e(2d-m)).
            assert t*(2*d-m)==max(t,d-t)*m
            stats['exact delay comparisons']+=1
            if m<2*t:
                # Length of [m/2,t] times the pointwise upper cost
                # 2/((m/2)(72000-2t)) is dominated by the right-edge bound.
                assert (2*(2*t-m)*(h-b)*(36000-2*b) <=
                        (3*b-h)*m*(72000-2*t))
                stats['inactive midpoints']+=1
            if h>=3*b:assert 2*h-t>=2*t and t>=2*12000
    for i in range(125,400):
        for j in range(i+1,min(400,i+2)+1):
            g=lambda x:min(60000-60*x,24000+36*x)
            D=min(60000-60*j,24000+36*i)
            assert D==min(g(i),g(j))
            if cap*D<2*Y:
                assert min(cap*g(i),cap*g(j))<2*Y
                stats['rejected chord ranges']+=1
    assert cap*37104<2*Y<cap*37140
    assert F(37500-12000-2100,2100)<12
    assert F(37500-12000,2100)>12 # f at beta itself is eliminated by the identity.
    # Negative controls with .600, t>.200 and m<t.
    t=F(201,1000)
    m=(C-t)/2
    u=(m+t)/2
    assert C-t-u<u and 0<(C-t-u)/2<u and t+2*u>C
    # Forcing the model through u=t falsely adds a positive logarithm.
    assert t/(C-2*t)>1
    print('Inactive example J,t,m,u,d/u',C,t,m,u,(C-t-u)/u)

def place(n,p,L,third,additional,y,kind,lower=False):
    # Fixed group carries exactly p of the two prescribed divisors.
    slots=[n-loss/4,L-n-p-3*loss/4,p]
    if not third:slots[1],slots[2]=slots[2],slots[1]
    assert min(slots)>=0 and sum(slots)==L-loss
    assert 2*n+slots[1]+2*slots[2]<=1-loss/4
    assert 2*n+5*slots[1]+2*slots[2]<=2-loss/4
    free=(0,1) if third else (0,2)
    def push(a):
        index=max(free,key=slots.__getitem__)
        assert slots[index]>=a,(kind,n,L,p,slots,a)
        slots[index]-=a
    for v in additional:push(v)
    d=sum(slots[i] for i in free)
    assert y*(2 if lower else 1)<=d
    v=y
    for i in range(1,8):
        v=min(v*F(99,100),d/F(201 if lower and i==1 else 301,100))
        assert 2*v<d and (lower and i==1 or 3*v<d)
        push(v)
        d-=v
        assert sum(slots[j] for j in free)==d
    stats[kind]+=1

def product(k,weights):
    r=len(k);j=1000-sum(k)
    assert 0<j<r and r in (4,5)
    z=[weights[max(t for t in weights if t<=i)] for i in k]
    deficit=sum(z)-100000-sum(max(0,a+b-100000) for a,b in combinations(z,2))
    assert deficit>0
    x=tuple(F(r*i+j,1000*r) for i in k)
    assert sum(x)==1 and min(x)<=F(1,4)
    subsets=[]
    D=C;witness=None
    for m in range(1,r):
        for ids in combinations(range(r),m):
            v=sum(k[i] for i in ids)
            a=F(v+max(0,j-(r-m)),1000);b=F(v+min(j,m),1000)
            n=sum(x[i] for i in ids)
            assert a<n<b
            if a>=F(1,8) and b<=F(2,5):
                d=min(1-b,(2+3*a)/5)
                if d>D:D=d;witness=n
            if m<=2 and a<=F(36,100):subsets.append((n,a,b))
    if cap*D>=2:
        print('Whole-section alternative excluded',k,'D',D)
        return
    for s in (0,1,8,21,33,48,49):
        a=F(12000+10*s,Y);b=a+F(1,6000);t=(a+b)/2
        options=[((1+a)/2,'fallback',min(x))]
        if witness is not None:options.append((D,'direct',witness))
        for i,n in zip(k,x):
            if 125<=i<200:
                h=min(1-F(i+1,1000)-b,(2+3*(F(i,1000)+a))/5)
                options.append((h,'single',n))
        J,method,n=max(options)
        m=min(t,(J-t)/2)
        assert C<=J<=F(5,8) and m>F(195,1000)
        for lower in (True,False):
            place(n,0 if method=='direct' else t,J,method!='fallback',
                  [t] if method=='direct' else [],beta,method+' first',lower)
        for u in ((m+beta)/2,m-F(1,100000)):
            place(n,0 if method=='direct' else t,J,method!='fallback',
                  [t,u] if method=='direct' else [u],u,method+' inherited')
        if m<t:
            for i,n0 in zip(k,x):
                if i<=179 or 209<=i<390:
                    u=(m+t)/2
                    y=(C-t-u-loss)/2
                    assert 0<y<u
                    place(n0,t,C,False,[u],y,'small label tail' if i<180 else 'large label tail')
                else:stats['nonqualifying labels']+=1
        for q in (35,41,50,54,55,65,90,106,107,114,125,142,160,180,194,195,199):
            if q>=195 and J<3*b:continue
            l=F(q,1000);h=F(q+1,1000);u=(l+h)/2
            assert u<m
            trials=[(min((1+F(1,5)+l)/2,1-3*(F(5,24)+h)/2),0,min(x))]
            for n0,a0,b0 in subsets:
                trials.append((min(1-b0-h,(2+3*(a0+l))/5),1,n0))
            K,rule,n0=max(trials)
            if K>=F(605,1000) and K>J:
                if rule:
                    place(n0,u,K,True,[t],u,'two labels' if n0>F(2,10) and n0 not in x else 'one label')
                else:place(n0,t+u,K,False,[],u,'pair fallback')
                assert 1<(J-t-u)/u<(K-t-u)/u<12
                if q>=107:assert (K-t-u)/u<3
    stats['retained sections']+=1

def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('--weights',type=Path,default=Path(__file__).resolve().parents[2]/'v9'/'weights.txt')
    rows=p.parse_args().weights.read_text().splitlines()
    weights=dict(tuple(map(int,s.split())) for s in rows[1:])
    levels()
    for k in ((170,194,240,395),(170,195,239,395),(200,224,270,305),(200,200,200,399),
              (199,199,199,199,200),(120,220,244,415),(125,234,277,363),
              (175,176,177,233,238),(170,175,180,234,240),(160,180,190,220,249),
              (220,220,250,309),(194,197,208,400)):
        product(k,weights)
    for name in ('direct first','single first','fallback first','two labels','one label','pair fallback',
                 'small label tail','large label tail'):
        assert stats[name]>0,name
    for name,value in sorted(stats.items()):print(name,value)
    print('PASS')
if __name__=='__main__':main()

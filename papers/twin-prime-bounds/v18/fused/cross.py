"""Cross-check the section arithmetic and certify the row comparisons in unbounded integers."""
from argparse import ArgumentParser
from array import array
from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations
from math import factorial,prod
from pathlib import Path
Q=10**12
M=200000
U=100000
CAP=3231367129212
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
def read(path):
    return [tuple(map(int,s.split())) for s in path.read_bytes().splitlines()]

def weights(path):
    assert sha256(path.read_bytes()).hexdigest()=='5a92b376170dfbb5f405a255277dbf608a3eef4f40b3a01b6a0c9d1f1e96602c'
    (d,),*pairs=read(path)
    assert d==U
    w=[U]*1000
    for i,v in pairs:w[i:]=[v]*(1000-i)
    return w

def level(k):
    return min(60000-60*k,24000+36*k)

def credit(d):
    return CAP-((2*Q*60000+d-1)//d)

def options(k,j):
    r=len(k)
    direct=36000
    chord=(0,-37500)
    permit=False
    choices=set()
    for count in range(1,r):
        for selected in combinations(k,count):
            a=sum(selected)
            l=a+max(0,j-r+count)
            h=a+min(count,j)
            direct=max(direct,min(60000-60*h,24000+36*l))
            if count<=2:
                permit|=(h<=180 or 209<=l<h<=390)
                if l<=362:choices.add((l,h))
            if not (125<=l<h<=400):continue
            left,right=credit(level(l)),credit(level(h))
            if min(left,right)<0:continue
            assert l<=390 and h>=360
            t=r*(a-l)+j*count
            if left>right:t=r*(h-l)-t
            val=min(left,right)+abs(right-left)*t*(121-r+j)//(121*r*(h-l))
            top=min(37500,60000-60*l,24000+36*h)
            chord=max(chord,(val,-top))
    return direct,chord[0],-chord[1],permit,choices

@cache
def endpoint(t,h,cubic):
    z=max(0,h-3*t)
    d=(h-t)**2
    num=4*Q*t*z
    return num*(3*d+z*z)//(3*d*d) if cubic else num//d

@cache
def rebate(a,h,cubic):
    right=min(3*a+30,h)
    if right<=3*a:return 0
    return (endpoint(a,h,cubic)+endpoint(a+10,h,cubic))*(right-3*a)*60000//(2*a*right)

def inherited(k,direct):
    B=T=0
    levels=[]
    for a in range(12000,12500,10):
        h=direct
        for t in k:
            if 125<=t<=199:
                l=60*t+a
                h=max(h,min(60000-l-70,24000+3*l//5))
        B+=rebate(a,h,True)
        h=max(h,(60000+a)//2)
        T+=rebate(a,h,False)
        levels.append((a,h))
    return B,T,levels

@cache
def ordinates():
    F=array('q',[0])*(12*M+1)
    f=array('q',[0])*(12*M+1)
    # Interior trapezoid sum plus the endpoints, independent of the C++ sum of pairs.
    inside0=inside1=0
    for i in range(M,12*M+1):
        if i<=3*M:
            F[i]=2*Q*M//i
        else:
            F[i]=(4*Q*M+2*inside0+f[i-M])//(2*i)
            inside0+=f[i-M]
        if i>2*M:
            f[i]=(2*Q+2*inside1+F[i-M])//(2*i)
            inside1+=F[i-M]
    return F

@cache
def rate(q,d,up):
    width=(q+1)
    residual=d-12000-60*q
    if q>=107:
        return (1200*Q+(residual*width-1 if up else 0))//(residual*width)
    index=(M*residual+(0 if up else 60*q-1))//(60*q)
    assert M<=index<=12*M
    val=10*(ordinates()[index]+(25 if up else -25))
    return (val+(width**2-1 if up else 0))//width**2

def child_rates(options):
    rows=[]
    for q in range(35,200):
        K=min(36000+30*q,41160-90*q)
        for l,h in options:
            k=min(24000+36*(l+q),60000-60*(h+q+1))
            if l>=209 or k-60*(h+q+1)>=12500:
                K=max(K,k)
        if K>36000:rows.append((q,K,rate(q,K,True)))
    return rows

def gains(levels,choices,permit,peak):
    children=child_rates(choices)
    prices={}
    def at(a,h,root,full):
        key=(root,full)
        if key not in prices:
            low=high=0
            for q,K,p in children:
                if q>=195 and not full:continue
                v=max(0,rate(q,root,False)-p)
                assert not v or K>root
                if q<107:low+=v
                else:high+=v
            prices[key]=(low,high)
        x,y=prices[key]
        b=a+10
        l=max(0,3*a-h)
        r=max(0,3*b-h)
        den=(h-b)*(36000-2*b)
        cost=-((-1200*Q*r)//den)
        average=-((-60000*Q*(r*r-l*l))//(3*a*den))
        d=19080-(a-12000+30)
        boost=x+(y*(399*19080**2+d*d))//(399*d*d)
        return max(0,(x+y-cost)*1000//b,2000*boost//(a+b)-average)
    basic=safe=0
    for a,h in levels:
        full=h>=3*(a+10)
        if full or permit:
            basic+=at(a,h,h,full)
            safe+=at(a,h,max(h,peak),full)
    return basic,safe

def traces(rows,w,step):
    seen=set()
    counts=Counter()
    for order,row in enumerate(rows):
        r,j=row[:2]
        k=row[2:2+r]
        assert (r,j,k) not in seen
        seen.add((r,j,k))
        assert k==tuple(sorted(k)) and 120<=min(k) and sum(k)==1000-j
        net,num,den,d,permit,p,pp,B,C,L,summit,T,G,safe,prev,whole,x,y,f,carry,extra=row[2+r:]
        heights=[w[q] for q in k]
        assert net==sum(heights)-U-sum(max(0,a+b-U) for a,b in combinations(heights,2))>0
        vol={4:[0,1,4,1],5:[0,1,11,11,1]}[r][j]
        assert num==10**9*net*vol*r**r
        assert den==10**5*factorial(r-1)*prod(r*i+j for i in k)*prod(factorial(n) for n in Counter(k).values())
        direct,line,top,allowed,opts=options(k,j)
        assert (d,L,summit,permit)==(direct,line,top,allowed)
        assert C==max(0,credit(d))
        bb,tt,levels=inherited(k,d)
        assert (B,T)==(bb,tt)
        assert 0<=p<=pp and 0<=safe<=G
        strict=L>max(T,C)
        if not strict:assert safe==G
        force=k in ((120,245,280,354),(134,236,276,353),(120,259,281,339))
        if order%step==0 or force:
            g,s=gains(levels,opts,permit,top if strict else 0)
            assert (g,s)==(G,safe),(k,(g,s),(G,safe))
            counts['rates']+=1
        nominal=max(pp+B,C,L)
        assert prev==max(max(T,C)+G,L+safe)-max(T,C,L)
        assert whole==max(pp+B+G,C+G,T+G,L+safe)>=nominal+prev
        assert (x,y,f)==tuple(num*q//den for q in (nominal,prev,whole))
        assert carry==int(((num*nominal)%den+(num*prev)%den)>=den)
        assert extra==f-(x+y+carry)>=0
        if k==(120,245,280,354):
            assert heights==[90836,36977,3537,0] and net==3537
            assert (C,L,summit)==(349358614,1874976702,37176)
            print('Adjusted v17 example',k,heights,net,C,L,summit)
        if k==(134,236,276,353):
            assert L+safe==whole<L+G
            print('Winning chord control',k,'L,G,safe,new',L,G,safe,whole)
        counts['fused']+=1
        counts['need_safe']+=strict
        counts['protected_chord']+=L+G>whole
        counts['updated_region']+=pp>p
        counts['positive_price_increase']+=whole>nominal+prev
    print('Independent trace checks',dict(counts))

def compare(path,v18,v17,challenge):
    rows=read(path/'full.txt')
    data=read(path/'detail.txt')
    regional=read(v18/'mixedcheck/full.txt')
    terminal=read(v17/'prices/main.txt')
    assert len(rows)==710 and [r[:3] for r in rows]==sorted({r[:3] for r in rows})
    assert [r[:6] for r in rows]==regional
    assert [r[:7] for r in data]==terminal
    for a,b in zip(rows,data,strict=True):
        assert a[:4]==b[:4] and a[6]==b[6]
        _,_,_,n,old,new,previous,whole,carry,increase,missing=a
        assert 0<=old<=new and 0<=carry<=n and increase>=0 and missing==0
        assert whole==new+previous+carry+increase
        assert b[9]<=increase<=b[9]+n
    if challenge:
        assert challenge.read_bytes()==(path/'full.txt').read_bytes()
        print('Byte-exact row comparison',len(rows),sha256(challenge.read_bytes()).hexdigest())
    n,old,new,term,joint,carry,increase,missing=map(sum,zip(*(r[3:] for r in rows)))
    print('Profiles, original region, updated region, terminal, joint',n,old,new,term,joint)
    print('Regional change, recaptured saving, carry, net',new-old,increase,carry,joint-old-term)
    print('Section count with a strictly larger price',sum(row[12] for row in data))
    assert (n,old,new,term,joint)==(8650910,351565064050404,351620658892647,27779847309803,379669734450662)
    assert (carry,increase,missing)==(3315170,269224933042,0)
    assert joint-old-term==324823090455
    if (v18/'endpoint.txt').exists():
        grid=1348194736690930-1332381505530621
        a=int((v17/'endpoint.txt').read_text())
        b=int((v18/'endpoint.txt').read_text())
        assert a-grid-(joint-old-term)==b==3156024453624991470
        print('With the independently checked grid difference',grid,b)

def main():
    if not __debug__:raise SystemExit('Enable Python assertions')
    p=ArgumentParser(description=__doc__)
    p.add_argument('--folder',type=Path,default=HERE/'output')
    p.add_argument('--v17',type=Path,default=ROOT/'v17')
    p.add_argument('--v18',type=Path,default=ROOT/'v18')
    p.add_argument('--weights',type=Path,default=ROOT/'v9/weights.txt')
    p.add_argument('--challenge',type=Path,default=HERE.parent/'join/join.txt')
    p.add_argument('--stride',type=int,default=31)
    p.add_argument('--ledger-only',action='store_true')
    args=p.parse_args()
    assert args.stride>0
    compare(args.folder,args.v18,args.v17,args.challenge)
    if not args.ledger_only:
        traces(read(args.folder/'trace.txt'),weights(args.weights),args.stride)
    print('PASS')
if __name__=='__main__':main()

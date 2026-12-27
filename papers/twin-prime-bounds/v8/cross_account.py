"""Second ledger, independent of account.py. Uses common integer denominators."""
from pathlib import Path
home=Path(__file__).resolve().parent
base=home/'prior'
if base.exists():old=base/'prior'
else:base,old=home.parent/'v7',home.parent/'v6'
def lines(p):return (home/p).read_text().strip().splitlines()
def numbers(p):return [list(map(int,s.split())) for s in lines(p)]
def ceiling(x,d):return (x+d-1)//d
def check():
    D=int(lines('weights.txt')[0])
    assert D==100000
    W=[D]*200
    for line in lines('weights.txt')[1:]:
        k,y=map(int,line.split())
        for pos in range(k//5,len(W)):W[pos]=y
    def top(i,j):return 7*max(0,W[i]+W[j]-D)
    def rescale(i,j):
        z=7-sum(x>=r for r in [25,31,36,40] for x in (i,j))
        assert z>0 and 420%z==0
        return top(i,j)*(420//z)
    def table(key):
        data=lines(base/'grid'/(key+'.txt'))
        start=int(key=='C')
        return sum(v*top(i,j) for i,j,v in
                   (map(int,s.split()) for s in data[start:-1]))
    bounds=[list(map(int,r.split()[1:])) for r in lines('arb.txt')[:4]]
    assert sum(a for a,b in bounds[:3])<=bounds[-1][0] and sum(b for a,b in bounds[:3])>=bounds[-1][1]
    B=ceiling(bounds[-1][1],10**6)
    B+=int(lines('analytic/delay.txt')[-1].split()[-1])
    fourth=sum(top(i,j)*x//(7*D) for n,h,i,j,c,x in numbers('fourth/matrix.txt') if n==16000)
    C=ceiling(table('C'),D)
    ordinary=sum(table(k)//D for k in ['g4','g5','g6','g7','zero','inactive','wedge'])
    # Use signed totals in each pair block, without reconstructing individual prices.
    signed={}
    def add(a,b,v):
        key=(a//4,b//4)
        signed[key]=signed.get(key,0)+v
    take=set()
    prior={(a,b,c):val for a,b,c,val in numbers(base/'active/revised.txt')}
    for a,b,c,m,n,x,y,checks in numbers('active/gains.txt'):
        take.add((a,b,c))
        add(a,b,prior[a,b,c]+x+y)
    assert take==set(map(tuple,numbers(old/'third/selected.txt')))
    for a,b,c,val in numbers(old/'third/fine3200.txt'):
        if (a,b,c) not in take:add(a,b,val)
    # Invert the incidence relation from selected vertices to edge codes.
    charges=set()
    for a,b,c in take:
        for code in range(8):
            for x in range(a-(code>>2),a+1):
                for y in range(b-((code>>1)&1),b+1):
                    for z in range(c-(code&1),c+1):
                        charges.add(8*(100*(160*x+y)+z)+code)
    for depth in range(4,8):
        for row in numbers(old/f'third/edges{depth}.txt'):
            if len(row)!=2:continue
            code,val=row
            if code in charges:
                a,b=divmod(code//800,160)
                add(a,b,-val)
    active=sum(rescale(*k)*x for k,x in signed.items())//(D*420)
    head=sum(x*rescale(t//5,u//5)//(420*D) for n,t,u,count,x in numbers(base/'weighted/matrix.txt') if n==128000)
    short=sum(row[-1] for row in numbers('tails/fine.txt'))
    later=29683205924438*min(rescale(t,u) for t in range(40,50) for u in range(36))//(420*D)
    # Order of calculation differs from the main verifier.
    costs=lines('switch/result.log')
    num,den=map(int,lines('cross_mass.txt')[-1].split()[-1].split('/'))
    cap=int(costs[0].split()[5])
    rebates=sum(int(s.split()[-1]) for s in costs[1:])
    answer=B+C+1-ordinary-fourth-active-head-short-later+ceiling(num*cap*10**6-den*rebates,den)
    print('principal positive',B+C+1,'ordinary deductions',ordinary)
    print('other deductions',active,head,short,later,fourth)
    print('second upper numerator',answer)
    if (home/'endpoint.txt').exists():assert answer==numbers('endpoint.txt')[0][0]
    return answer
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    check()

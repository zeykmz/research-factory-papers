"""Integer ledger in 10^-18 units. Regenerate from raw files with verify.py."""
from pathlib import Path
from reprice import here,version
from fractions import Fraction

def rows(p):
    return [tuple(map(int,l.split())) for l in p.read_bytes().splitlines()]
def total(table,col):
    return sum(row[col] for row in table)
def grids():
    prior=version(15)
    (scale,),*w=rows(version(9)/'weights.txt')
    assert scale==100000 and w==rows(prior/'side/weights.txt')[1:]
    weights=[scale if i<24 else dict(w)[5*i] for i in range(50)]
    prices=[0,0,0]
    saved=0
    diff=[]
    for short,sizes in ((False,(4800,2000,1000,800)),(True,(1600,800,600))):
        added=0
        count=0
        for d,n in enumerate(sizes,5 if short else 4):
            file=('short' if short else 'grid')+str(d)+'.txt'
            path=here/'paired'/file
            assert path.read_bytes()==(here/'direct'/file).read_bytes()
            *data,foot=rows(path)
            *prev,last=rows(prior/'grids'/file)
            assert [r[:2] for r in data]==sorted({r[:2] for r in data})
            assert [(x,y,b) for x,y,a,b,c in prev]==[(x,y,a) for x,y,a,b,c in data if a]
            assert foot==(d,n,n//50,*map(sum,zip(*(r[2:] for r in data))))
            assert last[:3]==foot[:3]
            for x,y,a,b,c in data:
                assert 4<=y<=x<50 and b>0 and 0<=a<=b and 0<=c<=b-a
                m=7*max(0,weights[x]+weights[y]-scale)
                assert m>=0
                added+=m*c
                if not short:
                    prices[0]+=m*a
                    prices[1]+=m*b
                    prices[2]+=m*(b-a-c)
                else:assert a+c==b and x<40
            for i,j,a,b,c in prev:
                saved+=7*max(0,weights[i]+weights[j]-scale)*(b if short else c)
            count+=len(data)
        print('Short' if short else 'Ordinary','rows, eligible increase over 100000',count,added)
        diff.append(added)
    assert prices[1]-prices[0]==diff[0]+prices[2] and prices[2]>0
    before,=(Fraction(l.split()[-2]) for l in (version(14)/'account.txt').read_text().splitlines() if l.startswith('New density change '))
    num=before*scale+saved
    assert num==133238150553062137016
    revised=num+sum(diff)
    delta=revised//scale-num//scale
    short_delta=prices[1]//scale-prices[0]//scale
    print('Ordinary overlap excluded over 100000',prices[2])
    print('Old and new joint numerators, denominator 100000',num,revised)
    print('Extended and separate grid deductions',delta,short_delta)
    assert delta==15813231160309 and short_delta==15039786861876
    return delta,short_delta

def check_rows(a):
    assert len(a)==710 and [r[:3] for r in a]==sorted({r[:3] for r in a})
    assert all(r in (4,5) and 1<=j<r and 120<=k<250 and k*r+j<=1000 and p>0 for r,j,k,p,*_ in a)
    assert total(a,3)==8650910
    return a

def profiles():
    old=check_rows(rows(version(16)/'brief/first.txt'))
    new=check_rows(rows(here/'window/full.txt'))
    assert new==rows(here/'windowcheck/independent.txt')
    for a,b in zip(old,new,strict=True):
        assert a[:4]==b[:4] and a[5:7]==b[5:7]
        assert 0<=a[4]<=b[4]<=a[3] and 0<=a[-1]<=b[-1]
    single=total(new,-1)-total(old,-1)
    print('Separate extraction, old, new and increase',total(old,-1),total(new,-1),single)
    assert single==260340224738149
    updated=check_rows(rows(here/'mixed/output.txt'))
    assert updated==rows(here/'mixedcheck/full.txt')
    combined=check_rows(rows(here/'join/join.txt'))
    terminal=check_rows(rows(version(17)/'prices/main.txt'))
    for u,s,v,w in zip(updated,combined,terminal,new,strict=True):
        assert u==s[:6] and u[:4]==v[:4]==w[:4]
        r,j,k,n,x,y,g,t,a,b,h=s
        assert 0<=x<=y and g==v[-1]>=0 and t==y+g+a+b
        assert 0<=a<=n and b>=0 and 0<=h<=n
    oldsum=0
    for line in (version(13)/'switch/result.txt').read_text().splitlines()[1:]:
        r,count,*_,pay=map(int,line.split())
        sub=[s for s in updated if s[0]==r]
        assert (total(sub,3),total(sub,4))==(count,pay)
        oldsum+=pay
    assert oldsum==351565064050404
    update,previous,combinedtotal,rounding,extra=(total(combined,i) for i in range(5,10))
    assert previous==27779847309803
    change=combinedtotal-previous-oldsum
    assert change==update-oldsum+extra+rounding
    print('Mixed first credit, old and new',oldsum,update)
    print('Old terminal credit and new joint credit',previous,combinedtotal)
    print('Repricing, same-section comparison, rounding',update-oldsum,extra,rounding)
    print('Extended product deduction',change)
    return change,single

def main():
    if not __debug__:raise SystemExit('Enable assertions')
    base=int((version(17)/'endpoint.txt').read_text())
    light=int((version(16)/'reduced.txt').read_text().split()[-1])
    assert (base,light)==(3156040591679242234,3159624045825177364)
    pg,sg=grids()
    pp,sp=profiles()
    a,b=base-pg-pp,light-sg-sp
    print('Extended input, decrease, result',base,base-a,a)
    print('Separate input, decrease, result',light,light-b,b)
    assert a==3156024453624991470 and b==3159348665813577339
    return a,b

if __name__=='__main__':main()

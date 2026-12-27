"""Remove the v7 third-coordinate strip from the v8 ledger at the actual cutoff."""
from collections import Counter
from fractions import Fraction
from pathlib import Path

here=Path(__file__).resolve().parent
root=here.parent
if not (root/'weights.txt').is_file():
    root=root.parent/'v9'    # Also allow a standalone audit beside the releases.
v8=root/'prior' if (root/'prior').is_dir() else root.parent/'v8'
v7=v8/'prior' if (v8/'prior').is_dir() else root.parent/'v7'
v6=v7/'prior' if (v7/'prior').is_dir() else root.parent/'v6'
cases={'C':(3,8000,2),'g4':(4,4800,96),'g5':(5,2000,40),
       'g6':(6,1000,20),'g7':(7,800,16)}

def read(path):
    return [tuple(map(int,t.split())) for t in path.read_text().splitlines()]

def rows(path,key):
    a=(path/(key+'.txt')).read_text().splitlines()
    if key=='C':
        assert a.pop(0)=='F(12)-f(12) upper x 1e13 = 22'
    *data,foot=[tuple(map(int,l.split())) for l in a]
    assert foot[:3]==cases[key] and foot[3]==sum(z for i,j,z in data)
    p={(i,j):z for i,j,z in data}
    assert len(p)==len(data) and all(z>0 for z in p.values())
    return p

def check():
    if not __debug__:raise RuntimeError('Enable assertions')
    w=read(root/'weights.txt')
    assert w[:27]==read(v8/'weights.txt')[:27] and w[0]==(100000,)
    d=w[0][0]
    assert [i for i,h in w[1:27]]==list(range(120,250,5))
    def weight(i): return d if i<24 else w[i-23][1]
    def factor(i,j):
        assert 0<=j<=i<50
        return Fraction(7*max(0,weight(i)+weight(j)-d),d)
    def weighted(a):
        return sum(factor(i,j)*z for (i,j),z in a.items())

    previous=(v8/'account.txt').read_text().splitlines()
    net=Fraction(0)
    for key,hdr in cases.items():
        part=rows(here,key)
        whole=rows(v7/'grid',key)
        assert hdr[1]%200==0
        for i,j in part:
            assert 24<=j<=i<29 and part[i,j]<=whole[i,j]
        old=weighted(whole)
        amount=-(-old//1) if key=='C' else old//1
        line,=[s for s in previous if s.startswith(key+' rows ')]
        assert amount==int(line.split()[-1])
        x=weighted(part)
        net+=x if key=='C' else -x
        print(key,len(part),'weighted strip',x)

    # The withdrawn cells touch only selected cubes, all below this strip.
    v6dir=v6/'third'
    selected=read(v6dir/'selected.txt')
    assert len(set(selected))==len(selected)==3490 and max(k for i,j,k in selected)==83
    assert {row[:3] for row in read(v8/'active'/'revised.txt')}==set(selected)
    fine=[r for r in read(v6dir/'fine3200.txt') if r[2]>=96]
    assert len(fine)==39 and all(96<=k<100 for i,j,k,z in fine)
    folded=Counter()
    for i,j,k,z in fine:folded[i//4,j//4]+=z
    pairs=Counter()
    for i,j,k,z in read(v6dir/'cells3200.txt'):
        if k>=24:
            assert k==24
            pairs[i,j]+=z
    assert folded==pairs and all(24<=j<=i<29 for i,j in pairs)
    fifth=sum(factor(i,j)*z/(7-(i>=25)-(j>=25)) for (i,j),z in pairs.items())
    print('extra fifth',len(fine),'weighted strip',fifth)
    net-=fifth
    print('net strip',net)
    assert net>0
    print('deduction at 10^18',net//1)
    return net//1
if __name__=='__main__':check()

from collections import Counter,defaultdict
from check import read,root
from itertools import product
from closure import choose
def parent(k):return tuple(i//4 for i in k)
def grouped(table):
    out=Counter()
    for k,v in table.items():out[parent(k)]+=v
    return out
def load_edges(d,blocks,g):
    raw={};seen=set();costs=Counter();check=Counter()
    for row in (root/f'edges{d}.txt').read_text().splitlines():
        pair=list(map(int,row.split()))
        if len(pair)==4:
            i,j,k,x=pair
            assert (i,j,k) not in raw and x>=0
            raw[i,j,k]=x
            continue
        code,x=pair
        assert code not in seen and x>0
        seen.add(code)
        key,bits=divmod(code,8)
        ij,k=divmod(key,100)
        i,j=divmod(ij,160)
        assert 0<=k<=j<=i<160 and k<100 and (d in (5,6) or not bits)
        group=tuple((a,b,c) for a,b,c in product(*[range(t,t+1+int(bool(bits&y)))
                     for t,y in zip((i,j,k),(4,2,1))]) if a>=b>=c)
        block=parent((i,j,k))
        assert group and all(parent(t)==block for t in group)
        check[block]+=x
        costs[group]+=x
    assert raw.keys()==blocks.keys() and sum(raw.values())==g
    assert check==Counter(raw)
    return costs
def calc(details=False,write=False):
    a=read('active16000.txt')
    blocks=read('blocks.txt')
    assert len(a)==19937 and len(blocks)==473 and grouped(a)==blocks
    assert all(128<=i<160 and 80<=j<=i and 28<=k<min(j+1,88) and v>0 for (i,j,k),v in a.items())
    cost=Counter()
    for d,g in [(4,5473142574173439),(5,2385986975023039),(6,206426030737005),(7,90790871413495)]:
        cost.update(load_edges(d,blocks,g))
    extra=Counter()
    for n in (1600,3200):
        f=read(f'fine{n}.txt')
        assert all(0<=k<=j<=i<160 and k<100 and v>0 for (i,j,k),v in f.items())
        assert grouped(f)==read(f'cells{n}.txt')
        extra |= Counter(f)

    rewards=defaultdict(dict)
    prices=defaultdict(dict)
    for k,v in a.items():rewards[parent(k)][k]=v-extra[k]
    for group,v in cost.items():prices[parent(group[0])][group]=v
    selected=set()
    for b in blocks:selected.update(choose(rewards[b],prices[b]))
    serial=''.join(f'{i} {j} {k}\n' for i,j,k in sorted(selected))
    if write:(root/'selected.txt').write_text(serial)
    else:assert serial==(root/'selected.txt').read_text()
    direct=sum(a[k] for k in selected)
    lost=sum(v for group,v in cost.items() if not selected.isdisjoint(group))
    fifth=sum(v for k,v in extra.items() if k not in selected)
    total=fifth+direct-lost
    assert total>126908815148836
    if details:print('base fifth',sum(extra.values()),'selected',len(selected),'active',direct,
                     'debited',lost,'retained fifth',fifth,'net',total)
    return total
if __name__=='__main__':print(calc(True))

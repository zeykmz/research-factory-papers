"""Integer ledger replacing only the ordinary and short v15 cells.

Run with python3 -B ledger.py [--previous-v15 PATH] [--coarse] [--compare PATH].
Inputs are read only. Assertions are required.
"""
from argparse import ArgumentParser
from fractions import Fraction
from math import floor
from pathlib import Path
from validate import read,verify,table

HERE=Path(__file__).resolve().parent
ORDINARY={4:4800,5:2000,6:1000,7:800}
SHORT={5:1600,6:800,7:600}
SCALE=100000

def past(previous,v):
    nested=previous.joinpath(*(['prior']*(15-v)))
    return nested if nested.is_dir() else previous.parent/f'v{v}'

def side_total(previous):
    # Only v15 production denominators. Trial files use the same stem.
    side=0
    for d,n in enumerate((4000,2200,1600,1200,1000,1000,800,800),4):
        rows=read(previous/'side'/f't{d}-{n}.txt')
        assert all(c>=0 for i,j,c in rows)
        assert [(i,j) for i,j,c in rows]==sorted({(i,j) for i,j,c in rows})
        side+=sum(c for i,j,c in rows)
    assert side==26315050899287
    return side

def ledger(previous,coarse,compare):
    selected=past(previous,6)/'third'/'selected.txt'
    cubes=read(selected)
    assert len(set(cubes))==len(cubes)==3490
    weights=past(previous,9)/'weights.txt'
    assert weights.read_bytes()==(previous/'side'/'weights.txt').read_bytes()
    (unit,),*values=read(weights)
    assert unit==SCALE and len(dict(values))==len(values)
    W={i:unit if i<24 else dict(values)[5*i] for i in range(4,50)}
    def prices(rows):
        total=[0,0,0]
        for i,j,old,new,add in rows:
            m=7*max(W[i]+W[j]-unit,0)
            for l,p in enumerate((old,new,add)):
                total[l]+=m*p
        return tuple(total)

    print('Unrounded numerators, denominator',unit,'in 1e-18 units')
    records=[]
    for short in (False,True):
        if coarse:
            flag='small' if short else 'test'
            cases={k:200 for k in ORDINARY}
        else:
            flag='short' if short else 'grid'
            cases=SHORT if short else ORDINARY
        oldsum=newsum=prioradd=valid=0
        lines=0
        for d,n in cases.items():
            file=f'{flag}{d}.txt'
            old=previous/'grids'/file
            new=HERE/file
            verify(old,new,selected)
            source,meta=table(old)
            data,_=table(new)
            if compare is not None:
                assert new.read_bytes()==(compare/file).read_bytes(),file
            assert meta==(d,n,n//50)
            _,prior,extra=prices(source)
            a,b,c=prices(data)
            assert prior==a and 0<=c<=b-a
            if short:assert c==b-a
            print(flag,d,n,len(data),'old',a,'new',b,'added',c,'excluded',b-a-c)
            lines+=len(data)
            prioradd+=extra
            oldsum+=a
            newsum+=b
            valid+=c
        print(flag,'rows',lines,'old',oldsum,'new',newsum,'added',valid,'excluded',newsum-oldsum-valid)
        records.append((oldsum,newsum,prioradd,valid))

    (old,new,v15_add,delta),(short_old,short_new,_,short_delta)=records
    assert 0<delta<=new-old and 0<short_delta==short_new-short_old
    if coarse:
        assert delta==7927093573939735482
        print('N=200 is a test only')
        return

    assert old==3067931415507531614083
    assert v15_add==6357763382935255214 and short_old==12400053667179043943
    prev14=past(previous,14)
    earlier_log=(prev14/'account.txt').read_text().splitlines()
    U=Fraction(next(x.split()[-2] for x in earlier_log if x.startswith('New density change ')))
    assert U*unit==114480333502947837859
    prior=U+Fraction(v15_add+short_old,unit)
    current=U+Fraction(v15_add+delta+short_new,unit)
    assert floor(prior)==1332381505530621 and current>prior
    old15=int((previous/'endpoint.txt').read_text())
    old14=int((prev14/'endpoint.txt').read_text())
    side=side_total(previous)
    assert old15==old14+floor(U)-floor(prior)-side==3156082527322025954
    result=old15+floor(prior)-floor(current)
    assert result==old14+floor(U)-floor(current)-side
    print('Old and new joint numerators',prior*unit,current*unit)
    print('Old and new joint floors',floor(prior),floor(current))
    print('Old, decrease, extended result for these grids',old15,old15-result,result)

    earlier_reduced=int((previous/'reduced.txt').read_text().split()[-1])
    start=3192793240744559534
    assert earlier_reduced==start-side-old//unit==3162087611538584931
    reduced=earlier_reduced+old//unit-new//unit
    assert result<reduced<earlier_reduced
    print('Old, decrease, ordinary-only reduced result',earlier_reduced,earlier_reduced-reduced,reduced)
    print('PASS')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    default=HERE.parent/'prior/prior/prior'
    if not default.is_dir():default=HERE.parent.parent/'v15'
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--previous-v15',type=Path,default=default)
    parser.add_argument('--compare',type=Path,help='directory of independent raw tables')
    parser.add_argument('--coarse',action='store_true',help='test the N=200 tables, no production charge')
    args=parser.parse_args()
    ledger(args.previous_v15,args.coarse,args.compare)

"""Assemble the endpoint and compare the old objective with two lower sums."""
from dual import here,v9,D,rows,verify as ceiling
from integral.verify import ledger
from mass.verify import read_coefficients,verify as evaluate
from io import StringIO
from contextlib import redirect_stdout
v10=here/'prior' if (here/'prior').is_dir() else here.parent/'v10'

def calculate():
    if not __debug__:raise SystemExit('Assertions required')
    coeff=here/'coefficients.txt'
    h=read_coefficients(coeff)
    assert len(h)==438 and all(0<x<=D for x in h.values())
    old=ceiling()
    gain,upper=ledger(coeff)
    assert upper-gain==1
    results=[]
    for t in (False,True):
        out=StringIO()
        with redirect_stdout(out):cost,mass=evaluate(h,v9/'weights.txt',ratio=t)
        assert out.getvalue()==(here/'mass'/('ratio.txt' if t else 'payment.txt')).read_text()
        assert set(mass)=={5,6,7,8}
        results.append(cost)
    before,now=results
    print('ordered integral bounds',gain,upper)
    print('payment before and after density correction',before,now)
    print('old model ceiling',old)
    assert gain-before<old<gain-now
    for n in (5000,20000,60000):
        records=rows(here/'secant'/f's{n}.txt')
        pairs={(i,j,k):x for i,j,k,a,x in records}
        assert len(records)==len(pairs)
        grid=sum(x*pairs.get(t,0) for t,x in h.items())//D
        assert old<grid-now<gain-now
        print('grid',n,'gross, net, over old ceiling',grid,grid-now,grid-now-old)
    new=gain-now
    print('net triple deduction, separation',new,new-old)
    prior=rows(v10/'endpoint.txt')[0][0]
    previous=int((v9/'triple/result.txt').read_text().split()[-1])
    assert prior==3157467306812154816 and previous==31346427829518
    total=prior+previous-new
    print('v10, restored, decrease',prior,previous,new-previous)
    print('upper coefficient',str(total)[0]+'.'+str(total)[1:])
    return total
if __name__=='__main__':calculate()

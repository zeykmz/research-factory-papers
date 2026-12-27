"""Two distinct proofs of upper estimates. Units throughout are 10^-18."""
from pathlib import Path
from io import StringIO
from contextlib import redirect_stdout
from fractions import Fraction
from density.verify import ledger as grids,version
from switch.verify import ledger as switched
from short.verify import ledger as point
from hashlib import sha256

here=Path(__file__).resolve().parent
def checked(fn,dest,*args):
    s=StringIO()
    with redirect_stdout(s):value=fn(*args)
    assert s.getvalue()==(here/dest).read_text(),dest
    return value
def integer(p):
    a,=(p.read_text().split())
    return int(a)
def fixed(x):return f'{x//10**18}.{x%10**18:018d}'

def calculate():
    if not __debug__:raise SystemExit('Enable assertions')
    v9,v11=version(9),version(11)
    assert sha256((here/'short/weights.txt').read_bytes()).digest()==sha256((v9/'weights.txt').read_bytes()).digest()
    short=checked(point,'short/ledger.txt')
    print('separate pointwise proof',fixed(short))
    # The old switch was included in v9, then retained in v10 and v11.
    start=integer(v11/'endpoint.txt')
    assert start==3157460738656992458
    old=int((v9/'bonus/ledger.txt').read_text().splitlines()[-1].split()[-1])
    assert old==90561708500619157
    replacement=checked(switched,'switch/ledger.txt',v9)
    assert replacement==90547247307757625<old
    print('v11, switched earlier, revised, saving',start,old,replacement,old-replacement)
    g=checked(grids,'density/ledger.txt')
    assert 0<g<10**16
    print('additional grid deduction',g)
    result=(start-old)+replacement-g
    # Reverse the old charge, keep v10 and v11 improvements exactly once.
    orig=integer(v9/'endpoint.txt')
    v10=version(10)
    change=int(next(t for t in (v10/'account.txt').read_text().splitlines() if t.startswith('v9, difference')).split()[-2])
    triple=int(next(t for t in (v11/'account.txt').read_text().splitlines() if t.startswith('v10, restored')).split()[-1])
    assert orig-change==integer(v10/'endpoint.txt')==start+triple
    assert orig-old+replacement-change-triple-g==result
    assert result<start<short<3176883000000000000<3202540000000000000
    print('net decrease',fixed(start-result))
    print('upper coefficient',fixed(result))
    return result

if __name__=='__main__':calculate()

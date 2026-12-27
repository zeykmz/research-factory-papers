"""Direct price of a witness. Does not import a solver or the optimization code."""
from itertools import product
from pathlib import Path
here=Path(__file__).resolve().parent
def rows(name):
    return [tuple(map(int,line.split())) for line in (here/name).read_text().splitlines()]
def test():
    selected=set(rows("selected.txt"))
    assert len(selected)==1897
    gain=sum(v for *k,v in rows("cells16000.txt") if tuple(k) in selected)
    other=0
    for *k,v in rows("../fifth/fine3200.txt"):
        if tuple(k) not in selected:other+=v
    debit=0
    for d in (4,5,6,7):
        subtotal=0
        for pair in rows(f"edges{d}.txt"):
            if len(pair)==4:continue
            e,loss=pair
            c=e//8%100;b=e//800%160;a=e//128000
            # test every touched block using the high and low endpoint indices
            if any(k in selected for k in product((a,a+(e//4%2)),(b,b+(e//2%2)),(c,c+e%2))):
                subtotal+=loss
        debit+=subtotal
        print('withdrawn',d,subtotal)
    print('chosen direct',gain,'lost',debit,'new fifth',other)
    assert (gain,debit,other)==(262764613349702,208486622198795,48935406545376)
    return gain-debit+other
if __name__=='__main__':print(test())

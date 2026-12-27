"""Global ledger and separate four-factor calculation. Units are 10^-18."""
from pathlib import Path
import sys,subprocess as sp
here=Path(__file__).resolve().parent
older=here/'prior' if (here/'prior').is_dir() else here.parent/'v16'
def step():
    old=int((older/'endpoint.txt').read_text())
    rows=(here/'prices/full.txt').read_bytes()
    assert rows==(older/'end/terminal.txt').read_bytes()
    updated=(here/'prices/main.txt').read_bytes()
    assert updated==(here/'prices/relaxed.txt').read_bytes()
    def decode(data):
        a=[tuple(map(int,r.split())) for r in data.splitlines()]
        assert len(a)==710 and sorted(set(r[:3] for r in a))==[r[:3] for r in a]
        for r,j,k,c,p,i,h in a:
            assert r in (4,5) and j in range(1,r) and 120<=k<250 and r*k<=1000-j
            assert 0<=p<=c and c>0 and 0<=i<=h
        return a
    x,y=decode(rows),decode(updated)
    for a,b in zip(x,y,strict=True):
        assert a[:4]==b[:4] and all(i<=j for i,j in zip(a[4:],b[4:]))
    sub=lambda l:[sum(row[p] for row in l) for p in (3,4,5,6)]
    print('Previous amount',old)
    print('Previous profiles, paid, active and full',*sub(x))
    print('Updated profiles, paid, active and full',*sub(y))
    credit=sub(y)[-1]-sub(x)[-1]
    print('Net decrease and result',credit,old-credit)
    assert old-credit==3156040591679242234
    return old-credit
def independent():
    lines=sp.check_output([sys.executable,'-B',here/'four/isolated.py'],cwd=here)
    print(lines.decode(),end='')
    return int(lines.split()[-1])
if __name__=='__main__':
    if not __debug__:sys.exit('Enable assertions')
    a=step()
    b=independent()
    assert a<b

"""Check the small TWIN30_TEST build against a full ordinary integer sieve."""
from math import isqrt
from pathlib import Path
import sys

A=10**11
N=2**20
M=A//30+1
rows=Path(sys.argv[1]).read_text().strip().splitlines()
if len(rows)!=2:
    raise ValueError('need blocks 0 and 1')
for i,row in enumerate(sorted(rows)):
    b,lo,hi,expected=map(int,row.split())
    if (b,lo,hi)!=(i,30*(M+i*N)-1,30*(M+(i+1)*N-1)+1):
        raise ValueError('cuts disagree')
    n=hi-lo+1
    flag=bytearray(b'\1')*n
    top=isqrt(hi)
    sieve=bytearray(b'\1')*(top+1)
    for p in range(2,top+1):
        if sieve[p]:
            if p*p<=top:
                sieve[p*p::p]=bytes((top-p*p)//p+1)
            j=(-lo)%p
            flag[j::p]=bytes((n-1-j)//p+1)
    observed=sum(flag[j]&flag[j+2] for j in range(0,n,30))
    if expected!=observed:
        raise ValueError((expected,observed))
    print('PASS',b,lo,hi,observed)

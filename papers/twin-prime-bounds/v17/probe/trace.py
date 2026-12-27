"""N=200 independent all-cell calculation and one-thread C++ comparison."""
from pathlib import Path
from array import array
from collections import Counter
from math import factorial, prod
from hashlib import sha256
from tempfile import TemporaryDirectory
from subprocess import run
import os

if not __debug__: raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
root=here.parents[1]
src=here.parent/'four/direct.cpp'
alt=here.parent/'prior'
older=alt if alt.is_dir() else root/'v16'
compact=alt/'prior/prior/compact' if alt.is_dir() else root/'v14/compact'
weights=compact/'base/weights.txt'
M,Q,N,R=200000,10**12,200,2**30
for path in (src,here.parent/'four/proof.md',weights,older/'brief/first.txt'):
    print(sha256(path.read_bytes()).hexdigest(),path.name)

def cpp():
    # Build twice. The second binary emits differences of actual C++ totals
    # by individual cells. The ordinary executable is never edited in place.
    code=src.read_text()
    def inject(token,addon):
        nonlocal code
        assert code.count(token)==1,token
        code=code.replace(token,token+'\n'+addon)
    inject('using Z=__int128;', '''void emit(int kind,int t,int u,int v,int z,int x,int y,int w,I q,Z credit){
      cout<<"@"<<kind<<" "<<t<<" "<<u<<" "<<v<<" "<<z<<" "<<x<<" "<<y<<" "<<w<<" "<<q<<" ";
      char s[64];int pos=64; do{s[--pos]='0'+int(credit%10);credit/=10;}while(credit);
      cout.write(s+pos,64-pos);cout<<"\\n";
    }''')
    inject('auto [P,A,V]=candidates(t,u,v);','emit(0,t,u,v,0,P,A,V,g,0);')
    inject('I q=diff(P,V,t+u,v,false);','Z saved=inactive;')
    inject('assert(inactive<Z(1)<<121);','emit(3,t,u,v,0,P,A,V,q,inactive-saved);')
    inject('I q=diff(P,K,s,z,true);','Z saved=active;')
    inject('assert(active<Z(1)<<121);}','emit(4,t,u,v,z,P,A,K,q,active-saved);')
    if N>200:
        code=code.replace('emit(0,t,u,v,0,P,A,V,g,0);','').replace('emit(4,t,u,v,z,P,A,K,q,active-saved);','')
    with TemporaryDirectory() as d:
        d=Path(d)
        extra=d/'audit.cpp'
        extra.write_text(code)
        exe=d/'count'
        results=[]
        for path in (src,extra):
            run(['g++','-O2','-std=c++17','-fsanitize=undefined','-fno-sanitize-recover=all',str(path),'-o',str(exe)],check=True)
            results.append(run([str(exe),str(weights),str(N)],env=dict(os.environ,OMP_NUM_THREADS='1'),capture_output=True,check=True))
        a,b=results
    assert a.stderr==b.stderr
    ledger,trace=[],[]
    for row in b.stdout.splitlines(keepends=True):
        (trace if row.startswith(b'@') else ledger).append(row)
    assert a.stdout==b''.join(ledger)
    print('Raw C++ trace rows, sha256',len(trace),sha256(b''.join(trace)).hexdigest())
    return a,iter(trace)

def tables():
    # Compute each composite trapezoid by doubled partial sum minus endpoints.
    upper=array('Q',[0])*(12*M+1)
    lower=array('Q',[0])*(12*M+1)
    U=L=0
    for i in range(M,12*M+1):
        k=i-M
        U+=2*upper[k]
        L+=2*lower[k]
        upper[i]=(4*M*Q+L-lower[k])//(2*i)
        if i>2*M: lower[i]=(U-upper[M]-upper[k])//(2*i)
    assert max(upper)==2*Q and max(lower)<Q
    return upper,lower

# Enumerate every subset once. Positions after the last selected position
# remain in the ordinary square tests, outside the complement index.
def selections(prefix):
    for mask in range(1,1<<len(prefix)):
        first=0
        complement=0
        m=0
        for p in range(mask.bit_length()):
            if mask>>p&1: first+=prefix[p]
            else:
                m=max(m,complement+2*(prefix[p]+1))
                complement+=prefix[p]+1
        D=min(4*(N+first),8*N-12*(first+mask.bit_count()),8*(N-m))
        yield mask,D

def T(a):return min(4*(N+a),8*N-12*a)
def old(t,u,k):
    S=t+u+k
    best=max(T(t),T(t+u),T(S),min(5*N-3*k,8*(N-2*u)))
    for a,b in ((t+k,u),(u+k,t)):
        if 8*(a+2*b)<T(a):best=max(best,T(a))
    return best

def parent(t,u,k):
    # Multiples of 200 have an integral two-arm intersection.
    p=min(5*N-3*k,8*(N-2*u))
    for a,b,m in [(t,t+1,0),(t+u,t+u+2,0),(t+u+k,t+u+k+3,0),(t+k,t+k+2,2*u),(u+k,u+k+2,2*t)]:
        if m and 8*(a+m)>=T(a):continue
        p=max(p,min(max(map(T,range(a,b+1))),8*(N-m)))
    return p

def payment(g,left,r,threshold,level,baseline):
    child=len(left)==3
    top=8*(sum(left)+r)
    if child:
        i=max(M, -((top-baseline)*M//(8*r)))
        j=min(12*M,i+max(0,level-baseline)*M//(8*(r+1)))
        q=max(0,F[i]-F[j]-50) if i<12*M else 0
    else:
        i=2*M
        j=min(12*M,i+max(0,level-threshold)*M//(8*(r+1)))
        q=max(0,f[j]-f[i]-50)
    den=r*(r+1)*prod(2*x+1 for x in left)*prod(map(factorial,Counter(left).values()))
    credit=R*10*g*N*2**len(left)*q//den
    return q,credit

raw,trace=cpp()
F,f=tables()
def compare(kind,*args):
    target=[kind,*args]
    got=list(map(int,next(trace)[1:].split()))
    assert target==got,(target,got)
    counts['trace '+str(kind)]+=1

W=[(0,100000)]+[tuple(map(int,s.split())) for s in weights.read_text().splitlines()[1:]]
def height(i):
    values={next(w for k,w in reversed(W) if k<=j) for j in range(5*i,5*i+5)}
    assert len(values)==1
    return values.pop()

counts=Counter()
rows=[]
for t in range(1,50):
    for u in range(1,t+1):
        g=height(t)+height(u)-100000
        if g<=0:continue
        active=inactive=0
        for k in range(1,min(u,23)+1):
            P=parent(t,u,k)
            A=old(t+1,u+1,k+1)
            V=max(v for m,v in selections((t,u,k)) if m not in (1,3,7))
            compare(0,t,u,k,0,P,A,V,g,0)
            h=8*(t+u+3*k)
            for mask in range(8):
                a,b,c=(t+(mask&1),u+(mask>>1&1),k+(mask>>2&1))
                if a<b or b<c:continue
                assert old(a,b,c)<=P
                assert old(a,b,c)-8*(a+b+3*c)>=A-h-40
            if h>=P and u>k:
                q,gain=payment(g,(t,u),k,h+40,V,P)
                compare(3,t,u,k,0,P,A,V,q,gain)
                inactive+=gain
                counts['third paid']+=gain>0
                if gain: assert V>h+40
            if A<=h+40:continue
            assert P>h
            for l in range(1,k): # before any pruning by the upper argument
                counts['all fourth']+=1
                items=list(selections((t,u,k,l)))
                K=max(val for m,val in items if m not in (1,3,7))
                assert max(val for m,val in items if m in (1,3,7))<=P
                q,gain=payment(g,(t,u,k),l,0,K,P)
                if P<5*N and 104*l>P-8*(t+u+k):
                    compare(4,t,u,k,l,P,A,K,q,gain)
                else:
                    counts['omitted fourth']+=1
                    assert q==gain==0
                if gain: assert K>P and 8*(t+u+k+3+2*(l+1))<A
                active+=gain
                counts['fourth paid']+=gain>0
        if active//R or inactive//R: rows.append((t,u,active//R,inactive//R))
assert next(trace,None) is None
text=''.join(' '.join(map(str,x))+'\n' for x in rows)
assert text.encode()==raw.stdout
assert (here/'rows.txt').read_text()==text
four=sum(c for _,_,c,d in rows)
three=sum(d for _,_,c,d in rows)
assert [N,four,three,four+three]==list(map(int,raw.stderr.split()))
for key in sorted(counts): print(key,counts[key])
print('rows, active, inactive, total:',len(rows),four,three,four+three)
S=sum(int(r.split()[-1]) for r in (older/'brief/first.txt').read_text().splitlines())
B,C,mass=3049112845227181922,49915822729226402,93766215481725695
assert S==2463565713407567
print('after switched saving, before this deduction:',B+C+mass+1-S)
print('N=200 with switched saving:',B+C+mass+1-S-four-three)

# The 200-grid inactive payments are all zero. Exercise the complete
# inactive part at N=400 so a second branch has a nonzero numerical test.
N=400
counts=Counter()
raw,trace=cpp()
total=0
first=None
cpp_rows={(i,j):inactive for i,j,_,inactive in [map(int,r.split()) for r in raw.stdout.splitlines()]}
for i in range(1,50):
    for j in range(1,i+1):
        g=height(i)+height(j)-100000
        if g<=0:continue
        inactive=0
        for t in (2*i,2*i+1):
            for u in range(2*j,min(t+1,2*j+2)):
                for k in range(2,min(u,48)):
                    h=8*(t+u+3*k)
                    P=parent(t,u,k)
                    if P>h:continue
                    A=old(t+1,u+1,k+1)
                    V=max(v for m,v in selections((t,u,k)) if m not in (1,3,7))
                    q,gain=payment(g,(t,u),k,h+40,V,P)
                    compare(3,t,u,k,0,P,A,V,q,gain)
                    inactive+=gain
                    counts['N=400 third paid']+=gain>0
                    if gain:
                        assert V>h+40 and A<h+40
                        first=first or (t,u,k,P,A,V,h,g,q,gain)
        assert inactive//R==cpp_rows.get((i,j),0)
        total+=inactive//R
assert next(trace,None) is None
assert total==sum(cpp_rows.values())==int(raw.stderr.split()[2]) and first
print('N=400 inactive rows, paid, total:',counts['trace 3'],counts['N=400 third paid'],total)
print('N=400 first t,u,k,P,A,V,h,g,q,floor:',*first)

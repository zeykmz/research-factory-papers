"""Reconstruct the 200-grid payments of lift.cpp. Python 3.11+, GCC, OpenMP, UBSan."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from importlib.util import spec_from_file_location, module_from_spec
from math import factorial, isqrt, prod
from pathlib import Path
import os
import subprocess
import tempfile

N, R0, Q = 200, 10**8, 10**13

def ceil(a,b):
    return -(-a//b)

def load_v15(root):
    spec = spec_from_file_location('exact_v15',root/'exact'/'replay.py')
    mod = module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert (mod.N,mod.Q,mod.R0)==(N,Q,R0)
    return mod

def instrument(raw):
    target = 'ans.paid+=I(next);'
    assert raw.count(target)==1
    return raw.replace(target, r'''
        if(max(opt,next)>0){
            for(int i=0;i<K;i++) cerr<<states[1<<i].sum<<" ";
            cerr<<r<<" "<<parent.minimum<<" "<<parent.corner<<" "<<basic<<" "
                <<diff<<" "<<alt<<" "<<alt2<<" "<<I(next)<<" "<<I(max(opt,next))<<"\n";
        }
        ans.paid+=I(next);
    ''')

def witnesses(ref,k):
    top = tuple(i+1 for i in k)
    values = [min(5*N-3*top[2],8*N-16*top[1])]
    def add(chosen,other=None):
        a = sum(k[i] for i in chosen)
        b = a+len(chosen)
        if other is None or ref.admissible(b,top,other):
            values.append(min(ref.T(a),ref.T(b)))
    for i in (1,2,3):
        add(tuple(range(i)))
    add((0,2),(1,))
    add((1,2),(0,))
    for i in range(4,len(k)+1):
        for chosen,other in ref.masks(i):
            add(chosen,other)
    lo,corner = max(values), ref.full(top)
    assert corner-4*len(k)<=lo<=min(corner,ref.full(k))<5*N
    return lo,corner

@cache
def product_floor(terms):
    ratio = R0
    for k in terms:
        d = 2*k+1
        ratio = ratio*(d+1)*(3*d*d+1)//(3*d**3)
    return ratio

@cache
def paired(k):
    d = [2*i+1 for i in k]
    b = R0
    for a in d:
        b = b*(a+1)//a
    def root(t):
        return isqrt(sum(ceil(R0**2,t*a*a) for a in d)-1)+1
    g = root(4)-sum(R0//(6*a*(a+1)) for a in d)
    assert 0<=g<=root(3)<=R0
    factor = (6*R0**3-6*g*R0**2+3*g*g*R0-g**3)//(6*R0**2)
    assert R0-root(3)<=factor<=R0
    return max(R0,b*factor//R0)

@cache
def penalty(K):
    return 64**K*factorial(K+1),tuple(j*(j*K)**K for j in range(97))

def uplift(k,h,y):
    if not h:
        return 0
    assert 0<h<=y
    K,u,B = len(k),sum(k)+len(k),prod(t+1 for t in k)
    den = 64*u
    L,costs = penalty(K)
    # Enumerate all 97 options and keep the rightmost maximizer.
    C = 2**32
    rho = ceil(C*B*K**K,u**K)
    v0 = ceil(y*rho,C)
    assert y*B*K**K<=v0*u**K and v0<=y
    j0 = max(range(97),key=lambda i:(i*h*L-v0*costs[i],i))
    # Compute the directed linear first-wall correction and test the exact wall.
    p = j0*K*K
    wall = p*(k[0]+1)
    v = v0
    if wall>den:
        a = 2**24
        f = (wall-den)*a//wall
        mult = a
        for _ in range(K+1):
            mult = mult*f//a
        v = ceil(v0*(a-mult),a)
    e = K*K*(j0*h*L-v*costs[j0])//(L*den)
    t = k[0]+1
    assert 10*e<=K*h and 0<=e
    assert (p*h-e*den)*factorial(K+1)*den**K*t**(K+1) >= \
           y*B*((p*t)**(K+1)-max(0,p*t-den)**(K+1))
    # Jensen lift in integers with an independent rational upper check.
    a = 2**60
    base = (K*h*a)//(K*h-e)
    c = a
    for _ in range(K):
        c = c*base//a
    result = max(h*c//a-h,e+(K+1)*e**2//(2*K*h))
    assert e<=result<=h*(K*h)**K//(K*h-e)**K-h
    # Three logarithmic trials. Check each against unscaled rational powers
    # with the actual y*B, avoiding the upper bound v0 in the comparison.
    d = 2*k[0]+1
    for j in range(max(1,j0),min(97,j0+3)):
        p = j*K*K
        power = p*C//den
        lower = C
        for div in (2,6,24):
            lower += power//div
            power = power*(p*C//den)//C
        linear = h*lower//C
        geom = (K+2)*den
        upper = ceil(C*geom,geom-p)
        wall_d = p*3*d*(d*d-1)
        wall_n = max(0,wall_d-den*(6*d*d-4))
        f = wall_n*C//wall_d
        power = C
        for _ in range(K+1):
            power = power*f//C
        v = ceil(v0*(upper-power),C)
        g = K*K*(j*linear*L-v*costs[j])//(den*L)
        n = K+1
        lead = h*(24*p*den**3+12*p**2*den**2+4*p**3*den+p**4)
        num = geom*wall_d**n-(geom-p)*wall_n**n
        bot = (geom-p)*wall_d**n
        assert (lead-24*g*den**4)*factorial(n)*den**(n-4)*bot>=24*y*B*p**n*num
        result = max(g,result)
    assert 0<=result<h
    return result

def controls():
    # Model 1. W=18 on the upper half of the final bin and 0 on the lower.
    # Set W=9 at the middle. Then W+W'=18 everywhere.
    r = 4
    low = F(r*18*2*(r+1),2*r+1)
    wrong = (r+1)*18
    assert (low,wrong)==(80,90)
    print('terminal pairing, exact and invalid',low,wrong)
    # Model 2. W=9 everywhere, same r. The mean and cap are both 90.
    # Improperly retaining full mass after paying p(T-1) exceeds even an
    # upper bound on the true residual.
    k = (7,6,5)
    def log_upper(t):
        d = 2*t+1
        return F(6*d*d-4,3*d*(d*d-1))
    h = 90
    exact_upper = h*(prod((t+1)*log_upper(t) for t in k)-1)
    g = uplift(k,h,h)
    paired_term = F(int(low)*(paired(k)-R0),R0)
    valid = max(g,paired_term+uplift(k,h-int(low),h))
    wrong = g+paired_term
    assert valid<=exact_upper<wrong
    print('paired mass, valid price, true upper, duplicate price',valid,exact_upper,wrong)
    # Model 3. At this lambda only the first logarithmic wall can bind.
    # Using the shorter linear wall makes the stated majorant too small.
    k = (14,6,5)
    t = F(19*9,64*sum(i+1 for i in k))
    assert 1/F(k[0]+1)<log_upper(k[0])<t<1/F(k[1]+1)
    true_lower_wall = F(2,2*k[0]+1)
    integral_lower = sum((t**n-(t-true_lower_wall)**n)/factorial(n) for n in range(4,7))
    def majorant(L):
        return (t**4/(1-t/5)-max(0,t-L)**4)/24
    assert majorant(F(1,k[0]+1))<integral_lower<majorant(log_upper(k[0]))
    print('wall, invalid upper, true lower, valid upper',majorant(F(1,k[0]+1)),
          integral_lower,majorant(log_upper(k[0])))

def check_records(v15,ref,records,d,short,excluded):
    K = d-1
    bins = defaultdict(lambda:[0,0,0])
    seen,counts = set(),Counter()
    witness = cache(lambda k:witnesses(ref,k))
    for record in records:
        nums = list(map(int,record.split()))
        cell = tuple(nums[:d])
        k,r = cell[:-1],cell[-1]
        lo,corner,I,pair,chord,aligned,old,new = nums[d:]
        assert new>=old>=0 and new>0
        assert cell not in seen and cell==tuple(sorted(cell,reverse=True))
        seen.add(cell)
        keep = cell[:3] not in excluded
        assert k[0]<50 and k[2]<24 and k[-1]>=4
        if short:
            assert k[0]<40 and 2<=r<4 and keep
        else:
            assert r>=4
        assert (lo,corner)==witness(k)
        assert (I,pair,chord,aligned)==ref.reconstruct(cell)[8:12]
        B = prod(t+1 for t in k)
        V = 14*r*(r+1)**2*B*prod(factorial(c) for c in Counter(cell).values())
        tied = k[-1]==r
        if tied:
            A = C = 2*r*I
            terms = cell
        else:
            A = 2*(r+1)*I
            C = max(pair*r+2*I,2*(r+1)*max(chord,aligned))
            terms = k
        R = product_floor(terms)
        b = 2*sum(terms)+len(terms)
        def floor(x,den=R0):
            return N*10**5*x//(den*V)
        initial = floor(C*b+A*len(terms)**2,b)
        m = C-A
        numerator = A*R+m*R0
        previous = max(initial,floor(numerator))
        if m:
            assert len(set(cell))==d and m>0
            J = v15.upper_bound(k,r,corner,4*K,ref.tables0)
            y0 = 2*(r+1)*(J-I)
            previous = max(previous,floor(numerator+R0*v15.extra_term(k,B,m,y0)))
            cap = v15.upper_bound(k,r,lo,0,ref.tables0)
            y = 2*(r+1)*(min(J,cap)-I)
            p = (pair-2*I)*2*r*(r+1)//(2*r+1)
            h = max(m,p)
            assert 0<=p<=h<=y<=y0
            one = R0*uplift(k,h,y)
            two = p*(paired(k)-R0)+R0*uplift(k,h-p,y) if p else 0
            updated = floor(A*R+R0*h+max(one,two))
            counts['surplus'] += 1
            counts['cap_lower'] += y<y0
            counts['pair_positive'] += p>0
            counts['split_better'] += two>one
            counts['pair_gt_mean'] += p>m
        elif tied:
            g = cell.count(r)
            assert g>1
            updated = floor(A*(R*(g+1)*(r+1)//((g+1)*r+1)))
            counts['terminal_tie'] += 1
        else:
            updated = previous
        assert old==previous and new==max(previous,updated), (cell,old,new,previous,updated)
        counts['positive'] += 1
        counts['larger'] += new>old
        counts['omitted'] += (new>old) and not keep
        row = bins[cell[:2]]
        row[0] += old
        row[1] += new
        row[2] += keep*(new-old)
    assert counts['positive']==v15.EXPECTED[short,d][0]
    print('short' if short else 'ordinary',d,dict(sorted(counts.items())),flush=True)
    rows = [(i,j,*bins[i,j]) for i,j in sorted(bins)]
    rows.append((d,N,4,*(sum(r[t] for r in rows) for t in range(2,5))))
    return rows

def run(root,src,ordinary_only):
    v15 = load_v15(root)
    ref = v15.load_reconstruction(root)
    v6 = v15.previous(root,6)
    raw = (v6/'third'/'selected.txt').read_bytes()
    cubes = [tuple(map(int,t.split())) for t in raw.splitlines()]
    excluded = {tuple(x//4 for x in cube) for cube in cubes}
    assert len(excluded)==146 and len(set(cubes))==len(cubes)==3490
    den,*ws = (root/'side'/'weights.txt').read_text().splitlines()
    assert int(den)==10**5
    weights = dict(tuple(map(int,r.split())) for r in ws)
    def wt(t):
        return weights.get(5*t,10**5)
    with tempfile.TemporaryDirectory() as tmp:
        cpp = Path(tmp)/'instrument.cpp'
        exe = Path(tmp)/'instrument'
        cpp.write_text(instrument(src.read_text()))
        for short in ((False,) if ordinary_only else (False,True)):
            flags = ['-DSHORT_FINAL'] if short else []
            subprocess.run([os.environ.get('CXX','g++'),'-O2','-std=c++17','-fopenmp',
                            '-fsanitize=undefined','-fno-sanitize-recover=all',*flags,
                            cpp,'-o',exe],check=True)
            amount = total = 0
            for d in range(4,8):
                result = subprocess.run([exe,str(d),str(N)],input=raw,capture_output=True,
                         env=dict(os.environ,OMP_NUM_THREADS='1',OMP_THREAD_LIMIT='1'),check=True)
                head,*records = result.stderr.splitlines()
                assert head==b'200 63 3490 146'
                rows = check_records(v15,ref,records,d,short,excluded)
                assert rows==[tuple(map(int,t.split())) for t in result.stdout.splitlines()]
                name = ('small' if short else 'test')+str(d)+'.txt'
                base = (root/'grids'/name).read_bytes()
                assert [r[:2]+(r[2],) for r in rows[:-1] if r[2]] == \
                       [(i,j,y) for i,j,x,y,z in (map(int,r.split()) for r in base.splitlines()[:-1])]
                saved = src.parent/name
                if not saved.exists():
                    saved = src.parent/'both'/name
                if saved.exists():
                    assert saved.read_bytes()==result.stdout
                for i,j,x,y,z in rows[:-1]:
                    G = 7*max(0,wt(i)+wt(j)-10**5)
                    amount += G*z
                    total += G*(y-x)
            if not short:
                assert amount==7927093573939735482
            else:
                assert amount==total
            print('weighted full, eligible, omitted at denominator 100000',total,amount,total-amount,flush=True)
    print('PASS')

def main():
    if not __debug__:
        raise SystemExit('Enable assertions')
    here = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--v15',type=Path,default=here/'prior/prior/prior' if (here/'prior/prior/prior').is_dir() else here.parent/'v15')
    parser.add_argument('--source',type=Path,default=here/'paired'/'lift.cpp')
    parser.add_argument('--ordinary-only',action='store_true')
    parser.add_argument('--controls-only',action='store_true')
    args = parser.parse_args()
    controls()
    if not args.controls_only:
        run(args.v15.resolve(),args.source.resolve(),args.ordinary_only)

if __name__=='__main__':
    main()

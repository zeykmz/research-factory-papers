"""Replay the nonzero v15 cell payments at N = 200 and check the 4K allowance.

Run with Python 3.11 or newer, assertions on, GCC, UBSan and OpenMP.
The ordinary and short runs are serial. Only a temporary source copy is instrumented.
"""
import argparse
from collections import Counter, defaultdict
from functools import cache
import importlib.util
from math import factorial, prod
import os
from pathlib import Path
import subprocess
import tempfile

N = 200
M = 200000
Q = 10**13
R0 = 10**8
FIXED = 1 << 32
EXPECTED = {
    # Positive cell, positive surplus, positive extra, increased payment.
    (False,4): (10840, 9783, 9783, 9783),
    (False,5): (32277,25724,25724,25724),
    (False,6): (20375,15214,15214,15214),
    (False,7): (7956,3199,3199,3199),
    (True,4): (0,0,0,0),
    (True,5): (161,102,102,102),
    (True,6): (1019,861,859,859),
    (True,7): (669,597,597,576),
}


def previous(root, version):
    if (root/'prior').is_dir():
        return root.joinpath(*(['prior']*(15-version)))
    return root.parent/f'v{version}'


def load_reconstruction(root):
    source = previous(root,14)/'compact'/'checks'/'attack.py'
    spec = importlib.util.spec_from_file_location('cell_checks_v14',source)
    ref = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ref)
    assert (ref.N,ref.M,ref.Q) == (N,M,Q)
    ref.tables0 = ref.tables()
    upper,lower = ref.tables0  # signed arrays for -F and f
    assert all(upper[j] >= upper[j-1] and lower[j] >= lower[j-1]
               for j in range(M+1,12*M+1))
    return ref


def instrument(source):
    hooks = [
        ('int H=parent.h, H2=', 'const Mask* observed=A; int H=parent.h, H2='),
        ('ans.paid+=I(old14);', r'''
        if(next>0){
            for(int pos=0;pos<K;pos++)cerr<<observed[1<<pos].sum<<" ";
            cerr<<r<<" "<<parent.corner<<" "<<basic<<" "<<diff<<" "<<alt<<" "<<alt2
                <<" "<<upper<K>(N,s,r,parent.corner)<<" "<<I(old14)<<" "<<I(next)<<"\n";
        }
        ans.paid+=I(old14);''')
    ]
    for before,after in hooks:
        assert source.count(before)==1,before
        source = source.replace(before,after)
    return source


def ceil(a,b):
    return -(-a//b)


def upper_bound(k,r,hc,allowance,tables):
    """Upper bound J from the lower parent witness hc - allowance."""
    K = len(k)
    spread = 5*N-hc+allowance
    b = 2-K%2  # 1 at even depth, 2 at odd depth
    lo = max(M*b,(hc-allowance-8*(sum(k)+K))*M//(8*(r+1))-M)
    hi = lo+ceil(spread*M,8*r)
    J = min(2*Q,ceil(spread*Q*(3-b),8*r))
    if hi <= 12*M:
        table = tables[b-1]
        J = min(J,table[hi]-table[lo]+4000)
    return J


def check_allowance(ref):
    # The terminal index is 12. Evaluate its upper endpoint 13, keeping
    # the other three coordinates at their lower endpoints.
    k,r = (23,22,14),12
    point = k+(r+1,)
    hc = ref.full(tuple(t+1 for t in k))
    low_parent = ref.full(k)
    high_child = ref.full(point)
    assert (hc,low_parent,high_child)==(988,980,1000)
    assert ref.admissible(50,point,(1,)) and ref.T(50)==high_child
    den = 8*point[-1]
    left = ceil((low_parent-8*sum(point))*M,den)
    right = (high_child-8*sum(point))*M//den
    signed = ref.tables0[0]
    lower = signed[right]-signed[left]-4000
    wrong = upper_bound(k,r,hc,0,ref.tables0)
    used = upper_bound(k,r,hc,4*len(k),ref.tables0)
    assert (wrong,lower,used)==(53739127995,56180813284,120799434811)
    assert wrong < lower <= used
    print('Grid and cell',N,*k,r)
    print('Corner witness, low parent, child',hc,low_parent,high_child)
    print('No allowance, directed point lower, with 4K',wrong,lower,used,flush=True)


@cache
def threshold_table(K):
    return 64**K*factorial(K+1),[j*(j*K)**K for j in range(97)]


def extra_term(k,B,m,y):
    K = len(k)
    s = sum(k)
    assert 0 < m <= y
    rho = ceil(FIXED*B*K**K,(s+K)**K)
    val = ceil(y*rho,FIXED)
    assert val <= y
    L,penalty = threshold_table(K)
    score,j = max((j*m*L-val*p,j) for j,p in enumerate(penalty))
    answer = score*K*K//(64*(s+K)*L)
    # Recheck against the original orthant bound at the same rational lambda.
    p,q = j*K*K,64*(s+K)
    assert (m*p-answer*q)*factorial(K+1)*q**K >= y*B*p**(K+1)
    return answer


def replay_cells(ref,stream,short,D,forbidden):
    K = D-1
    seen = set()
    bins = defaultdict(lambda:[0,0,0])
    counts = [0]*4
    @cache
    def high(k):
        return ref.full(tuple(i+1 for i in k))
    for line in stream:
        values = list(map(int,line.split()))
        indices = tuple(values[:D])
        k,r = indices[:-1],indices[-1]
        hc,first,pair,chord,aligned,J,old,now = values[D:]
        assert indices not in seen
        seen.add(indices)
        assert tuple(sorted(indices,reverse=True))==indices
        assert k[0]<N//4 and k[2]<3*N//25 and k[-1]>=N//50
        keep = k[:3] not in forbidden
        if short:
            assert k[0]<N//5 and 2<=r<N//50 and keep
        else:
            assert r>=N//50
        assert hc==high(k)
        assert (first,pair,chord,aligned)==ref.reconstruct(indices)[8:12]
        assert J==upper_bound(k,r,hc,4*K,ref.tables0) and J>=first
        B = prod(i+1 for i in k)
        V = 14*r*(r+1)**2*B*prod(factorial(n) for n in Counter(indices).values())
        ratio = R0
        seq = k if r<k[-1] else indices
        for i in seq:
            x = 2*i+1
            ratio = ratio*(x+1)*(3*x*x+1)//(3*x**3)
        if r == k[-1]:
            A = C = 2*r*first
        else:
            A = 2*(r+1)*first
            C = max(r*pair+2*first,2*(r+1)*max(chord,aligned))
        m = C-A
        assert m>=0
        den = 2*sum(seq)+len(seq)
        basic = (C*den+A*len(seq)**2)*N*10**5//(V*den)
        refined = C*R0+A*(ratio-R0)
        assert old==max(basic,refined*N*10**5//(V*R0))
        e = 0
        if m:
            assert len(set(indices))==D
            e = extra_term(k,B,m,2*(r+1)*(J-first))
        assert now==max(old,(refined+e*R0)*N*10**5//(V*R0)) and now>0
        counts[0] += 1
        counts[1] += m>0
        counts[2] += e>0
        counts[3] += now>old
        row = bins[k[:2]]
        row[0] += old
        row[1] += now
        row[2] += (now-old)*keep
    if not short and D==4:
        assert (23,22,14,12) in seen
    assert tuple(counts)==EXPECTED[short,D]
    # Reconstruct the v6 overlap column from the actual cell indices.
    rows = [(i,j,*bins[i,j]) for i,j in sorted(bins)]
    rows.append((D,N,N//50,*(sum(r[t] for r in rows) for t in range(2,5))))
    print('short' if short else 'ordinary',D,*counts,flush=True)
    return rows


def run(root,ref):
    grids = root/'grids'
    selected = (previous(root,6)/'third'/'selected.txt').read_bytes()
    cubes = [tuple(map(int,line.split())) for line in selected.splitlines()]
    assert len(cubes)==len(set(cubes))==3490
    forbidden = {tuple(i//4 for i in cube) for cube in cubes}
    assert len(forbidden)==146
    source = instrument((grids/'layer.cpp').read_text())
    print('Mode, depth, positive cells, positive surplus, positive extra, larger payment')
    with tempfile.TemporaryDirectory() as folder:
        cpp = Path(folder)/'trace.cpp'
        exe = Path(folder)/'trace'
        cpp.write_text(source)
        for short in (False,True):
            flags = ['-DSHORT_FINAL'] if short else []
            subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O2','-fopenmp',
                            '-fsanitize=undefined','-fno-sanitize-recover=all',
                            *flags,cpp,'-o',exe], check=True)
            for D in range(4,8):
                res = subprocess.run([exe,str(D),str(N)],input=selected,capture_output=True,
                                     env=dict(os.environ,OMP_NUM_THREADS='1'),check=True)
                header,*records = res.stderr.splitlines()
                assert header==b'200 63 3490 146'
                stem = 'small' if short else 'test'
                saved = (grids/f'{stem}{D}.txt').read_bytes()
                assert res.stdout==saved
                rows = replay_cells(ref,records,short,D,forbidden)
                assert rows==[tuple(map(int,line.split())) for line in saved.splitlines()]
    print('Positive ordinary and short cells',
          *(sum(EXPECTED[short,D][0] for D in range(4,8)) for short in (False,True)))
    print('PASS')


def main():
    if not __debug__:
        raise SystemExit('Enable Python assertions')
    here = Path(__file__).resolve().parent.parent
    root = here if (here/'grids'/'layer.cpp').exists() else here.parent/'v15'
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=root,help='location of v15')
    parser.add_argument('--negative-only',action='store_true',help='test the 4K counterexample alone')
    args = parser.parse_args()
    root = args.root.resolve()
    ref = load_reconstruction(root)
    check_allowance(ref)
    if not args.negative_only:
        run(root,ref)


if __name__=='__main__':
    main()

"""Post-disclosure attacks on physical witnesses, weighted formula and restriction lift."""
import itertools
import json
from pathlib import Path


def evaluate(seq, x):
    p = 0
    for j, d in seq:
        if p == j and (d is None or x & (1 << d)):
            p += 1
    return p


def staircase(n, k):
    return [(j,d) for d in range(n)
            for j in reversed(range(max(0, k-n+d), min(d,k-1)+1))]


def main():
    B = [(0,0),(0,1),(1,2),(0,2),(2,3),(1,3),(2,4),(1,4),(3,None),(2,0),(3,1)]
    C = staircase(5,3)
    for seq, width in [(B,4),(C,3)]:
        assert all((evaluate(seq,x) == width) == (x.bit_count() >= 3) for x in range(32))
    damaged = [gate for gate in B if gate[1] is not None]
    bad_inputs = [x for x in range(32) if (evaluate(damaged,x)==4) != (x.bit_count()>=3)]
    assert bad_inputs
    construction_checks = price_checks = lift_checks = 0
    for n in range(1,10):
        for k in range(1,n+1):
            seq = staircase(n,k)
            for x in range(1 << n):
                assert (evaluate(seq,x)==k) == (x.bit_count() >= k)
                construction_checks += 1
            counts = tuple(sum(d==i for _,d in seq) for i in range(n))
            h = min(k,n-k+1)
            F = [0]
            for m in range(1,n+1):
                choices = [k-frozen for frozen in range(n-m+1) if 1<=k-frozen<=m]
                F.append(max(t*(m+1-t) for t in choices))
            assert tuple(sorted(counts)) == tuple(b-a for a,b in zip(F,F[1:]))
            assert F[-1] == k*(n-k+1)
            if n <= 6:
                relabelings = set(itertools.permutations(counts))
                for prices in itertools.product(range(3), repeat=n):
                    cheap = min(sum(a*b for a,b in zip(prices,perm)) for perm in relabelings)
                    lower = sum(w*min((i+1)//2,h) for i,w in enumerate(sorted(prices,reverse=True),1))
                    assert cheap == lower
                    price_checks += 1
            if h >= 3:
                caps = (1,2,2,2,2)+(F[n],)*(n-5)
                for s in range(1 << n):
                    assert sum(caps[i] for i in range(n) if s & (1<<i)) >= F[s.bit_count()]
                    lift_checks += 1
                assert 0 <= k-3 <= n-5
                assert all(((x.bit_count()+k-3)>=k) == (x.bit_count()>=3) for x in range(32))
    raw = json.loads(Path("blind/reversal-domain.json").read_text())
    out = json.loads(Path("verify-chron-current/results.json").read_text(encoding="utf-8-sig"))["results"]
    unfolded = {}
    for name, caps in raw["profiles"].items():
        cases = {}
        for case, ok in out.items():
            if not case.startswith(name+"-"):
                continue
            w = case.split("-")[1]
            r = w[::-1]
            mapping = {}
            for c in set(caps):
                group = [str(i) for i,cap in enumerate(caps) if c==cap]
                mapping.update(zip(sorted(group,key=r.index),group))
            rev = "".join(mapping[c] for c in r)
            for order in (w,rev):
                if order in cases:
                    assert cases[order] == ok
                cases[order] = ok
        unfolded[name] = [len(cases),sum(cases.values())]
    print(json.dumps(dict(positive_witness_inputs=64, removed_protected_mismatches=bad_inputs,
        staircase_rows=construction_checks, price_checks=price_checks,
        lifted_subset_checks=lift_checks, before_reversal=unfolded), sort_keys=True))


if __name__ == "__main__":
    main()

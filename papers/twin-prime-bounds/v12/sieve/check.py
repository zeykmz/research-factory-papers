"""Finite checks for the split-sieve supplement. Python 3.10+, no external packages."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod


def small_test():
    caps = (2, 4, 6)
    cases = []
    for hits in product(*(range(m+4) for m in caps)):
        upper, lower = 0, 0
        for chosen in product(*(range(h+1) for h in hits)):
            coeff = (-1)**sum(chosen)*prod(comb(h,c) for h,c in zip(hits,chosen))
            excess = sum(max(0,c-m) for c,m in zip(chosen,caps))
            if excess == 0:
                upper += coeff
            if excess <= 1:
                lower += coeff
        bands = [comb(h-1,m) if h else 1 for h,m in zip(hits,caps)]
        gaps = [comb(h,m+1) for h,m in zip(hits,caps)]
        assert upper == prod(bands)
        assert lower == upper - sum(g*prod(bands[:i]+bands[i+1:]) for i,g in enumerate(gaps))
        survive = int(sum(hits) == 0)
        assert lower <= survive <= upper
        cases.append((survive,lower,upper))
    return cases


def permitted(indices, d, sign):
    prefix = 0
    for pos,b in enumerate(indices):
        if (pos%2 == 0) == (sign == 1) and prefix+3*b > d:
            return False
        prefix += b
    return True


@lru_cache(None)
def exact_hits(indices, d, sign):
    # A hit at the largest selected exponent leaves strictly smaller exponents.
    return 1-sum(exact_hits(indices[i+1:],d-t,-sign)
                 for i,t in enumerate(indices) if sign < 0 or 3*t <= d)


weights = (F(0),)+tuple(F(1,p-1) for p in (29,31,37,41,43,47,53,59,61))


@lru_cache(None)
def perturbed(d, y, sign, error):
    assert d >= (1 if sign>0 else 2)*y
    v = 1+sign*error
    for t in range(1,y):
        if sign<0 or 3*t<=d:
            v -= weights[t]*perturbed(d-t,t,-sign,error)
    assert v >= 0  # Finite stress test uses a sparse probability model.
    return v


def event_test(small):
    incidence = joint = means = shifted = 0
    examples = [False,False]
    for y in range(2,11):
        n = 1 << (y-1)
        subsets = [tuple(i for i in reversed(range(1,y)) if (m>>(i-1))&1) for m in range(n)]
        probabilities = [prod(weights[i] if i in choice else 1-weights[i] for i in range(1,y))
                         for choice in subsets]
        densities = [prod(weights[i] for i in choice) for choice in subsets]
        assert sum(probabilities) == 1
        for d in range(y,3*y+1):
            sums = {}
            for sign in (1,-1):
                if sign<0 and d<2*y:
                    continue
                coefficients = []
                for choice in subsets:
                    ok = permitted(choice,d,sign)
                    if ok:
                        assert all(sum(choice[:j])+2*t<=d for j,t in enumerate(choice))
                        assert not choice or len(choice)+1<=d
                    coefficients.append((-1)**len(choice) if ok else 0)
                # Add a selected-set coefficient to each hit superset.
                array = [0]*n
                for m,value in enumerate(coefficients):
                    if not value:
                        continue
                    others = n-1-m
                    rest = others
                    while True:
                        array[m+rest] += value
                        if not rest:
                            break
                        rest = (rest-1)&others
                for i,t in enumerate(subsets):
                    assert array[i] == exact_hits(t,d,sign)
                    assert sign*(array[i]-int(not t))>=0
                    incidence += 1
                mean = sum(c*x for c,x in zip(coefficients,densities))
                assert mean == sum(p*x for p,x in zip(probabilities,array))
                assert mean == perturbed(d,y,sign,F(0))
                means += 1
                envelope = prod(1+weights[t] for t in range(1,y))
                for shift in (1,2,4,7):
                    error = F(1,factorial(shift+2))
                    first = perturbed(d,y,sign,error)
                    other = perturbed(d+shift,y,sign,error)
                    assert sign*(first-mean)>=0
                    assert sign*(other-mean)<=error*envelope
                    shifted += 1
                sums[sign] = array
            if d<2*y:
                continue
            for i,(v,u) in enumerate(zip(sums[-1],sums[1])):
                for indicator,lower,upper in small:
                    truth = indicator*int(i==0)
                    assert upper*v+(lower-upper)*u <= truth <= upper*u
                    examples[0] |= upper*v>truth
                    examples[1] |= lower*v>truth
                    joint += 1
    assert all(examples)
    print('small patterns, large incidence, joint incidence',len(small),incidence,joint)
    print('exact model sums, perturbed shift tests',means,shifted)
    print('false lower products rejected',sum(examples))


def normalization_test():
    count = 0
    for m in range(1,17):
        a,b = [F(1)],[F(1)]
        for k in range(1,10*m+1):
            a.append(sum(a[max(0,k-m):],F(0))/k)
            b.append(sum(b[:max(0,k-m)],F(0))/k)
            assert 0<=a[k]<=F(1,factorial(k//m))
            if k<=m:
                assert a[k]==1
            else:
                assert a[k-1]-a[k]==a[k-m-1]/k
            assert sum(u*v for u,v in zip(a,b[::-1])) == 1
            count += 1
    print('finite normalization identities',count)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    event_test(small_test())
    normalization_test()
